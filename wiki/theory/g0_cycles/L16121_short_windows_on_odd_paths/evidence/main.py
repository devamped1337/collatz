"""Check the integer transfer and the rates for short odd windows.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16121_short_windows_on_odd_paths/evidence/main.py
Both modes count three pairs on both tiles in all 25 states. Full mode
also checks the zero return on the two possible lengths directly.
Use --quick to omit that comparison. The standard library and repository
helpers suffice. Integer and rational arithmetic take a few seconds or
less. This checks the finite certificate, not any asymptotic cutoff or
inequality for irrational approximation.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

# Entries of the positive column in lexicographic order of the gaps.
COLUMN = (
    10000000000,
    902629779,
    685047079,
    431306386,
    623471513,
    678518617,
    1604156815,
    2041859449,
    3067936273,
    204173751,
    137597257,
    160230107,
    306850401,
    373874267,
    745661043,
    1082870430,
    159578203,
    151103498,
    242126852,
    630164119,
    888944135,
    284925377,
    852848178,
    905979151,
    940637448,
)
GAPS = [(i, j) for i in range(5) for j in range(i, 9 - i)]
WEIGHT = dict(zip(GAPS, COLUMN, strict=True))


def offsets(steps: tuple[int, ...]) -> list[int]:
    """List the offset of every admissible word, including multiplicity."""
    values = []
    for word in product(range(3), repeat=len(steps)):
        if any(level + 1 < step for level, step in zip(word, steps, strict=True)):
            continue
        if any(word[k + 1] + steps[k] <= word[k] for k in range(len(word) - 1)):
            continue
        values.append(
            sum(
                3 ** (len(word) - 1 - k) << (level + sum(steps[:k]))
                for k, level in enumerate(word)
            )
        )
    return values


def transfer(
    hist: Counter[int], scale: int, modulus: int, i: int, j: int
) -> tuple[int, int]:
    """Count outgoing transitions with weights, and exact zero destinations."""
    buckets: dict[int, list[int]] = defaultdict(list)
    for d in hist:
        buckets[d % modulus].append(d)
    total = zero = 0
    for a, count in hist.items():
        b0 = a - scale * i
        c0 = a - scale * (i + j)
        for b in buckets[b0 % modulus]:
            u = (b - b0) // modulus
            for c in buckets[c0 % modulus]:
                v = (c - c0) // modulus
                x, y, z = sorted((0, u, v))
                left, right = sorted((y - x, z - y))
                ways = count * hist[b] * hist[c]
                if z == x:
                    zero += ways
                target = (left, right) if z - x <= 8 else (0, 0)
                total += ways * WEIGHT[target]
    return total, zero


def main() -> int:
    """Check both finite transfers and the numerical slack in the proof."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check(
        'positive column on all 25 states', len(WEIGHT) == 25 and min(COLUMN) > 0
    )
    for r, size, price, bits in ((2, 30, 49631, 1560), (3, 112, 3130723, 2158)):
        steps = (2,) + (1, 2) * r
        values = offsets(steps)
        k = len(steps)
        check.check(f'length {k} has {size} words', len(values) == size)
        hist = Counter(x - y for x in values for y in values)
        for i, j in GAPS:
            total, zero = transfer(hist, 2 ** sum(steps), 3**k, i, j)
            check.check(f'length {k}, row {i},{j}', total <= price * WEIGHT[i, j])
            if not args.quick and i == j == 0:
                check.check(
                    f'length {k}, exact return',
                    zero == sum(n**3 for n in hist.values()),
                )
        check.check(f'length {k}, log price', price**100 < 2**bits)

    lo, hi = Fraction(158496, 100000), Fraction(158497, 100000)
    check.check('rotation bounds', 2**158496 < 3**100000 < 2**158497)
    weighted = (7 * hi - 11) * 1560 + (8 - 5 * lo) * 2158
    rate = Fraction(4893, 10000)
    check.check('moment rate', weighted < 400 * lo * rate)
    length = Fraction(151, 100)
    check.check('record budget', 3 * 4000 < 2**14)
    check.check(
        'separation margin',
        1 - 1 / (length * (1 - Fraction(2, 4000))) > Fraction(1, 3) + Fraction(3, 1000),
    )
    final = Fraction(497, 1000)
    check.check(
        'hitting set exponent',
        length * (2 * rate / 3 + 17 / (4000 * lo)) < final,
    )
    check.check('reduced period exponent', final * 201 < Fraction(999, 10))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
