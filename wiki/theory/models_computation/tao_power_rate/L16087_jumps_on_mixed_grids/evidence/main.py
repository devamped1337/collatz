"""Check the balanced sine weights and the odd-site clock in L16087.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16087_jumps_on_mixed_grids/evidence/main.py
Both modes use exact integer counts. Allow a few seconds.
No numerical approximation of the limiting laws is used.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def parity_data(x: int, time: int) -> tuple[int, int]:
    """Return the count up to time and the next parity sign."""
    count = 0
    for _ in range(time):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return count, 2 * (x % 2) - 1


def check_grids(n: int, h: int, check: Checker) -> int:
    """Count the retained pairs directly, including the positive midpoint."""
    power = 1 << n
    scale = 3**h
    modulus = power * scale
    half = modulus // 2
    k = n // 2
    balanced = [s for s in range(power) if parity_data(s, n)[0] == k]
    inverse = pow(scale, -1, power)
    previous = Counter()
    for i in range(1, n):
        step = 1 << (n - i)
        counts = Counter()
        for s in balanced:
            for a in range(scale << i):
                r = (scale * s - step * a) % modulus
                if min(r, modulus - r) <= scale // 2:
                    continue
                if r > half:
                    r -= modulus
                counts[r] += 1
        expected = Counter()
        differences = Counter()
        for r in range(1 - half, half + 1):
            if 2 * abs(r) <= scale:
                continue
            q, sign = parity_data(r * inverse % power, n - i)
            if 0 <= k - q <= i:
                expected[r] = comb(i, k - q)
            if i > 1:
                differences[r] = (
                    i * (2 * previous[r] - counts[r])
                    - sign * (n - i - 2 * q) * counts[r]
                )
        check.check(f'pair counts at {n} {h} {i}', counts == expected)
        if i > 1:
            check.check(f'adjacent sign at {n} {h} {i}', not any(differences.values()))
        previous = counts
    return (n - 1) * modulus


def check_clock(depth: int, horizon: int, check: Checker) -> int:
    """Count odd observations by forward steps and then by inverse words."""
    scale = 3**depth
    radius = 2 * scale
    forward = Counter()
    for start in range(-radius, radius + 1):
        y = start
        denominator = scale
        count = 0
        for t in range(horizon + 1):
            if y % 2:
                forward[start, count, t, y] += 1
                if count == depth:
                    break
                count += 1
                denominator //= 3
                y += denominator
            y //= 2

    inverse = Counter()
    for t in range(horizon + 1):
        unrestricted = Counter()
        forced = Counter()
        for word in product((0, 1), repeat=t):
            e = sum(word)
            if e > depth:
                continue
            unrestricted[e] += 1
            if t and word[0]:
                forced[e] += 1
            offset = 0
            for i, bit in enumerate(word):
                if bit:
                    offset = 3 * offset + (1 << i)
            shift = 3 ** (depth - e) * offset
            lower = -((radius - shift) >> t)
            upper = (radius + shift) >> t
            for y in range(lower | 1, upper + 1, 2):
                start = (y << t) - shift
                inverse[start, e, t, y] += 1
        check.check(
            f'time weights at {depth} {t}',
            all(
                unrestricted[e] == comb(t, e)
                and (not t or not e or forced[e] == comb(t - 1, e - 1))
                for e in range(min(depth, t) + 1)
            ),
        )
    check.check(f'forward and inverse at depth {depth}', forward == inverse)
    return forward.total()


def main() -> int:
    """Test the grid counts and clock for each displayed denominator."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    size, depth = (6, 2) if args.quick else (8, 3)
    grids = sum(
        check_grids(n, h, check)
        for n in range(4, size + 1, 2)
        for h in range(depth + 1)
    )
    visits = sum(check_clock(d, size, check) for d in range(1, depth + 1))
    check.check(
        'grid and observation totals',
        (grids, visits) == ((4784, 117) if args.quick else (86400, 510)),
    )
    print('Grid cells and odd observations', grids, visits)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
