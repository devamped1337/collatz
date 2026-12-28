"""Check signed prefix lifts and first-hit clock translations exactly.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. The quick run reduces the grids.
No probabilistic estimates or infinite patterns are tested.
"""

from __future__ import annotations

from functools import cache
from math import comb

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step, including on signed residues."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def prefix(x: int, h: int) -> tuple[int, int]:
    """Return the next site and the number of odd departures after h steps."""
    count = 0
    for _ in range(h):
        count += x % 2
        x = step(x)
    return x, count


def lifts(bound: int) -> tuple[int, int, tuple[int, ...] | None]:
    """Translate a+c x^d, then test the exact lift by direct iteration."""
    checked = signed = 0
    for exponent in range(1, bound + 1):
        for odd in (1, 3):
            q = odd << exponent
            for r in range(q):
                for d in range(1, 5):
                    for c in (-2, 1, 4):
                        terms = [
                            c * comb(d, i) * r ** (d - i) * q**i
                            for i in range(1, d + 1)
                        ]
                        valuation = min((x & -x).bit_length() - 1 for x in terms if x)
                        h = valuation - valuation % 2
                        for a in (-3, 0, 1):
                            start = a + c * r**d
                            base, count = prefix(start, h)
                            for v in (-2, 1, 3):
                                y = a + c * (r + q * v) ** d
                                delta = sum(t * v**i for i, t in enumerate(terms, 1))
                                expected = base + 3**count * (delta >> h)
                                if prefix(y, h) != (expected, count):
                                    return checked, signed, (a, c, d, q, r, v)
                                checked += 1
                                signed += start < 0 and h > 0
    return checked, signed, None


@cache
def hit(x: int) -> tuple[int, int, int]:
    """Record a first hit, including time zero, within a fixed horizon."""
    count = 0
    for t in range(513):
        if x in (1, 5, 32):
            return x, t, count
        count += x % 2
        x = step(x)
    raise ValueError('finite test horizon exceeded')


def compare(limit: int, depth: int) -> tuple[int, int, int, tuple[int, ...] | None]:
    """Test every possible fractional carry for each power of three."""
    pairs = meetings = shifted = 0
    for x in range(1, limit + 1):
        site, t, j = hit(x)
        for a in (1, 2):
            y = x << a
            if all((y >> s) not in (1, 5, 32) for s in range(a)):
                if hit(y) != (site, t + a, j):
                    return pairs, meetings, shifted, (x, y, a)
                shifted += 1
        for d in range(1, depth + 1):
            for carry in range(3**d):
                y = 3**d * x + carry
                pairs += 1
                other = hit(y)
                u, v, gap = x, y, d
                for _ in range(min(t, other[1]) + 1):
                    if u == v and gap == 0:
                        if other != (site, t, j - d):
                            return pairs, meetings, shifted, (x, y, d)
                        meetings += 1
                        break
                    gap += v % 2 - u % 2
                    u, v = step(u), step(v)
    return pairs, meetings, shifted, None


def main() -> int:
    """Check lifts, floor comparisons and the two targets."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    bound, limit, depth = (3, 64, 2) if args.quick else (6, 512, 4)
    total, signed, error = lifts(bound)
    check.check('prefix lifts', error is None, str(error))
    expected = (6048, 2082) if args.quick else (54432, 18300)
    check.check('coverage including negative bases', (total, signed) == expected)
    pairs, meetings, shifted, error = compare(limit, depth)
    check.check('translated hit records', error is None, str(error))
    expected = (768, 125, 125) if args.quick else (61440, 2726, 1021)
    check.check('meeting and halving coverage', (pairs, meetings, shifted) == expected)
    check.check('odd ancestor of 32', hit(85) == (32, 3, 1))
    check.check(
        'separate targets with a common tail from eight',
        step(5) == 8
        and step(32) == 16
        and step(16) == 8
        and hit(8) == (1, 3, 0)
        and step(1) == 2
        and step(2) == 1,
    )
    print('Lifts, negative bases at positive depth', total, signed)
    print('Floor pairs, meetings, halving tests', pairs, meetings, shifted)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
