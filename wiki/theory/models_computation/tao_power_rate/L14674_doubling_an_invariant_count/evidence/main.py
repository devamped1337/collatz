"""Check the parity count behind B(2X+1) - 2B(X) and its bound on 3x-1.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14674_doubling_an_invariant_count/evidence/main.py
Allow one minute; --quick takes a few seconds. Integer arithmetic only,
apart from the last printed line.

For a set B with n in B exactly when 2n in B, let B(X) count its members
through X, let Lo(X) count the n <= X in B with 2n+1 outside B and let
Up(X) count the n <= X outside B with 2n+1 in B. Checks:

- B(2X+1) - 2B(X) - [1 in B] = Up(X) - Lo(X) at every 1 <= X <= N, for a
  set given by odd parts modulo 7 and for three seeded random sets of odd
  parts. N = 20000, or 2000 with --quick.

No nonconstant invariant of 3x+1 is known, so the bound of clause (b) has no
known instance there. The control map 3x-1 (x/2 on even x, (3x-1)/2 on odd
x) has cycles through 1, 5 and 17, and it sends 2n+1 to 3n+1. The claim is
not proved for it. The checks test the counting step of the proof there:

- every n and 3n+1 with n <= N has a complete trajectory into one of the
  three cycles;
- if n and 3n+1 coalesce by date 200, they lie in the same basin;
- for each of the three basins the identity holds and Lo(X) + Up(X) is at
  most the number of n <= X for which n and 3n+1 have not coalesced by date
  200, at every X <= N.

The last line prints, for 3x+1, the number of n <= N for which n and 3n+2
have not coalesced by date 400, divided by N/sqrt(log_2 N). It is an
observation at one size and no check reads it.
"""

from __future__ import annotations

import random
from collections.abc import Callable
from itertools import accumulate
from math import log2, sqrt

from tools import Checker, evidence_parser


def plus(x: int) -> int:
    """Apply the shortcut map 3x+1."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def minus(x: int) -> int:
    """Apply the shortcut map 3x-1."""
    return x // 2 if x % 2 == 0 else (3 * x - 1) // 2


def counts(member: list[int], top: int) -> tuple[bool, list[int]]:
    """Test the identity at every X <= top; return it with Lo + Up."""
    total = list(accumulate(member))
    low = [0] * (top + 1)
    high = [0] * (top + 1)
    ok = True
    for x in range(1, top + 1):
        low[x] = low[x - 1] + (member[x] and not member[2 * x + 1])
        high[x] = high[x - 1] + (member[2 * x + 1] and not member[x])
        ok = ok and total[2 * x + 1] - 2 * total[x] - member[1] == high[x] - low[x]
    return ok, [p + q for p, q in zip(low, high, strict=True)]


def check_identity(chk: Checker, top: int) -> None:
    """Test the identity on sets that are closed under doubling and halving."""
    rng = random.Random(14674)
    tables = [[rng.getrandbits(1) for _ in range(2 * top + 2)] for _ in range(3)]
    rules: list[Callable[[int], int]] = [lambda q: int(q % 7 < 3)]
    rules += [table.__getitem__ for table in tables]
    ok = moved = True
    for rule in rules:
        member = [0] + [rule(n // (n & -n)) for n in range(1, 2 * top + 2)]
        holds, changes = counts(member, top)
        ok = ok and holds
        moved = moved and changes[top] > 0
    chk.check(f'the identity holds for four sets at every X <= {top}', ok and moved)


def basins(top: int) -> list[int]:
    """Label each start through top by its cycle under 3x-1."""
    label = [0] * (top + 1)
    for least in (1, 5, 17):
        x = least
        while True:
            if x <= top:
                label[x] = least
            x = minus(x)
            if x == least:
                break
    for start in range(1, top + 1):
        path = []
        x = start
        while x > top or not label[x]:
            path.append(x)
            x = minus(x)
        for y in path:
            if y <= top:
                label[y] = label[x]
    return label


def apart(step: Callable[[int], int], n: int, partner: int, dates: int) -> bool:
    """Say whether two starts never share site and adjusted count by a date."""
    x, y, gap = n, partner, 1
    for _ in range(dates):
        if x == y and gap == 0:
            return False
        gap += y % 2 - x % 2
        x, y = step(x), step(y)
    return x != y or gap != 0


def check_control(chk: Checker, top: int) -> None:
    """Test the counting step on the three basins of 3x-1."""
    label = basins(3 * top + 1)
    chk.check(
        f'every start through {3 * top + 1} enters one of three cycles of 3x-1',
        all(value in (1, 5, 17) for value in label[1:]),
    )
    failed = [0] + [apart(minus, n, 3 * n + 1, 200) for n in range(1, top + 1)]
    chk.check(
        'starts n and 3n+1 that coalesce lie in one basin',
        all(failed[n] or label[n] == label[3 * n + 1] for n in range(1, top + 1)),
    )
    bound = list(accumulate(failed))
    for least in (1, 5, 17):
        member = [int(value == least) for value in label[: 2 * top + 2]]
        holds, changes = counts(member, top)
        chk.check(
            f'basin of {least}: the identity and the bound hold at every X <= {top}',
            holds
            and changes[top] > 0
            and all(p <= q for p, q in zip(changes, bound, strict=True)),
        )


def main() -> int:
    """Run the checks, then print the observation."""
    args = evidence_parser(__doc__ or 'Check the parity count.').parse_args()
    chk = Checker()
    top = 2000 if args.quick else 20000
    check_identity(chk, top)
    check_control(chk, top)
    left = sum(apart(plus, n, 3 * n + 2, 400) for n in range(1, top + 1))
    print(f'  3x+1: {left} of {top} pairs, ratio {left * sqrt(log2(top)) / top:.2f}')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
