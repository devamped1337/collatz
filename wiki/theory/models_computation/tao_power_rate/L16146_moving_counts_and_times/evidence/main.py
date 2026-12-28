"""Check delays, adjusted counts and tilted records on integer paths.

From the repository root run uv run --no-sync python
wiki/theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/evidence/main.py
with optional --quick. Both modes take a few seconds or less.
Only finite identities are tested.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def state(x: int, n: int, j: int) -> tuple[int, int]:
    """Read the counted state with initial count j."""
    for _ in range(n):
        j += x % 2
        x = step(x)
    return x, j


@cache
def landing(x: int) -> tuple[int, int]:
    """Read both clocks at first visit to one on these finite examples."""
    count = 0
    for t in range(1025):
        if x == 1:
            return t, count
        count += x % 2
        x = step(x)
    raise ValueError('finite test horizon exceeded')


def delays(s: int, r: int) -> tuple[int, int] | None:
    """Compare the initial hold and the terminal pair after an actual delay."""
    period = 1 << (s + r)
    entrances = terminal = 0
    for j in (0, 1, 3):
        for v in range(128 * period, 129 * period):
            x = 3**j * v
            y = 3 ** (s // 2) * x >> s
            if state(x, s + r, j) != state(y, r, j + s // 2):
                continue
            entrances += 1
            time, count = landing(x)
            other, other_count = landing(y)
            if time != s + other or count != s // 2 + other_count:
                return None
    for d in range(1, 4):
        for v in range(128 << r, 129 << r):
            for shift in range(3**d):
                y = 3**d * v + shift
                if state(v, r, 0) != state(y, r, d):
                    continue
                terminal += 1
                time, count = landing(v)
                other, other_count = landing(y)
                if time != other or count != d + other_count:
                    return None
    return entrances, terminal


@cache
def tilted(x: int) -> tuple[int, int]:
    """Minimize the sixteenth power of the tilted site up to the first one."""
    path = [x]
    for _ in range(landing(x)[0]):
        path.append(step(path[-1]))
    t = min(range(len(path)), key=lambda i: path[i] ** 16 << i)
    return t, path[t]


def visit(path: list[int], targets: set[int]) -> int | None:
    """This path includes both members of the cycle at one."""
    return next((i for i, y in enumerate(path) if y in targets), None)


def residuals(bound: int) -> set[int] | None:
    """Recover residual times from a single site at the earlier stop."""
    signs = set()
    for x in range(1, bound + 1):
        path = [x]
        for _ in range(landing(x)[0] + 2):
            path.append(step(path[-1]))
        h, site = tilted(x)
        first = next(i for i, y in enumerate(path) if tilted(y)[0] == 0)
        if first != h:
            return None
        for targets in ({1}, {2}, {5, 32}):
            hit = visit(path, targets)
            u = min(h, hit) if hit is not None else h
            residual, other = tilted(path[u])
            later = visit(path[u:], targets)
            if residual + u != h or other != site:
                return None
            if hit is None:
                if later is not None:
                    return None
            elif later is None or later - residual != hit - h:
                return None
            else:
                signs.add((hit > h) - (hit < h))
    return signs


def main() -> int:
    """Use all low words and three finite target sets."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    s, r, bound = (4, 5, 128) if args.quick else (6, 7, 1024)
    expected = (273, 62) if args.quick else (4002, 294)
    check.check('delayed landing triples', delays(s, r) == expected)
    check.check('first tilted site and residuals', residuals(bound) == {-1, 0, 1})
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
