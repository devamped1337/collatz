"""Compare the prescribed words and their least sources with every small start.

Run from the repository root with the repository tools and integer arithmetic.
uv run --no-sync python wiki/theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence/main.py
Allow a few seconds. Quick mode keeps the smaller grid and the
nontrivial marking test. No finite table proves the asymptotics.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def step(y: int) -> int:
    """Apply the shortcut."""
    return (3 * y + 1) // 2 if y % 2 else y // 2


def advance(y: int, t: int) -> tuple[int, int]:
    """Compute the site and count of odd departures."""
    odd = 0
    for _ in range(t):
        odd += y % 2
        y = step(y)
    return y, odd


def strict(y: int) -> bool:
    """Check strict arrival at one by integer powers."""
    path = []
    while y != 1:
        if len(path) >= 600:
            raise ValueError('unresolved target')
        path.append(y)
        y = step(y)
    return all(v**128 > 1 << j for j, v in enumerate(reversed(path), 1))


def planted(check: Checker, h: int, u: int) -> dict[int, set[int]]:
    """Build each word by its affine correction and check all lifts directly."""
    p = 5 * h // 2
    multiplier = 3 ** (2 * h)
    targets = defaultdict(set)
    ok = True
    for double in combinations(range(h), h // 2):
        word = '1' * h + ''.join('10' if j in double else '1' for j in range(h))
        correction = 0
        for i, bit in enumerate(word):
            if bit == '1':
                correction = 3 * correction + (1 << i)
        v = -correction * pow(multiplier, -1, 1 << p) % (1 << p)
        f = (multiplier * v + correction) >> p
        ok &= 0 <= f < multiplier
        residues = set()
        for high in range(1 << u, 2 << u):
            z = (high << p) + v
            y = z
            for bit in word:
                ok &= y % 2 == int(bit)
                y = step(y)
            ok &= z < 1 << (p + u + 1) and y == multiplier * high + f
            residues.add(y % (1 << u))
            targets[f % 3**h].add(y)
        ok &= len(residues) == 1 << u
    check.check(
        f'{h} blocks, binary lifts and ternary residues',
        ok
        and len(targets) == comb(h, h // 2)
        and all(len(row) == 1 << u for row in targets.values()),
    )
    return targets


def grid(check: Checker, h: int, m: int, runs: int) -> None:
    """Follow every start to one and record all visits to the target interval."""
    x = 1 << (m - 1)
    u = m - 2 - 5 * h // 2
    bottom = 3 ** (2 * h) << u
    modulus = 3**h
    words = planted(check, h, u)
    least = {1: (1, 0), 2: (1, 1)}
    minimum = {}
    excluded = set()
    early = {}
    late = Counter()
    short = 0
    residues_ok = True
    min_odd = m
    for start in range(1, x + 1):
        y = start
        count = odd = prior = 0
        for t in range(601):
            if y == 1:
                break
            if y not in least:
                least[y] = start, t
            if bottom <= y < 2 * bottom:
                minimum[y] = min(count, minimum.get(y, count))
                min_odd = min(min_odd, odd)
                if count <= runs:
                    residue = y % modulus
                    excluded.add(residue)
                    if t < m:
                        short += 1
                        if odd >= h:
                            key = t, start % (1 << t)
                            residues_ok &= early.setdefault(key, residue) == residue
                    else:
                        late[start] += 1
            parity = y % 2
            if parity:
                odd += 1
                count += 1 - prior
            prior = parity
            y = step(y)
        else:
            raise ValueError(f'unresolved start {start}')
    check.check(
        f'short residues and long visit counts through {x}',
        residues_ok
        and bool(early)
        and bool(late)
        and max(late.values()) <= 4 * runs + 3,
    )
    survivors = set(words) - excluded
    groups = defaultdict(list)
    strict_count = 0
    valid = True
    for residue in survivors:
        for y in words[residue]:
            first, date = least[y]
            v = first
            for _ in range(date):
                valid &= least[v][0] == first
                v = step(v)
            valid &= first % 2 == 1 and v == y and minimum[y] > runs
            if y % 2 and strict(y):
                strict_count += 1
            marker, j = advance(y, u)
            if 2 * j <= u:
                valid &= marker < 2 * 3 ** (2 * h + j)
                groups[first].append((date, marker))
    marked = set()
    selected = 0
    for first, group in groups.items():
        end = max(group)[0]
        skipped = 0
        for date, marker in group:
            selected += 1
            if date + u <= end:
                valid &= marker not in marked and least[marker][0] == first
                marked.add(marker)
            else:
                skipped += 1
        valid &= skipped <= u
    check.check(
        f'least sources, encounter dates, and distinct marks through {x}', valid
    )

    # Also test the size and descent conditions on the entire interval of targets.
    examples = set()
    for y in minimum:
        first, t = least[y]
        if minimum[y] > runs and first**50 > x**49 and 0 < t < m - 1:
            if advance(first, m - 1)[0] < first:
                examples.add(first)
    actual = (
        min_odd,
        short,
        sum(late.values()),
        len(survivors),
        selected,
        len(groups),
        len(marked),
        strict_count,
        len(examples),
    )
    expected = (
        (3, 2283, 2, 5, 55, 51, 2, 40, 78)
        if h == 4
        else (6, 4595, 106, 17, 17, 17, 0, 17, 14)
    )
    check.check(f'counts through {x}', actual == expected, str(actual))


def main() -> int:
    """Test the size bound and one or two full starting ranges."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check('entropy at three fifths', 5**50 < 2**69 * 3**30)
    grid(check, 4, 16, 1)
    if not args.quick:
        grid(check, 6, 18, 2)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
