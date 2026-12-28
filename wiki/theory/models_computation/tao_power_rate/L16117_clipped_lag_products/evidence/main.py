"""Check the two floor arcs, exact growth tests, and one-active intervals.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence/main.py
Add --quick for a smaller range of starts. Allow a few seconds.
Uses integer arithmetic, fractions, and tools. This probes finite steps
of the proof and cannot test any limit or pair involving a missing visit.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def check_arcs(check: Checker) -> None:
    """Separate all pairs of arcs using rational bounds for the two endpoints."""
    check.check('bounds for c', 3**5 < 2**8 and 3**12 > 2**19)
    check.check('growth over triples', 22**3 < 32 * 7**3)
    check.check('lower threshold', 16**10 < 2 * 15**10)
    check.check('upper threshold', (4 * 15**2) ** 5 > 2 * (3 * 16**2) ** 5)
    width = Fraction(1, 12)
    for i, j, turn in product(range(2), range(2), (-1, 0, 1)):
        gaps = [
            1 - 2 * c + (i - j) * c - turn for c in (Fraction(2, 5), Fraction(5, 12))
        ]
        check.check(f'arcs {i},{j},{turn}', max(gaps) < -width or min(gaps) > width)


def first_count(y: int) -> int:
    """Count shortcut odd departures up to the first hit."""
    count = 0
    for _ in range(512):
        if y == 1:
            return count
        if y % 2:
            y = 3 * y + 1
            count += 1
        y //= 2
    raise ValueError('sample did not reach one by the prescribed cutoff')


def lift(y: int, n: int) -> tuple[list[int], list[int]]:
    """Return lift floor bits and next odd sites from independent lift iteration."""
    bits = []
    odds = []
    for _ in range(n):
        odds.append(y // (y & -y))
        z = 3 * y + (y & -y)
        bits.append(2 + y.bit_length() - z.bit_length())
        y = z
    return bits, odds


def check_pairs(check: Checker, limit: int) -> None:
    """Check exact boundary terms in the triple sum for both orderings."""
    orders = set()
    for x in range(1, limit + 1):
        j, k = first_count(x), first_count(x + 1)
        start, stop = sorted((j, k))
        a, u = lift(x, stop + 3)
        b, v = lift(x + 1, stop + 3)
        check.check(f'hits {x}', (u.index(1), v.index(1)) == (j, k))
        check.check(f'zero tails {x}', not any(a[j:]) and not any(b[k:]))
        diff = [p - q for p, q in zip(a, b, strict=True)]
        active = u if j > k else v
        for end in range(start, stop):
            if active[end] < 7:
                stop = end
                break
        if stop - start < 3:
            continue
        orders.add(j > k)
        word = [abs(t) for t in diff[start:stop]]
        signed = sum(diff[i] * diff[i + 2] for i in range(start, stop - 2))
        lost = 2 * (word[0] + word[-1]) + word[1] + word[-2]
        check.check(
            f'active triple sum {x}',
            signed == 3 * sum(word) - lost - len(word) + 2,
        )
    check.check('both arrival orders', orders == {False, True})


def main() -> int:
    """Run exact proof-step checks at the requested coverage."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 64 if args.quick else 1024
    check_arcs(check)
    check_pairs(check, limit)
    print('Neighbor pairs through', limit)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
