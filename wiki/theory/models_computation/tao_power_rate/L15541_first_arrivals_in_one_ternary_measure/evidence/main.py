"""Compare first arrivals with rescaled ternary class masses for both signs.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence/main.py
The repository tools and integer arithmetic suffice. Both modes take a
few seconds or less. Quick mode reduces the duration and trit depth.
The cutoff applies to arrival prefixes alone. No asymptotics are tested.
"""

from collections import Counter, defaultdict
from itertools import combinations

from tools import Checker, evidence_parser


def tail_law(depth):
    """Sum the infinite geometric gap weights by residue of the exponent."""
    law = {0: 1}
    denominator = 1
    for j in range(1, depth + 1):
        modulus = 3**j
        period = 2 * 3 ** (j - 1)
        next_law = Counter()
        for r in range(1, period + 1):
            weight = 3 * 4 ** (period - r)
            factor = pow(2, -r, modulus)
            for z, mass in law.items():
                next_law[(3 * z + 1) * factor % modulus] += mass * weight
        law = next_law
        denominator *= 4**period - 1
        if sum(law.values()) != denominator:
            raise ArithmeticError(('tail normalization', j))
    return law


def projected(limit, depth, sign, tail):
    """Use all prefixes ending by the duration limit, with the returning lap cut."""
    histograms = defaultdict(Counter)
    excluded = 2 if sign == 1 else 1
    tested = 0
    for k in range(limit + 1):
        scale = 3**k
        modulus = scale * 3**depth
        q = scale.bit_length() - 1
        for ends in combinations(range(1, limit + 1), k):
            tested += 1
            if k and ends[0] == excluded:
                continue
            h = ends[-1] if k else 0
            offset = sum(3**i * pow(2, -s, modulus) for i, s in enumerate(ends))
            if (sign * offset - 1) % scale:
                continue
            factor = scale * pow(2, -h, modulus)
            # Clear a common denominator 4**limit in prefix probabilities.
            weight = scale * (3**k * 4 ** (limit - h))
            for z, mass in tail.items():
                value = (sign * (offset + factor * z) - 1) % modulus
                if value % scale:
                    raise ArithmeticError(('invalid restriction', k, ends))
                residue = ((value // scale) << q) % 3**depth
                histograms[k][residue] += weight * mass
    if tested != 2**limit:
        raise ArithmeticError(('prefix count', tested))
    return histograms


def step(x, sign):
    y = 3 * x + sign
    gap = (y & -y).bit_length() - 1
    return y >> gap, gap


def forward(limit, depth, sign, tail):
    """Enumerate all starts which can reach one in at most limit shortcuts."""
    histograms = defaultdict(Counter)
    visits = {}
    for u in range(1, 2**limit + 1, 2):
        x = u
        k = h = 0
        while x != 1 and h < limit:
            x, gap = step(x, sign)
            h += gap
            k += 1
        if h > limit or x != 1:
            continue
        shift = h - (3**k).bit_length() + 1
        visits[u] = (k, h, shift)
        weight = (3**k << (limit - h)) ** 2
        for z, mass in tail.items():
            residue = (sign * z - u) * pow(2, -shift, 3**depth) % 3**depth
            histograms[k][residue] += weight * mass
    return histograms, visits


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, depth = (11, 2) if args.quick else (15, 4)
    tail = tail_law(depth)
    for sign in (1, -1):
        actual = projected(limit, depth, sign, tail)
        expected, visits = forward(limit, depth, sign, tail)
        check.check(f'first-arrival histograms, sign {sign}', actual == expected)
        check.check(f'empty word, sign {sign}', visits.get(1) == (0, 0, 0))
        if sign == 1:
            check.check(
                'a multiple of three and the extra shift at seven',
                visits.get(3) == (2, 5, 2) and visits.get(7) == (5, 11, 4),
            )
            check.check('visit from five', visits.get(5) == (1, 4, 3))
        else:
            check.check(
                'the second cycle',
                5 not in visits and step(5, -1) == (7, 1) and step(7, -1) == (5, 2),
            )
        print(f'Sign {sign}, visits through duration {limit}', len(visits))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
