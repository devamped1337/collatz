"""Enclose the entropy inequalities for every row of L15529.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15529_minimum_growth_at_bounded_odd_spread/evidence/main.py
Both modes use integer counts and 160-bit Arb intervals in python-flint.
The quick run shortens only the rational rotation controls. Both take a
few seconds or less. No nontrivial positive integer cycle is known.
This tests the numerical steps, not the asymptotic arguments.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path

from flint import arb, ctx

from tools import Checker, evidence_parser

J = 200
# 100 S_0, 1000 beta_0, uJ, 100 nu, 100 k
ROWS = (
    (400, 2532, 155, 43, 28),
    (401, 2526, 155, 43, 28),
    (405, 2496, 155, 41, 28),
    (410, 2469, 156, 43, 28),
    (415, 2443, 156, 41, 28),
    (420, 2418, 156, 41, 28),
    (425, 2391, 156, 39, 28),
    (430, 2362, 157, 39, 28),
    (435, 2340, 157, 35, 20),
    (440, 2312, 158, 33, 20),
    (445, 2277, 160, 33, 20),
    (450, 2245, 162, 33, 16),
    (455, 2218, 164, 35, 16),
    (460, 2192, 166, 39, 12),
    (465, 2161, 169, 45, 12),
    (470, 2147, 0, 0, 0),
    (474, 2138, 0, 0, 0),
)


def check_table(check):
    page = Path(__file__).resolve().parents[1] / '_index.md'
    scales = (100, 1000, J, 100, 100)
    rows = []
    for line in page.read_text().splitlines():
        if line.startswith('| 4'):
            values = [Q(x.strip() or 0) for x in line.split('|')[1:-1]]
            rows.append(tuple(x * y for x, y in zip(values, scales, strict=True)))
    check.check('all 17 rows match the card', tuple(rows) == ROWS and len(rows) == 17)


def rotations(limit):
    """Test the phase inequalities at rational steps and grid endpoints."""
    count = 0
    for m in range(2, limit + 1):
        for step in range(m):
            z = 2 * step - m
            cap = 2 * m - 3 * step
            if gcd(m, step) != 1 or not 0 < cap < 2 * z:
                continue
            for width in range(1, cap):
                count += 1
                chains = [0, 0]
                for y in range(m - width, m):
                    phase = [(y + j * step) % m for j in range(-4, 5)]
                    if phase[2] >= m - width:
                        continue
                    double = int(phase[6] >= m - width)
                    visits = [j - 4 for j, v in enumerate(phase) if v >= m - width]
                    if visits != ([0, 2] if double else [0]):
                        return False
                    pattern = tuple(
                        1 + (v + step >= m) for v in phase[1 : 6 + 2 * double]
                    )
                    if pattern != (1, 2) * (2 + double) + (2,):
                        return False
                    chains[double] += 1
                pairs = max(0, width - z)
                if chains != [width - 2 * pairs, pairs]:
                    return False
    return count


def alphabets(check):
    """Count all ordered pairs by residue, retaining nonzero multiplicities."""
    histograms = {}
    patterns = ((2,), (1, 2), (1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2))
    for q, exponents in zip((2, 3, 24, 90), patterns, strict=True):
        length = len(exponents)
        choices = [(1, 2, 4) if j in (3, 5) else (1, 2) for j in range(length)]
        values = []
        for word in product(*choices):
            if any(
                2 * x > y << f
                for x, y, f in zip(word[:-1], word[1:], exponents[:-1], strict=True)
            ):
                continue
            carry, scale = 0, 1
            for mark, f in zip(word, exponents, strict=True):
                carry, scale = 3 * carry + scale * mark, scale << f
            values.append(carry)
        if q == 24:
            check.check(
                'two distinct differences at residue 216',
                {383, 599, 653} <= set(values)
                and (383 - 653) % 243 == (599 - 383) % 243 == 216,
            )
        counts = Counter((x - y) % 3**length for x, y in product(values, repeat=2))
        diagonal = counts.pop(0)
        check.check(f'alphabet of size {q}', len(values) == diagonal == q)
        histograms[q] = Counter(counts.values())
    check.check(
        'ordinary nonzero residues', histograms[2] == {1: 2} and histograms[3] == {1: 6}
    )
    return histograms


def log(x):
    return arb(x).log() / arb(2).log()


def entropy(check, counts):
    theta = log(3)
    a, z = 2 - theta, 2 * theta - 3
    charge = {2: arb('1.44'), 3: arb(2), 24: arb('4.72'), 90: arb('6.54')}
    check.check('two symbols', charge[2] * arb(2).log() < 1)
    check.check('three symbols', charge[3] == 2)
    for q in (24, 90):
        check.check(f'{q} symbols', charge[q] * (q - 2) < (q - 1) * log(q - 1))
    check.check('range for all phases', log(arb(474) / 400) < 5 - 3 * theta < 2 * z)
    h = arb(73) / 25
    lower = (1 + h) * theta / (a * log(arb(3) ** h + 6) + z * log(arb(2) ** h + 2))
    check.check('ordinary letters alone at spread four', lower > arb('2.38544'))

    def gamma(r):
        return (3 * r - theta).max((5 * r - theta) / 4)

    def price(f, v, mass, k):
        h = mass / (1 - v)
        if not h > 1:
            raise ArithmeticError('entropy order not certified above one')
        total = arb(0)
        for q in f:
            moment = sum(n * arb(r) ** h for r, n in counts[q].items())
            term = arb(q) ** h + arb(2) ** (k * charge[q] / (1 - v)) * moment
            total += f[q] * log(term)
        return (1 - v) * total

    for spread, beta, end, weight, bonus in ROWS:
        width = log(arb(spread) / 400)
        # Equality at 4.50 follows from 4.50/4 = 9/8.
        if spread < 450:
            freq = (z - width, a - 2 * width, width, arb(0))
        elif spread == 450:
            freq = (arb(0), a - 2 * z, z, arb(0))
        else:
            freq = (arb(0), a - z - width, 2 * z - width, width - z)
        f = dict(zip(charge, freq, strict=True))
        check.check(
            f'letter frequencies at {spread}/100',
            all(x.is_zero() or x > 0 for x in freq),
        )

        three_fourths = arb(3) / 4
        base = price(f, three_fourths, three_fourths, arb(0))
        target = 1000 * theta / beta
        name = f'{spread}/100'
        check.check(f'base ensures exponent above two at {name}', base < theta / 2)
        if not end:
            gap = target - base
            check.check(f'base margin at {name}', gap > arb('.000039'), str(gap))
            print(name, 'base margin', gap.str(9))
            continue

        u, nu, k = arb(end) / J, arb(weight) / 100, arb(bonus) / 100
        check.check(
            f'projection ranges at {name}',
            120 < end < J and 0 < nu < 1 and k > 0 and target < base,
        )
        left = (target - nu * gamma(target)).min(base - nu * gamma(base))
        gap = left - price(f, u, (1 - nu) * u, arb(0))
        check.check(f'projection margin at {name}', gap > arb('.000168'), str(gap))
        c = sum(f[q] * log(q) for q in f)
        correction = sum(f[q] * charge[q] * (q - 1) / q for q in f)
        bound = 120 * c / J
        for j in range(120, end):
            cost = price(f, arb(j) / J, u, k)
            slope = c - correction + (cost - 2 * target + bound) / k
            bound += c.min(slope) / J
        check.check(
            f'iteration margin at {name}',
            target - bound > arb('.000168'),
            str(target - bound),
        )
        print(
            name,
            'projection and iteration margins',
            gap.str(9),
            (target - bound).str(9),
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    ctx.prec = 160
    check_table(check)
    limit, expected = (20, 13) if args.quick else (100, 2443)
    check.check(
        f'rational rotations through denominator {limit}', rotations(limit) == expected
    )
    entropy(check, alphabets(check))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
