"""Test strict arrivals and reflection for L15867.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence/main.py
Use all starts through 2048 and durations through 14, or 128 and 9
with --quick. Test all binary words through 15 or 9 bits. Integer
and rational checks use only the repository tools and take seconds.
Neither a density limit nor an asymptotic error estimate is tested.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def forward(limit, depth, targets):
    """Record strict minima by comparing every tilted forward state."""
    counts = Counter()
    for x in range(1, limit + 1):
        site = x
        odd = peak = 0
        least = None
        for t in range(depth + 1):
            tilted = 2**t * site**128
            if least is None or tilted < least:
                least = tilted
                if site in targets:
                    counts[site, t, odd, peak] += 1
            odd += site % 2
            peak = max(peak, 2 * odd - t - 1)
            site = (3 * site + 1 if site % 2 else site) // 2
    return counts


def tilted(limit, depth, targets, a):
    """Build strict inverse lists, then cancel the tilted weights per row."""
    q = 1 - a
    masses = Counter()
    for z in targets:
        lists = [(z, 0, 0, depth + 2, Fraction(0), Fraction(1))]
        while lists:
            site, h, j, minimum, offset, weight = lists.pop()
            for t in range(h, depth + 1):
                cutoff = Fraction(limit * 3**j, 2**t)
                if z - offset <= cutoff:
                    peak = max(0, 2 * j - t + 1 - minimum)
                    masses[z, t, j, peak] += weight * a ** (t - h)
            for gap in range(1, depth - h + 1):
                parent, remainder = divmod(2**gap * site - 1, 3)
                duration = h + gap
                if remainder or parent**128 <= 2**duration * z**128:
                    continue
                lists.append(
                    (
                        parent,
                        duration,
                        j + 1,
                        min(minimum, 2 * (j + 1) - duration),
                        offset + Fraction(3**j, 2**duration),
                        weight * 3 * q * a ** (gap - 1),
                    )
                )
    counts = {}
    for key, mass in masses.items():
        _, t, j, _ = key
        cutoff = Fraction(limit * 3**j, 2**t)
        counts[key] = (
            limit * mass / (cutoff * (4 * a * q) ** j * (2 * a) ** (t - 2 * j))
        )
    return counts


def reflected_counts(check, depth):
    """Compare ordinary words to (16) without the common probability."""
    cells = 0
    for length in range(depth + 1):
        counts = Counter()
        for word in product((-1, 1), repeat=length):
            excess = 0
            for step in word:
                excess += step
                if excess > 0:
                    break
            else:
                counts[word.count(1)] += 1
        for n in range(length + 1):
            deficit = length - 2 * n
            expected = 2 * (deficit + 1) * comb(length, n) if deficit >= 0 else 0
            check.check(
                f'reflection at {length}, {n}',
                counts[n] * (length + deficit + 2) == expected,
            )
            cells += 1
    return cells


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth, bits = (128, 9, 9) if args.quick else (2048, 14, 15)
    targets = (1, 3, 7, 11)
    rows = forward(limit, depth, targets)
    for a in (Fraction(1, 2), Fraction(3, 5)):
        counts = tilted(limit, depth, targets, a)
        for key in sorted(rows.keys() | counts.keys()):
            check.check(f'weight {a}, {key}', rows[key] == counts.get(key, 0))
    check.check(
        'both outcomes of the barrier test', {k[-1] > 0 for k in rows} == {False, True}
    )
    expected = (64, 70) if args.quick else (225, 390)
    check.check('strict coverage', (len(rows), sum(rows.values())) == expected)
    check.check('each target', {k[0] for k in rows} == set(targets))
    cells = reflected_counts(check, bits)
    check.check('reflection grid', cells == (bits + 1) * (bits + 2) // 2)
    print('Strict rows, paths, reflection cells', len(rows), sum(rows.values()), cells)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
