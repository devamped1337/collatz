"""Check the lattice path transpose and the common cut comparison.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/main.py
from the repository root with Python and the shared tools. Full mode
takes a few seconds. Use --quick for shorter paths. All tests use
integer arithmetic and concern finite walks only, not convergence.
"""

from __future__ import annotations

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser

State = tuple[int, int, int]
MOVES = ((-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1))


def forward(state: State) -> Counter[State]:
    """Attempt each move with a free middle. All coordinates are doubled."""
    y, x, z = state
    return Counter(
        (
            min(y + 2 * dy, x + 2 * dx - 1),
            x + 2 * dx,
            max(z + 2 * dz, x + 2 * dx + 1),
        )
        for dy, dx, dz in MOVES
    )


def reverse(state: State) -> Counter[State]:
    """Attempt each move with free outer sites. Omit killed states."""
    y, x, z = state
    row: Counter[State] = Counter()
    for dy, dx, dz in MOVES:
        low, high = y + 2 * dy, z + 2 * dz
        if low < high:
            row[low, max(low + 1, min(x + 2 * dx, high - 1)), high] += 1
    return row


def transpose(checker: Checker, bound: int) -> None:
    """Compare all possible successor counts, including blocked attempts."""
    states = pairs = 0
    for gap in range(1, bound + 1):
        for middle in range(1, 2 * gap, 2):
            state = (0, middle, 2 * gap)
            outgoing = forward(state)
            incoming = reverse(state)
            if outgoing.total() != 6 or incoming.total() != (4 if gap == 1 else 6):
                raise ArithmeticError(f'killing at {state}')
            for y, x, z in product((-2, 0, 2), repeat=3):
                other = (y, middle + x, 2 * gap + z)
                if other[0] < other[1] < other[2]:
                    if outgoing[other] != reverse(other)[state]:
                        raise ArithmeticError(f'transpose at {state} and {other}')
                    pairs += 1
            states += 1
    checker.check('all gaps and middle sites', states == bound * (bound + 1) // 2)
    print(f'{states} states, {pairs} ordered pairs')


def cut_tests(checker: Checker, bound: int, steps: int) -> None:
    """Compare forward absorption and reverse projection over all short paths."""
    killed = passed = tests = 0
    for gap in range(1, bound + 1):
        for path in product(MOVES, repeat=steps):
            y, z = 0, gap
            # Include the boundaries and all interior integer starts.
            positions = list(range(gap + 1))
            for dy, dw, dz in path:
                low, high = y + dy, z + dz
                if low == high:
                    killed += 1
                    break
                positions = [
                    low if c == y else high if c == z else c + dw for c in positions
                ]
                y, z = low, high
            else:
                for terminal in range(y, z):
                    # Represent the half-integer cut by its floor.
                    cut = terminal
                    low, high = y, z
                    for dy, dw, dz in reversed(path):
                        low -= dy
                        high -= dz
                        cut = max(low, min(high - 1, cut - dw))
                    for c, end in enumerate(positions):
                        if (end > terminal) != (c > cut):
                            raise ArithmeticError(f'cut at {gap}, {path}, {terminal}, {c}')
                        tests += 1
                passed += 1
    checker.check('all attempted paths', passed + killed == bound * 6**steps)
    checker.check('both outcomes', passed > 0 and killed > 0)
    # The absorbed outer gap has constant mean over all words.
    expected = 6**steps * sum(gap * (gap + 1) for gap in range(1, bound + 1))
    checker.check('total cut comparisons', tests == expected)
    print(f'{passed} surviving, {killed} killed, {tests} comparisons')


def main() -> int:
    """Check short lattice paths including adjacent boundaries."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    transpose(checker, 6 if args.quick else 30)
    cut_tests(checker, 3 if args.quick else 6, 3 if args.quick else 5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
