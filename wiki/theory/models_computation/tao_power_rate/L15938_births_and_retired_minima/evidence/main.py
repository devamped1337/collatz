"""Compare birth arrows with forward components and count half-peak chains.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15938_births_and_retired_minima/evidence/main.py
from the repository root with Python and the shared tools.
Use integer arithmetic through height 16384 (2048 with --quick).
The checks take a few seconds and do not decide any infinite path.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def power(b: int) -> int:
    """Count powers of two in b+1."""
    return ((b + 1) & -(b + 1)).bit_length() - 1


def peak(b: int) -> int:
    """Use the explicit height formula."""
    k = power(b)
    return 3**k * ((b + 1) >> k) - 1


def forward(height: int, root: dict[int, int], arrows: dict[int, int]) -> None:
    """Group all starts, including multiples of three, by exit or cycle."""
    groups: dict[int, list[int]] = defaultdict(list)
    for start in range(1, height + 1):
        x = start
        seen: dict[int, int] = {}
        while x <= height and x not in seen:
            seen[x] = len(seen)
            x = step(x)
        if x <= height:
            x = -min(list(seen)[seen[x] :])
        if start % 3:
            groups[x].append(start)

    for end, sites in groups.items():
        first = sites[0]
        births = {x for x in sites if x % 18 in (1, 5, 7, 13)}
        if any(root[x] != first for x in sites):
            raise ArithmeticError(f'component at {(height, first)}')
        path = set()
        b = first
        while b > 0:
            if b in path or b not in births:
                raise ArithmeticError(f'path from {(height, first)}')
            path.add(b)
            if b not in arrows:
                break
            b = arrows[b]
        if b > 0:
            if end < 0:
                raise ArithmeticError(f'pending peak on a cycle at {(height, first)}')
            x = b
            while x <= height:
                x = step(x)
            if end != x or peak(b) <= height:
                raise ArithmeticError(f'exit from {(height, first)}')
        elif end >= 0 or -b not in sites:
            raise ArithmeticError(f'mark at {(height, first)}')
        rest = births - path
        if {arrows[x] for x in rest} != rest:
            raise ArithmeticError(f'permutation at {(height, first)}')


def insert(checker: Checker, limit: int) -> None:
    """Build the matching from actual lower edges and component minima."""
    root: dict[int, int] = {}
    arrows: dict[int, int] = {}
    peaks: dict[int, int] = {}
    counts: Counter[str] = Counter()

    def find(x: int) -> int:
        while root[x] != x:
            x = root[x]
        return x

    for u in range(1, limit + 1):
        if u % 3:
            x = (2 * u - 1) // 3
            old = [find(x)] if x in root and step(x) == u else []
            if step(u) < u:
                old.append(find(step(u)))
            if (not old) != (u % 18 in (1, 5, 7, 13)):
                raise ArithmeticError(f'birth at {u}')
            if (len(old) == 2) != (u % 18 in (2, 8)):
                raise ArithmeticError(f'peak at {u}')
            if not old:
                p = peak(u)
                if p in peaks:
                    raise ArithmeticError(f'repeated peak {p}')
                peaks[p] = u
            if len(old) == 2:
                m, n = old
                b = peaks[u]
                x = b
                while x % 2:
                    x = step(x)
                if x != u:
                    raise ArithmeticError(f'odd run from {b}')
                v = u // 2
                d = max(m, n) if m != n else -u
                arrows[b] = d
                if power(b) == 1:
                    if d != (-2 if b == 1 else b):
                        raise ArithmeticError(f'single odd step from {b}')
                elif v % 4 == 3:
                    counts['half'] += 1
                    if d != v or m >= n:
                        raise ArithmeticError(f'half peak from {b}')
                elif d > 0:
                    counts['other'] += 1
                    if 9 * d > 8 * v - 5 or (m < n and 4 * d > 3 * v + 1):
                        raise ArithmeticError(f'gap from {b}')
                counts['append' if m < n else 'cycle' if n < m else 'mark'] += 1
            root[u] = min(old, default=u)
            for x in old:
                root[x] = root[u]
        if u <= 64 or u.bit_count() == 1:
            forward(u, {x: find(x) for x in root}, arrows)
    processed = {b for p, b in peaks.items() if p <= limit}
    checker.check('all processed peaks', set(arrows) == processed)
    checker.check('distinct outputs', len(set(arrows.values())) == len(arrows))
    checker.check('both sides and closure', all(counts[k] for k in ('append', 'cycle', 'mark')))
    checker.check('both half-height cases', counts['half'] > 0 and counts['other'] > 0)
    print(f'{len(arrows)} arrows through {limit}, {dict(counts)}')


def chains(checker: Checker, length: int) -> None:
    """Count each bounded valuation list in one period of the initial class."""
    bits = 2 + 5 * length
    size = 1 << (bits - 2)
    counts: Counter[tuple[int, ...]] = Counter()
    for b in range(7, 9 * (1 << bits), 36):
        word = []
        for _ in range(length):
            k = power(b)
            if k > 4:
                break
            word.append(k)
            b = peak(b) // 2
            if b % 4 != 3:
                break
        else:
            counts[tuple(word)] += 1
    expected = {
        ks: size >> (sum(ks) + length)
        for ks in product((2, 3, 4), repeat=length)
    }
    checker.check('exact joint counts', counts == expected)
    for r in range(1, 33):
        scale = 1 << (3 * r + 2)
        y = next(scale * j - 5 for j in range(1, 19) if (scale * j - 5) % 18 == 7)
        b = y
        for i in range(1, r + 1):
            b = step(step(b)) // 2
            if b % 36 != 31 or (b + 5) * 8**i != (y + 5) * 9**i:
                raise ArithmeticError(f'forced chain at {(y, i)}')
    checker.check('forced chain through 32 steps', b > y)
    print(f'{size} starting residues, {len(counts)} valuation lists')


def main() -> int:
    """Run all finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    insert(checker, 2048 if args.quick else 16384)
    chains(checker, 2 if args.quick else 3)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
