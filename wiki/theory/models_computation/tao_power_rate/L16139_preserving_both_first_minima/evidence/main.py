"""Count both directions in the classes with identical minimum records.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16139_preserving_both_first_minima/evidence/main.py
Use exact integers and tools. Check octaves b=8,10,12 (quick 8,10)
at r=b//8 and b//2. Allow a few seconds. The tests do not bound the
asymptotic number of good records or establish the conditional law.
"""

from __future__ import annotations

from collections import Counter, defaultdict

from tools import Checker, evidence_parser

Triple = tuple[int, int, int]
Pair = tuple[Triple, Triple]


def step(y: int) -> int:
    """Take a shortcut step."""
    return (3 * y + 1 if y % 2 else y) // 2


def state(y: int, t: int) -> tuple[int, int]:
    """Return site and odd count by direct iteration."""
    j = 0
    for _ in range(t):
        j += y % 2
        y = step(y)
    return y, j


def minimum(y: int) -> Triple:
    """Certify the minimum for these inputs by reaching one."""
    j = 0
    for t in range(y):
        if y == 1:
            return y, t, j
        j += y % 2
        y = step(y)
    raise ValueError('A first visit was not certified within the finite test')


def stop(x: int, record: Pair, b: int, r: int) -> int:
    """Read to the next bit equal to the parity of the two counts' sum."""
    bit = (record[0][2] + record[1][2]) % 2
    for t in range(r + 1, b + 1):
        if (x >> (t - 1)) % 2 == bit:
            return t
    return b


def octave(b: int, r: int, check: Checker) -> None:
    """Compare literal partners with ranks in the stopped classes."""
    size = 1 << b
    records = {
        x: (minimum(x), minimum(x + 1))
        for x in range(size, 2 * size)
        if state(x, r) != state(x + 1, r)
    }
    labels = len(set(records.values()))
    small = set()
    for t in range(b + 1):
        step_size = 1 << t
        totals = Counter(x % step_size for x in records)
        counts = Counter((x % step_size, h) for x, h in records.items())
        if t >= r:
            check.check(
                f'eligible lifts {b} {r} {t}',
                all(n == 1 << (b - t) for n in totals.values()),
            )
        small.update(
            x
            for x, h in records.items()
            if 2 * labels * counts[x % step_size, h] < totals[x % step_size]
        )
    check.check(f'all lengths {b} {r}', 2 * len(small) <= len(records))

    groups = defaultdict(list)
    for x, h in records.items():
        t = stop(x, h, b, r)
        groups[h, t, x % (1 << t)].append(x)
    ends = Counter()
    covered = 0
    for (h, t, residue), starts in groups.items():
        stride = 1 << t
        direct = [
            z for z in range(size + residue, 2 * size, stride) if records.get(z) == h
        ]
        check.check(f'stopped partners {starts[0]}', starts == direct)
        for left in range(len(starts)):
            right = len(starts) - 1 - left
            if 4 * b * (1 + min(left, right)) < size // stride:
                ends[h] += 1
        if max(h[0][1], h[1][1]) > 5 * b:
            continue
        for x, z in zip(starts[::2], starts[1::2], strict=False):
            check.check(
                f'paired paths {b} {r} {x} {z}',
                all(state(x + i, 5 * b) == state(z + i, 5 * b) for i in (0, 1)),
            )
            covered += 2
    check.check(
        f'stopped ranks {b} {r}', all(2 * b * n <= len(records) for n in ends.values())
    )
    print(
        b, r, len(records), labels, len(small), max(ends.values(), default=0), covered
    )


def main() -> int:
    """Run the prescribed and auxiliary survival cuts."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    print('b r eligible records small max_ends covered')
    for b in (8, 10) if args.quick else (8, 10, 12):
        for r in (b // 8, b // 2):
            octave(b, r, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
