"""Check identities used to predict neighboring differences.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence/main.py
Allow a few seconds. Use tools, Python integers, and exact fractions.
Test pairs through six bits, and all bit partitions through three
(five and two with --quick). No limiting law or visiting density is tested.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product

from tools import Checker, evidence_parser


def record(x: int, u: int) -> tuple[int, int]:
    """Count odd steps and return the final site."""
    count = 0
    for _ in range(u):
        count += x % 2
        x = 3 * (x // 2) + 2 if x % 2 else x // 2
    return count, x


def lift(y: int, steps: int) -> int:
    """Iterate the map of the length observable."""
    for _ in range(steps):
        y = 3 * y + (y & -y)
    return y


def recovery(u: int, check: Checker) -> int:
    """At B=8u compare the reconstructed late lengths with direct lifts."""
    count = 0
    for v in range((1 << u) + 1):
        j, t = record(v, u)
        for offset in range(1 << u):
            m = (1 << (7 * u)) + offset
            x = (m << u) + v
            reached = 3**j * m + t
            check.check(f'prefix {x}, {u}', record(x, u) == (j, reached))
            direct = lift(x, u)
            restored = lift(reached << u, u - j)
            for _ in range(9):
                check.check(f'late site {x}, {u}', direct == restored)
                direct = lift(direct, 1)
                restored = lift(restored, 1)
            count += 1
    return count


def stopped(u: int, check: Checker) -> tuple[int, int]:
    """Stop at the first within-pair tie or the suffix end."""
    groups = defaultdict(list)
    for v in range((1 << u) - 1):
        j, k = record(v, u)[0], record(v + 1, u)[0]
        if j != k:
            groups[j, k].append(v)
    pairs = early = 0
    for (j, k), group in groups.items():
        for v, w in combinations(group, 2):
            final = moves = 0
            for m in range(1 << u):
                sites = [record((m << u) + z, u)[1] for z in (v + 1, v, w + 1, w)]
                left = right = k - j
                for index in range(u):
                    a, b, c, d = [x % 2 for x in sites]
                    moves += (
                        (a != b) + (c != d) + (a != c) + (b != d) - (a != d) - (b != c)
                    )
                    left += a - b
                    right += c - d
                    if left == 0 or right == 0:
                        early += index + 1 < u
                        break
                    sites = [(3 * x + 1 if x % 2 else x) // 2 for x in sites]
                final += (left - right) ** 2
            check.check(f'stopped {u}, {v}, {w}', moves == final)
            pairs += 1
    return pairs, early


def live(word: tuple[int, ...]) -> bool:
    """Test all two-, three-, and five-place restrictions."""
    return (
        all(sum(word[i : i + 2]) <= 1 for i in range(7))
        and all(sum(word[i : i + 3]) >= 1 for i in range(6))
        and all(sum(word[i : i + 5]) >= 2 for i in range(4))
    )


def detector(check: Checker) -> int:
    """Distinguish exactly one dead row using six unsigned products."""
    dead = (0,) * 8
    words = [dead, *(bits for bits in product((0, 1), repeat=8) if live(bits))]
    for x, y in product(words, repeat=2):
        values = [a - b for a, b in zip(x, y, strict=True)]
        marks = ''.join(str(abs(values[i] * values[i + 2])) for i in range(6))
        detected = '11' not in marks and '00000' not in marks
        check.check(f'detector {x}, {y}', detected == ((x == dead) != (y == dead)))
    return len(words) ** 2


def energy(gram: list[list[int]], bits: tuple[int, ...]) -> Fraction:
    """Sum the two conditional squared means with their class weights."""
    total = Fraction()
    for bit in set(bits):
        group = [i for i, value in enumerate(bits) if value == bit]
        total += Fraction(sum(gram[i][j] for i in group for j in group), len(group))
    return total / sum(row[i] for i, row in enumerate(gram))


def threshold(u: int, check: Checker) -> tuple[int, Fraction]:
    """Exhaust common thresholds and binary encoders on surviving words."""
    low = [record(v, u) for v in range((1 << u) + 1)]
    alive = [v for v in range(1 << u) if low[v] != low[v + 1]]
    size = len(alive)
    gram = [[0] * size for _ in alive]
    for m in range(1 << (4 * u), 2 << (4 * u)):
        heights = [record((m << u) + v, 5 * u)[0] for v in range(len(low))]
        check.check(
            f'merged {u}, {m}',
            all(heights[v] == heights[v + 1] for v in range(1 << u) if v not in alive),
        )
        direct = [[0] * size for _ in alive]
        for h in range(1, 5 * u + 1):
            row = [(heights[v + 1] >= h) - (heights[v] >= h) for v in alive]
            for i, a in enumerate(row):
                if a:
                    for j, b in enumerate(row):
                        direct[i][j] += a * b
        for i, v in enumerate(alive):
            a, b = heights[v : v + 2]
            for j, w in enumerate(alive):
                c, d = heights[w : w + 2]
                check.check(
                    f'four heights {u}, {m}, {v}, {w}',
                    2 * direct[i][j]
                    == abs(b - c) + abs(a - d) - abs(a - c) - abs(b - d),
                )
                gram[i][j] += direct[i][j]
    sign = tuple(int(low[v + 1][0] >= low[v][0]) for v in alive)
    best = max(energy(gram, (0, *tail)) for tail in product((0, 1), repeat=size - 1))
    check.check(f'optimal bit {u}', energy(gram, sign) == best)
    check.check(f'nonconstant classes {u}', energy(gram, (0,) * size) < best)
    return size, best


def main() -> int:
    """Exercise the stopped comparison, recovery, and threshold predictors."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum = 5 if args.quick else 6
    trials = early = sites = 0
    for u in range(1, maximum + 1):
        count, short = stopped(u, check)
        trials += count
        early += short
        sites += recovery(u, check)
    windows = detector(check)
    print('Four-row pairs, early stops, lifts, windows', trials, early, sites, windows)
    check.check('genuine stopping', early > 0)
    check.check('pair coverage', trials == (20 if args.quick else 62))
    check.check(
        'lift coverage', sites == sum(4**u + 2**u for u in range(1, maximum + 1))
    )
    check.check('window coverage', windows == 144)
    expected = [
        (2, Fraction(1)),
        (4, Fraction(1175, 2292)),
        (7, Fraction(142789, 327228)),
    ]
    for u in range(1, 3 if args.quick else 4):
        size, best = threshold(u, check)
        print('Cut, survivors, optimal fraction', u, size, best)
        check.check(f'threshold result {u}', (size, best) == expected[u - 1])
    check.check('degree interval', 3**12 > 2**19 and 3**5 < 2**8)
    check.check(
        'kernel tail', Fraction(51, 49) + Fraction(19, 20) ** 49 < Fraction(113, 100)
    )
    check.check(
        'tail coefficient',
        Fraction(113, 140) ** 2 * Fraction(17, 15) < Fraction(8, 9) ** 2,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
