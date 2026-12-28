"""Test the carry projection identity, graph bounds, and concavity for L16084.

From the repository root run
uv run --no-sync python -O wiki/theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/evidence/main.py
Use tools and Python integers. Full covers odd starts through 255,
graphs on three vertices per side, and binary laps of length eight.
Quick covers 63, two, and five. Both take a few seconds or less.
No nontrivial integer cycle, asymptotic rate, or separation theorem is tested.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import permutations, product

from tools import Checker, evidence_parser


def carries(check: Checker, upper: int, n: int) -> None:
    """Compare chronological integer carries with the final modular label."""
    clock = [(3**j).bit_length() - 1 for j in range(n + 1)]
    modulus = 3**n
    for first in range(1, upper + 1, 2):
        x, total = first, 0
        marks = []
        for i in range(n):
            # The common shift n makes every mark integral since total >= i.
            marks.append(2 ** (n + total - clock[i]))
            y = 3 * x + 1
            gap = (y & -y).bit_length() - 1
            x = y >> gap
            total += gap
        terminal = x * 2 ** (n + total - clock[n])
        for a in range(1, n - 1):
            for stop in range(a + 1, n):
                carry = 0
                for j in range(a, stop):
                    carry = 3 * carry + 2 ** (clock[j] - clock[a]) * marks[j]
                outside = sum(
                    3 ** (n - 1 - j) * pow(2, clock[j] - clock[n], modulus) * marks[j]
                    for j in range(n)
                    if j < a or j >= stop
                )
                s, e = n - stop, n - a
                piece = 3**s * pow(2, clock[n - e] - clock[n], modulus) * carry
                check.check(
                    f'carry {first}, {a}, {stop}',
                    (piece + outside - terminal) % modulus == 0,
                )


def graphs(check: Checker, size: int) -> None:
    """Use all degree classes and both orientations on small simple graphs."""
    grid = list(product(range(size), repeat=2))
    for mask in range(1, 2 ** len(grid)):
        edges = [edge for i, edge in enumerate(grid) if mask >> i & 1]
        for orientation in (0, 1):
            if orientation:
                edges = [(v, u) for u, v in edges]
            left = Counter(u for u, v in edges)
            right = Counter(v for u, v in edges)
            classes = defaultdict(list)
            for u, v in edges:
                classes[left[u].bit_length() - 1, right[v].bit_length() - 1].append(
                    (u, v)
                )
            labels = [size * u + v for u, v in edges]
            differences = Counter(x - y for x, y in permutations(labels, 2))
            bound = max(differences.values(), default=0)
            for (a, d), kept in classes.items():
                pairs = [(u, w) for (u, v), (w, z) in permutations(kept, 2) if v == z]
                case = (mask, orientation, a, d)
                check.check(
                    f'degree lower bound {case}',
                    (len(pairs) + len(kept)) * len(edges) >= len(kept) ** 2 * 2**d,
                )
                for k in (2, 3):
                    # Piece i of left vertex u has integer carry (i+1)u.
                    records = Counter(
                        tuple(j * (u - w) for j in range(1, k + 1)) for u, w in pairs
                    )
                    sizes = [
                        Counter(j * (u - w) for u, w in product(left, repeat=2))
                        for j in range(1, k + 1)
                    ]
                    for vector, count in records.items():
                        ceiling = 2 ** (a + 1)
                        for i, z in enumerate(vector):
                            ceiling *= sizes[i][z]
                        check.check(
                            f'multiplicity {case}, {vector}',
                            count <= min(bound, ceiling),
                        )
                    check.check(
                        f'pair upper bound {case}, {k}',
                        len(pairs) ** k
                        <= bound ** (k - 1) * 2 ** (a + 1) * len(left) ** (2 * k),
                    )


def entropy(check: Checker, length: int) -> None:
    """Test monotonicity and concavity through integer products of counts."""
    for word in product((1, 2), repeat=length):
        powers = []
        for width in range(length + 1):
            counts = Counter((word + word)[i : i + width] for i in range(length))
            value = 1
            for count in counts.values():
                value *= count**count
            powers.append(value)
        for width in range(1, length):
            a, b, c = powers[width - 1 : width + 2]
            check.check(f'entropy {word}, {width}', a >= b >= c and b * b <= a * c)


def main() -> int:
    """Run the three finite tests at the selected sizes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    carries(check, 63 if args.quick else 255, 8 if args.quick else 12)
    graphs(check, 2 if args.quick else 3)
    entropy(check, 5 if args.quick else 8)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
