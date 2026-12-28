"""Check trit lifts, fair gap drift, and strict ballot multiplicities.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence/main.py
Add --quick for shorter words. Both modes use Python integers and tools.
Allow a few seconds. No test establishes a limiting distribution.
"""

from __future__ import annotations

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def iterate(x: int, n: int) -> tuple[int, int]:
    """Return the shortcut site and accumulated odd count."""
    count = 0
    for _ in range(n):
        bit = x % 2
        x = (3**bit * x + bit) // 2
        count += bit
    return x, count


def check_lifts(check: Checker, s: int) -> None:
    """Compare all three trit positions with direct iteration on 27 lifts."""
    found = set()
    for d, intercept in ((0, 1), (1, -7), (2, 5), (0, -2)):
        for y in range(1 << s):
            x = 3**d * y + intercept
            first, j = iterate(y, s)
            second, k = iterate(x, s)
            p = d + k
            first_high = j >= p
            found.add((first_high, j == p))
            gap = 3 ** abs(j - p)
            q = first - gap * second if first_high else second - gap * first
            residue = (first * 2**s - 3**j * y) * pow(2**s, -1, 3 ** (j + 3))
            seen = set()
            valid = True
            for t in range(27):
                z = y + (t << s)
                u, a = iterate(z, s)
                v, b = iterate(3**d * z + intercept, s)
                expected = residue + 3**j * pow(2**s, -1, 27) * (z % 27)
                relation = u - gap * v if first_high else v - gap * u
                if (a, b, relation) != (j, k, q) or (u - expected) % 3 ** (j + 3):
                    valid = False
                seen.add((u // 3**j) % 27)
            check.check(f'lifts {d},{intercept},{y}', valid and len(seen) == 27)
    check.check(
        'both orders and ties', found == {(False, False), (True, False), (True, True)}
    )


def check_gaps(check: Checker, n: int) -> None:
    """Compare the two sides of the tie drift over all low-bit classes."""
    for t in range(1, n + 1):
        moves = 0
        gaps = 0
        for x in range(1 << t):
            y, z = x, x + 1
            gap = 0
            for _ in range(t):
                a, b = y % 2, z % 2
                moves += int(gap == 0 and a != b)
                gap += a - b
                y, z = (3**a * y + a) // 2, (3**b * z + b) // 2
            gaps += abs(gap)
        check.check(f'gap drift {t}', gaps == moves and gaps >= 2**t)


def check_ballot(check: Checker, n: int) -> None:
    """Compare strict avoidance with the exact conditional factor."""
    for t in range(1, n + 1):
        outcomes = Counter()
        for word in range(1 << t):
            height = 0
            for j in range(t):
                height += 1 if word & (1 << j) else -1
                if height == 0:
                    break
            else:
                outcomes[height] += 1
        for k in range(t + 1):
            endpoint = 2 * k - t
            check.check(
                f'ballot {t},{endpoint}',
                t * outcomes[endpoint] == abs(endpoint) * comb(t, k),
            )


def main() -> int:
    """Run the independent finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    s, n = (5, 7) if args.quick else (9, 13)
    check_lifts(check, s)
    check_gaps(check, n)
    check_ballot(check, n)
    print('Lift depth, gap and ballot depths through', s, n)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
