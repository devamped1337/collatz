"""Test finite steps of the effective comparison in L15386.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/main.py
from the repository root. Both modes run all checks using tools and exact
arithmetic. Allow five seconds. The tests cover projection, frequency
truncation and parameter margins. They do not compute the full cutoff.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from math import comb

from tools import Checker, evidence_parser, parity_word


def cell(j: int, w: int, length: int = 2) -> int:
    """Propagate one exponent with base parameter R=3."""
    size = 2**length
    residue = pow(3, 3 + j, size) * w % size
    return j + sum(parity_word(residue or size, length)) - length // 2


def check_translation(checker: Checker) -> None:
    """Test negative exponents without modular inverses in the word pairing."""
    valid = True
    for length in (2, 4, 6, 8):
        size = 2**length
        for j in (-11, -3, 0, 5):
            counts = Counter(cell(j, w, length) - j + length // 2 for w in range(size))
            valid &= all(counts[k] == comb(length, k) for k in range(length + 1))
            for shift in (-9, -3, 0, 1, 7):
                # Solve 3^(-shift) v = w for negative shifts by enumeration.
                for v in range(size):
                    w = 3 ** max(0, -shift) * v % size
                    scaled = 3 ** max(0, shift) * v % size
                    valid &= cell(j + shift, w, length) == shift + cell(
                        j, scaled, length
                    )
    checker.check('translated inputs and increment laws', valid)


def check_projection(checker: Checker) -> None:
    """Resample cells zero and three, each followed by a shared two-cell gap."""
    failures = set()
    for j in range(-3, 4):
        misses = 0
        for a, b, u, v in product(range(4), repeat=4):
            left = cell(cell(cell(j, a), u), v)
            right = cell(cell(cell(j, b), u), v)
            misses += left != right
        failures.add(Fraction(misses, 4**4))
    checker.check(
        'conditional disagreement over common gaps', failures == {Fraction(7, 16)}
    )

    values = {}
    for words in product(range(4), repeat=6):
        j = 0
        for w in words:
            j = cell(j, w)
        values[words] = 1 if j >= 0 else -1

    # Invert the squared conditional means over subsets. Use N^2 as
    # common denominator for the orthogonal component energies.
    size = len(values)
    energies = {}
    for mask in range(64):
        bins = Counter()
        for words, value in values.items():
            bins[tuple(w for i, w in enumerate(words) if mask & (1 << i))] += value
        conditional = 4 ** mask.bit_count() * sum(x * x for x in bins.values())
        energies[mask] = conditional - sum(
            e for s, e in energies.items() if s & mask == s
        )
    selected = sum(e for s, e in energies.items() if s & 9 == 9)

    # Directly subtract each row mean and column mean at fixed gaps.
    squared = 0
    for u, v, w, z in product(range(4), repeat=4):
        table = [[values[a, u, v, b, w, z] for b in range(4)] for a in range(4)]
        rows = list(map(sum, table))
        cols = list(map(sum, zip(*table)))
        for a, b in product(range(4), repeat=2):
            contrast = 16 * table[a][b] - 4 * (rows[a] + cols[b]) + sum(rows)
            squared += contrast**2
    mass = Fraction(selected, size**2)
    checker.check(
        'two-block projection and product bound',
        min(energies.values()) > 0
        and sum(energies.values()) == size**2
        and mass == Fraction(squared, 16**2 * size) == Fraction(1085, 8192)
        and mass <= (2 * max(failures)) ** 2 < 1,
    )


def check_window(checker: Checker) -> None:
    """Cut one sparse frequency after the last occupied group before a hole."""
    slots = 640
    scale = slots * 2049 // 2
    # Relative start, length and signed multiplier. The zero still marks a slot.
    runs = [
        (0, 4, 15),
        (1022, 6, -128),
        (2050, 4, 0),
        (4098, 4, 23),
        (590112, 8, -91),
        (640000, 6, -29),
    ]
    marks = {
        k
        for k in range(slots)
        if any(
            u * slots < (k + 1) * scale and (u + length) * slots > k * scale
            for u, length, _ in runs
        )
    }
    cut = next(k for k in range(slots) if 10 * k >= 9 * slots and k not in marks)
    groups = []
    last = 0
    omitted = []
    for u, length, h in runs:
        if not h:
            continue
        if u * slots >= cut * scale:
            omitted.append((u, length, h))
            continue
        if not groups or any(
            k not in marks for k in range(last, u * slots // scale + 1)
        ):
            groups.append([])
        groups[-1].append((u, length, h))
        last = ((u + length) * slots - 1) // scale
    spans = [(g[0][0], g[-1][0] + g[-1][1]) for g in groups]
    checker.check(
        'half-open slot cut and grouped lengths',
        marks == {0, 1, 2, 4, 576, 624}
        and cut == 577
        and len(groups) == 3
        and 100 * sum(b - a for a, b in spans) <= scale
        and all((c - b) * slots >= scale for (_, b), (c, _) in pairwise(spans)),
    )

    # Clear the final binary denominator before comparing the original
    # retained terms with the coordinates of the grouped vector.
    end = spans[-1][1]
    direct = sum(
        h * 3 ** (u // 2) << (end - u - length)
        for u, length, h in runs
        if u + length <= end
    )
    coords = []
    orders = []
    for group, (a, b) in zip(groups, spans):
        coeff = sum(
            h * 3 ** ((u - a) // 2) << (b - u - length) for u, length, h in group
        )
        if not 0 < abs(coeff) <= len(group) * 2 ** (b - a + 1):
            raise ArithmeticError(('group coefficient', a, b))
        x = coeff * 3 ** (a // 2) << (end - b)
        coords.append(x)
        orders.append((x & -x).bit_length() - 1)
    checker.check(
        'grouped numerator and binary orders',
        sum(coords) == direct != 0
        and all(end - b <= order <= end - a + 1 for order, (a, b) in zip(orders, spans))
        and all(2 * slots * (i - j) >= scale for i, j in pairwise(orders)),
    )

    # The tail must be smaller than half the target bound. Round
    # the desired saving up to an integral number of binary places.
    saving = (17 * scale + 99) // 100
    tail = sum(
        abs(h) * 3 ** (u // 2) << (scale - u - length) for u, length, h in omitted
    )
    # Two-date cells. Budget one extra bit per multiplier.
    cell_bits = (scale // 2).bit_length()
    checker.check(
        'tail and local product margins',
        0 < tail << (saving + 1) < 1 << scale
        and 1000 * slots <= scale
        and Fraction(17 - 1, 100) * scale - slots * (1 + cell_bits)
        > Fraction(scale, 8),
    )


def check_budget(checker: Checker) -> None:
    """Bound the geometric term for a finite subdivision using only counts."""
    m, windows, ratio = 3, 1024, 2**16
    tau = Fraction(1, 200 * m)
    slots, constant = 2**2000, 2**664
    cells = 1000 * slots * ratio**windows * 8
    r = (windows + 4 * m - 1) // (4 * m)
    factor = (4 * constant / tau) ** 2 * Fraction(ratio, slots)
    checker.check(
        'light-window union and squared error budget',
        4 * Fraction(slots, ratio) + 6 < tau * slots / 2
        and 2 * m * (r - 1) < Fraction(windows, 2)
        and 2 * m * tau == Fraction(1, 100)
        and factor * (4 * ratio) ** (8 * m) < 1
        and (m * cells * 2 ** (windows + 100)) ** 2 * factor**r < 1,
    )


def main() -> int:
    """Run all finite checks in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_translation(checker)
    check_projection(checker)
    check_window(checker)
    check_budget(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
