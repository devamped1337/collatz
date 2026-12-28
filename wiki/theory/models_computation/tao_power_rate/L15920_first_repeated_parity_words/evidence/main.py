"""Check terminal maximization, parity lifting, run starts and overlaps.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/main.py
from the repository root with Python and the shared tools. Allow ten
seconds. Use --quick for smaller finite horizons. All arithmetic is
integral. These checks establish no distributional or dimension limit.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def terminal(checker: Checker, depth: int) -> None:
    """Compare every prefix to all permitted incoming words at that date."""
    modulus = 3**depth
    words = [[(1, 0)]]
    winners = []
    ranking = [(0, 0)] * modulus
    lengths = [-1] * modulus
    for size in range(depth + 1):
        if size:
            words.append([
                (gain * (1 + 2 * bit), offset * (1 + 2 * bit) + (bit << (size - 1)))
                for gain, offset in words[-1]
                for bit in (0, 1)
            ])
        classes = set()
        for gain, offset in words[size]:
            rank = (gain << (depth - size), offset << (depth - size))
            residue = -pow(gain, -1, 2**size) * offset % 2**size
            classes.add(residue)
            value = residue
            for _ in range(size):
                value = (3 * value + 1 if value % 2 else value) // 2
            if value << size != gain * residue + offset:
                raise ValueError(f'wrong affine endpoint at {size}, {residue}')
            base = offset * pow(2**size, -1, gain) % gain
            for y in range(base, modulus, gain):
                if rank == ranking[y]:
                    raise ValueError(f'tie at {size}, {y}')
                if rank > ranking[y]:
                    ranking[y] = rank
                    lengths[y] = size
        checker.check(f'parity lifting at {size}', len(classes) == 2**size)
        winners.append(ranking.copy())

    inverse = (modulus + 1) // 2
    counts = []
    for n in range(depth + 1):
        stack = [(0, z, 0) for z in range(modulus)]
        total = 0
        while stack:
            j, y, code = stack.pop()
            gain, offset = words[j][code]
            rank = (gain << (depth - j), offset << (depth - j))
            best = winners[depth - n + j][y]
            if rank > best:
                raise ValueError(f'missing candidate at {n}, {j}, {y}')
            if rank < best:
                continue
            if j == n:
                total += 1
            else:
                stack.append((j + 1, y * inverse % modulus, 2 * code))
                stack.append((j + 1, (3 * y + 1) * inverse % modulus, 2 * code + 1))
        target = sum(
            rank[0] >> (depth - n)
            for rank, t in zip(ranking, lengths, strict=True)
            if t == n
        )
        checker.check(f'terminal identity at {n}', total == target > 0)
        counts.append(total)
    print('Surviving counts', counts)


def runs(checker: Checker, size: int) -> None:
    """Test the moving deadline and the first eligible second start."""
    schedules = ((2, 3, 4), (3, 3, 3), (4, 2, 3), (3, 4, 2))
    count = 0
    for bits in product((0, 1), repeat=size):
        for offsets in schedules:
            limits = [size - 2 - offset for offset in offsets]
            first = size
            for m, limit in enumerate(limits, 2):
                seen = set()
                for j in range(limit + 1):
                    block = bits[j:j + m]
                    if block in seen:
                        first = min(first, j)
                        break
                    seen.add(block)
            run = size
            for j in range(1, max(limits) + 1):
                m = next(t for t, limit in enumerate(limits, 2) if limit >= j)
                if any(
                    (i == 0 or bits[i - 1] != bits[j - 1])
                    and bits[i:i + m] == bits[j:j + m]
                    for i in range(j)
                ):
                    run = j
                    break
            if first != run:
                raise ValueError(f'wrong repeat at {offsets}, {bits}')
            count += 1
    checker.check('first eligible starts', count == len(schedules) * 2**size)


def shifts(checker: Checker, cap: int) -> None:
    """Count components of both matchings by graph traversal."""
    cases = 0
    for m in range(1, cap + 1):
        for d, e in product(range(-m, m + 1), repeat=2):
            if d == e:
                continue
            graph = {}
            for i in range(m):
                for x, y in ((i, i), (i + d, i + e)):
                    left, right = (0, x), (1, y)
                    graph.setdefault(left, set()).add(right)
                    graph.setdefault(right, set()).add(left)
            unseen = set(graph)
            components = 0
            while unseen:
                components += 1
                stack = [unseen.pop()]
                while stack:
                    fresh = graph[stack.pop()] & unseen
                    unseen.difference_update(fresh)
                    stack.extend(fresh)
            if len(graph) - components != 2 * m:
                raise ValueError(f'cycle at {m}, {d}, {e}')
            cases += 1
    expected = sum(2 * i * (2 * i + 1) for i in range(1, cap + 1))
    checker.check('unequal shifts', cases == expected)


def main() -> int:
    """Check the declared finite ranges."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    depth, size, cap = (4, 8, 5) if args.quick else (7, 13, 12)
    print('Terminal depth, tape length and match bound', depth, size, cap)
    terminal(checker, depth)
    runs(checker, size)
    shifts(checker, cap)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
