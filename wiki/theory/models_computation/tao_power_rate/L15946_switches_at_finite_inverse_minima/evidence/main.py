"""Check the signed core and finite lifts of cost minima.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15946_switches_at_finite_inverse_minima/evidence/main.py
at repository root. Allow a second. These integer and rational
checks use the shared tools and include the small finite proof cases.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import prod

from tools import Checker, evidence_parser


def step(x: int, offset: int) -> tuple[int, int]:
    """Return the odd part and duration for one odd departure."""
    y = 3 * x + offset
    gap = (y & -y).bit_length() - 1
    return y >> gap, gap


def core(checker: Checker) -> None:
    """Find the small hits and compare all short external paths."""
    hits = []
    for a in range(-11, 40, 2):
        seen = set()
        x = a
        while x != 29 and x not in seen and len(seen) < 1000:
            seen.add(x)
            x, _ = step(x, 37)
        checker.check(f'termination for {a}', x == 29 or x in seen)
        if x == 29:
            hits.append(a)
    checker.check('small hits', hits == [-3, 7, 21, 25, 29, 31])

    graph = {121: (25, 4), 25: (7, 4), 7: (29, 1), 29: (31, 2),
             31: (65, 1), 65: (29, 3), -3: (7, 2), 21: (25, 2)}
    checker.check('signed arrows', all(step(x, 37) == graph[x] for x in graph))
    base = [F(7), F(121, 12), F(100, 9)]

    def phase(i: int) -> F:
        return base[i % 3] * F(64, 27) ** (i // 3)

    def correction(x: int) -> F:
        return 1 + F(37, 3 * x)

    ratios = [phase(i) / phase(i - 1) for i in range(3)]
    checker.check('phase increments', ratios == [F(112, 75), F(121, 84), F(400, 363)])
    parents = {7: (137, 6), 121: (149, 2), 25: (521, 6),
               29: (297, 5), 31: (153, 4), 65: (161, 3)}
    bounds = []
    for b, expected in parents.items():
        z, gap = next((x, g) for x in range(41, 523, 2) if x not in graph
                      for y, g in [step(x, 37)] if y == b)
        checker.check(f'first parent of {b}', (z, gap) == expected)
        x = b
        i = label = 1
        while x != 29:
            x, g = graph[x]
            label -= g
            i -= 1
        ratio = b * F(2) ** label / F(3) ** i / phase(i)
        checker.check(f'unit ratio for {b}', ratio == 1 if b in (7, 121, 25) else ratio > 1)
        for length in range(1, 4):
            gain = prod(ratios[(i - j) % 3] for j in range(length))
            bounds.append(ratio * gain / correction(z) / correction(41) ** (length - 1))
    checker.check('outside minimum', len(bounds) == 18 and min(bounds) == F(521, 484))
    checker.check('full triples', prod(ratios) > correction(41) ** 3)


def lifts(checker: Checker, n: int) -> None:
    """Use the smallest positive even parameter for each budget."""
    t = next(t for t in range(2, 75, 2) if (29 + 3 ** (n + 1) * t) % 37 == 0)
    target = (29 + 3 ** (n + 1) * t) // 37
    correct = True
    for depth in range(1, n + 1):
        k, r = divmod(depth - 1, 3)
        for row in (((7, 1), (25, 5), (121, 9)), ((7, 1), (-3, 3), (21, 7))):
            a, b = row[r]
            duration = 6 * k + b
            x, rem = divmod(a + 2**duration * 3 ** (n + 1 - depth) * t, 37)
            correct &= rem == 0 and x > 0 and x % 2 == 1 and x % 3 == a % 3
            for _ in range(depth):
                x, g = step(x, 1)
                duration -= g
            correct &= x == target and duration == 0
    checker.check(f'lifts through depth {n}', correct)


def main() -> int:
    budget = 5 if evidence_parser(__doc__).parse_args().quick else 30
    checker = Checker()
    core(checker)
    for n in range(1, budget + 1):
        lifts(checker, n)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
