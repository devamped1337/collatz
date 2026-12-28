"""Check word changes, density bounds, countable corrections and row ranks.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/evidence/main.py
Uses the shared tools and the standard library. No input files.
Both modes use exact arithmetic and take seconds or less.
Full mode checks all substitutions on six blocks and all subsets of
the binary cube in dimension three. Quick mode uses smaller lists.
The tests do not decide algebraic independence at infinite precision.
"""

from fractions import Fraction as Fr
from itertools import combinations, product
from math import factorial

from tools import Checker, evidence_parser


WORDS = ('00110', '10001', '10100')


def data(word):
    c = j = 0
    for e in word:
        c = 2 * c + int(e) * 3**j
        j += int(e)
    return c, j


def code(word):
    return Fr(data(word)[0], 2 ** len(word))


def visits():
    den = 2 ** len(WORDS[0])
    x = (-10 * pow(9, -1, den)) % den + den
    end = set()
    for b, w in enumerate(WORDS):
        y = x - b
        for bit in reversed(w):
            if y % 2 != int(bit):
                return False
            y = (3 ** (y % 2) * y + y % 2) // 2
        end.add(y)
    return len(end) == 1


def density(p, rho):
    q = p**2 * (1 - p) ** 3
    unit = Fr(1)
    mass = second = 0
    for letters in product('01', repeat=5):
        word = ''.join(letters)
        d = unit + rho * ((word == WORDS[1]) - (word == WORDS[0]))
        w = p ** word.count('1') * (1 - p) ** word.count('0')
        mass += d * w
        second += d * d * w
    return mass == 1 and second == 1 + 2 * q * rho**2


def offsets(n):
    spacers = ['0', '101', '011', '0001', '1', '001'][:n]
    base = ''
    directions = []
    for spacer in spacers:
        base += spacer + WORDS[0]
        directions.append(Fr(3 ** base.count('1'), 2 ** len(base)))
    codes = set()
    for b in product(range(3), repeat=n):
        track = ''.join(s + WORDS[k] for s, k in zip(spacers, b, strict=True))
        pred = code(base) + sum(k * d for k, d in zip(b, directions, strict=True))
        if pred != code(track):
            return False
        codes.add(pred)
    return len(codes) == 3**n


def corrections(n):
    """Use one new rational entry when a track first becomes available."""
    # For this finite identity set L_j=2 and use entries 1/2 and 1.
    d = [Fr(2 * 9**h, 32**h) for h in range(1, n + 1)]
    base = code(WORDS[0] * n)
    for active in product((0, 1), repeat=n):
        total = sum(x * y for x, y in zip(d, active, strict=True))
        for j in range(1, n + 1):
            for i in (1, 2):
                label = Fr(i, 2)
                track = ''.join(
                    WORDS[i * a if h >= j else 0] for h, a in enumerate(active, 1)
                )
                correction = -label * sum(d[h] * active[h] for h in range(j - 1))
                if base + label * total + correction != code(track):
                    return False
    varied = [Fr(factorial(j) * 9**j, 32**j) for j in range(1, n + 1)]
    return (
        len(
            {
                sum(a * d for a, d in zip(u, varied, strict=True))
                for u in product((0, 1), repeat=n)
            }
        )
        == 2**n
    )


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fr, row))
        for k in range(len(v)):
            if not v[k]:
                continue
            if k not in pivots:
                pivots[k] = [x / v[k] for x in v]
                break
            v = [x - v[k] * y for x, y in zip(v, pivots[k], strict=True)]
    return len(pivots)


def cube(d):
    rows = [(1, *b) for b in product((0, 1), repeat=d)]
    for m in range(1, len(rows) + 1):
        for subset in combinations(rows, m):
            ranks = [rank([row[: k + 1] for row in subset]) for k in range(d + 1)]
            if ranks[0] != 1 or ranks[-1] > m or m > 2 ** (ranks[-1] - 1):
                return False
            if any(
                b - a not in (0, 1) for a, b in zip(ranks[:-1], ranks[1:], strict=True)
            ):
                return False
    face = rows[:4]
    return rank(face) == 3 and all(
        a + d == b + c for a, b, c, d in zip(*face, strict=True)
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    n = 4 if args.quick else 6
    checker.check(
        'Integer word offsets', [data(w) for w in WORDS] == [(10, 2), (19, 2), (28, 2)]
    )
    checker.check('Simultaneous shortcut visits', visits())
    checker.check(
        'One block second moment',
        all(
            density(p, Fr(1, 2**j))
            for p in (Fr(1, 4), Fr(1, 2), Fr(3, 4))
            for j in range(1, n + 1)
        ),
    )
    checker.check('Exact changes including spacer counts', offsets(n))
    checker.check('Earlier omitted terms and varying denominators', corrections(n))
    checker.check('Prefix ranks and four point relation', cube(n // 2))
    rows = [(1, k) for k in range(3)]
    checker.check(
        'Pairwise independence of rows with dependent triple',
        rank(rows) == 2 and all(rank(t) == 2 for t in combinations(rows, 2)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
