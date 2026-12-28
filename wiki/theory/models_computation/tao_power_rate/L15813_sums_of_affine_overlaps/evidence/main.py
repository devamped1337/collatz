"""Check affine summation by lengths and the two divergence examples.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15813_sums_of_affine_overlaps/evidence/main.py
No input files. The shared tools and Python standard library suffice.
Both modes use integer comparisons, fractions and a few seconds or less.
Full mode enumerates both lengths through six and quick mode through four.
The finite inequalities test the proof. They do not certify the infinite sum.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def prefixes(n):
    out = []
    for word in product((0, 1), repeat=n):
        c = j = 0
        for bit in word:
            c = 2 * c + bit * 3**j
            j += bit
        z = -c * pow(3**j, -1, 2**n) % 2**n
        out.append((c, j, z))
    return out


def affinities(n):
    """Use bias 4/5. Multiply every affinity by 5^n."""
    size = 2**n
    weights = []
    for x in range(size):
        j = 0
        for _ in range(n):
            e = x % 2
            j += e
            x = (3**e * x + e) // 2
        weights.append(2**j)
    return [
        sum(weights[x] * weights[(x + b) % size] for x in range(size))
        for b in range(size)
    ]


def tally(h, t, lists, sums):
    """Scale each term of the geometric mean sum by sqrt(5)^(h+t)."""
    k = min(h, t)
    s = abs(h - t)
    residue_ok = True
    count = 0
    groups = defaultdict(lambda: defaultdict(int))
    for cu, i, x in lists[h]:
        for cv, j, y in lists[t]:
            if k and (cu - cv) % 2 == 0:
                continue
            count += 1
            d = j - i
            b = (cv - Fraction(3) ** d * cu) / 2**t
            delta = -b * 2**t / 3**j
            shift = delta.numerator * pow(delta.denominator, -1, 2**k) % 2**k
            residue_ok &= (y - x - shift) % 2**k == 0
            groups[d, j, shift][b] += 2 ** (i + j)
    first = second = True
    for (_, _, shift), values in groups.items():
        base = sums[k][shift]
        first &= max(values.values()) <= 2**s * base
        second &= sum(values.values()) <= 3**s * base
    return residue_ok, first, second, count, len(groups)


def separated_groups(n):
    """The dyadic example uses two different last bits, at the same count."""
    groups = defaultdict(int)
    for cu, i, _ in prefixes(n):
        if cu % 2:
            continue
        for cv, j, _ in prefixes(n):
            if cv % 2 == 1 and i == j:
                b = Fraction(cv - cu, 2**n)
                groups[b] += 4**i
    return groups


def strict(a, b, c, d, r, s):
    u = b ** (2 * b) * c**a * (d - c) ** (b - a)
    v = a ** (2 * a) * (b - a) ** (2 * (b - a)) * d**b
    return 3**a < 2**b and u**r > 2 ** ((r - s) * b) * v**r


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    top = 4 if args.quick else 6
    lists = [prefixes(n) for n in range(top + 1)]
    sums = [affinities(n) for n in range(top + 1)]
    check.check(
        'No shift has affinity above one',
        all(max(s) == 5**n for n, s in enumerate(sums)),
    )
    tests = [tally(h, t, lists, sums) for h in range(top + 1) for t in range(top + 1)]
    pairs = sum(a[3] for a in tests)
    groups = sum(a[4] for a in tests)
    check.check(f'All {pairs} minimal pairs', pairs == 2 * 4**top - 1)
    check.check('Residue orientation', all(a[0] for a in tests))
    check.check(f'Single-map bound in {groups} groups', all(a[1] for a in tests))
    check.check(f'All extensions in {groups} groups', all(a[2] for a in tests))
    examples = [separated_groups(n) for n in range(2, top + 1)]
    check.check(
        'Exact denominators at every length',
        all(
            g and all(b.denominator == 2**n for b in g)
            for n, g in enumerate(examples, 2)
        ),
    )
    check.check(
        'Ninth power lower bound on the grouped masses',
        all(
            len(g) ** 8 * sum(w**9 for w in g.values()) >= sum(g.values()) ** 9
            for g in examples
        ),
    )
    check.check('Bias 3/4 and exponent 9.99', strict(41, 65, 3, 4, 999, 100))
    check.check('Lower endpoint comparison', 20**41 * 16**24 > 27**41 * 9**24)
    check.check('Auxiliary bias 5/9 below the root', 9**9 > 3**5 * 5**5 * 4**4)
    c, d = 67, 110
    check.check('67/110 above the root', d**d < 3**c * c**c * (d - c) ** (d - c))
    check.check('Threshold and exponent 57.19', strict(5, 9, c, d, 5719, 100))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
