"""Check the fourth moment rows and four binary projections for paired paths.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16055_paired_paths_in_translated_intervals/evidence/main.py
Allow a few seconds using the repository tools, integers, and fractions.
Both modes check all four rows. Use --quick for one label per piece in
place of two. No test reaches the ineffective scale or verifies the
Subspace Theorem, the log gap input, or a nontrivial positive cycle.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import pairwise, permutations, product

from tools import Checker, evidence_parser

ROWS = """
1.748 14.6816 .75176 .61695 .73744 .68103 .146641 1.628047
1.581 10.8280 .76046 .63350 .73994 .69409 .144048 1.375962
1.428  8.0975 .76711 .65111 .74058 .70674 .143820 1.124544
1.288  6.1557 .77066 .66956 .73932 .71834 .146304  .874308
"""


def logarithm(x: Q) -> tuple[Q, Q]:
    """Enclose ln(x) by the odd series and its geometric tail for x > 1."""
    z = (x - 1) / (x + 1)
    low = sum((2 * z**j / j for j in range(1, 121, 2)), Q(0))
    return low, low + 2 * z**121 / (121 * (1 - z * z))


def rows(check: Checker) -> None:
    """Test each recursion and certify the final exponent with rational bounds."""
    gap = Q(1, 10**6)
    x, y = logarithm(Q(2)), logarithm(Q(3))
    heights, costs = [], []
    for i, line in enumerate(ROWS.strip().splitlines(), 1):
        t, k, a, b, c, r, h, cost = map(Q, line.split())
        check.check(f'initial row {i}', min(a, b, c) > Q(1, 2) and k > 1 + t**2 + t**4)
        check.check(f'square root {i}', r > 0 and r**2 >= a * b)
        check.check(
            f'valuation zero {i}',
            1 + t**4 + t**8 + 4 * (t**2 + t**6) * a + 4 * t**4 * b < k**2,
        )
        check.check(
            f'valuation one {i}',
            a + t**2 * b + t**4 * c + 2 * t**3 * max(t * a, t**2 * r) / k < k * a,
        )
        check.check(f'valuation two {i}', 1 + t**2 * a + t**4 * b < k * b)
        check.check(f'valuation three {i}', a + t**2 + t**4 * a < k * c)
        z, w = logarithm(k), logarithm(t)
        low = (z[0] / 2 + 4 * w[0]) / (2 * y[1])
        high = (z[1] / 2 + 4 * w[1]) / (2 * y[0])
        check.check(f'drift cost {i}', cost < low < high < cost + gap)
        check.check(
            f'height cost {i}',
            h < (z[0] / 2 + 2 * w[0]) / (2 * x[1]) - high
            and (z[1] / 2 + 2 * w[1]) / (2 * x[0]) - low < h + gap,
        )
        heights.append(h + gap)
        costs.append(cost)
    check.check('four pieces', len(costs) == 4)
    costs.append(Q(0))
    check.check(
        'negative drift coefficients',
        all(a - b > Q(1, 4) + gap for a, b in pairwise(costs)),
    )
    check.check(
        'power saving',
        sum(heights) == Q('.580817')
        and costs[0] + gap == Q('1.628048')
        and sum(heights) / 3 + (costs[0] + gap + Q(1, 4)) / 20000 < Q(31, 160),
    )
    check.check('cycle ratio', Q(160, 31) - Q(79, 19) * Q(160, 129) == Q(320, 75981))


def block(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose one piece in the z coordinate."""
    p, q, carry = 1, 1, 0
    for j in word:
        carry = 3 ** (2 + j) * carry + p * (0, 1, 5)[j]
        p *= 2 ** (4 + j)
        q *= 3 ** (2 + j)
    return p, q, carry


def projected_path(word: tuple[int, ...], width: int) -> bool:
    """Recover an ordinary input by phase addition, then follow its exact odd returns."""
    p = 2 ** (4 * len(word) + sum(word))
    q, z, shift = 1, 0, 1
    for i in range(0, len(word), width):
        modulus, multiplier, carry = block(word[i : i + width])
        q *= multiplier
        z -= shift * carry * pow(q, -1, p // shift)
        shift *= modulus
    x = 18 * (z % p) + 1
    for j in word:
        for e in (1,) * j + (2, 2):
            x, remainder = divmod(3 * x + 1, 2**e)
            if remainder or x % 2 == 0:
                return False
        if x % 18 != 1:
            return False
    return True


def main() -> int:
    """Run the rational bounds, last-letter tests, and exhaustive path checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    rows(check)
    ends = []
    for j in range(3):
        p, q, carry = block((j,))
        ends.append((carry * pow(p, -1, 9)) % 9)
        check.check(f'input class {j}', -carry * pow(q, -1, p) % p == (0, 13, 11)[j])
    check.check(
        'ordered differences', len({(a - b) % 9 for a, b in permutations(ends, 2)}) == 6
    )
    check.check(
        'valuation one partners',
        len({sign * a % 9 for a in ends[1:] for sign in (1, -1)}) == 4,
    )
    width = 1 if args.quick else 2
    count = sum(projected_path(w, width) for w in product(range(3), repeat=4 * width))
    check.check(f'four phases with {width} letters each', count == 3 ** (4 * width))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
