"""Check the clipped pairing and duration identity of L15575.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/main.py
from the repository root. Both modes use tools and exact arithmetic on
five trit rows and on all durations through twelve for those depths.
The finite checks do not test any limiting assertion.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser, syr_step

DEPTH = 5
DURATION = 12


def require(ok: bool, message: str) -> None:
    """Keep failures visible under optimized Python."""
    if not ok:
        raise ValueError(message)


def trit_rows() -> list[list[Fraction]]:
    """Sum all gap lengths at each residue using periodic parent classes."""
    rows = [[Fraction(1)]]
    for t in range(1, DEPTH + 1):
        q = 3 ** (t - 1)
        period = 2 * q
        require(pow(2, period, 3 * q) == 1, 'gap period')
        row = []
        for y in range(3 * q):
            mass = Fraction()
            for g in range(1, period + 1):
                parent, remainder = divmod((y << g) - 1, 3)
                if not remainder:
                    mass += (3 << (period - g)) * rows[-1][parent % q]
            row.append(mass / ((1 << period) - 1))
        require(sum(row) == 3 * q, 'normalization')
        rows.append(row)
    return rows


def primitive(x: Fraction, cap: Fraction, k: int) -> Fraction:
    """Integrate the kth power of the clipped value from zero to x>=0."""
    t = min(x, cap)
    return t ** (k + 1) / (k + 1) + (x - t) * cap**k


def check_pairing(checker: Checker) -> None:
    """Compare accumulated increments with the row at the first included depth."""
    rows = trit_rows()
    signs = set()
    capped = False
    pairs = 0
    for y in range(1, 3 ** (DEPTH - 1) + 1, 2):
        values = [row[y % len(row)] / y for row in rows]
        entry = next(t for t in range(DEPTH) if y <= 3**t)
        total = Fraction()
        for t in range(1, DEPTH + 1):
            s, v = values[t - 1], values[t]
            delta = (v - s) if y <= 3 ** (t - 1) else Fraction()
            total += delta
            require(total == v - values[min(t, entry)], 'first included increment')
            if t <= entry:
                continue
            pairs += 1
            signs.add((delta > 0) - (delta < 0))
            require(2 * v * delta == v**2 - s**2 + delta**2, 'squared increment')
            for cap in (Fraction(1), Fraction(1, 8)):
                capped |= v > cap and delta != 0
                for k in (1, 2, 3):
                    change = primitive(v, cap, k) - primitive(s, cap, k)
                    require(change <= delta * min(v, cap) ** k, 'clipped tangent')
    checker.check('both signs and zero among included increments', signs == {-1, 0, 1})
    checker.check('an active cap on a changed entry', capped)
    checker.check(f'{pairs} included increments and their tangents', pairs == 63)


def counts() -> Counter[tuple[int, int, int]]:
    """Enumerate the ternary residues from the intermediate partial sums."""
    words = Counter({(0, 0, 0): 1})
    for t in range(1, DEPTH + 1):
        q = 3**t
        for d in range(t, DURATION + 1):
            for cuts in combinations(range(1, d), t - 1):
                residue = sum(3**i * pow(2, -h, q) for i, h in enumerate((*cuts, d)))
                words[t, d, residue % q] += 1
    return words


def transport() -> dict[tuple[int, int, int], Fraction]:
    """Compute the discounted mass using only forward odd returns."""
    mass = defaultdict(Fraction)
    for x in range(1, 1 << DURATION, 2):
        y, d = x, 0
        value = Fraction(1, x)
        mass[0, 0, y] = value
        for t in range(1, DEPTH + 1):
            value *= Fraction(3 * y, 3 * y + 1)
            y, gap = syr_step(y)
            d += gap
            if d > DURATION:
                break
            mass[t, d, y] += value
    return mass


def check_durations(checker: Checker) -> None:
    """Compare counts and forward masses, including cells with no new lists."""
    words, mass = counts(), transport()
    negative = False
    tested = 0
    one_depth = {}
    # At depth five, 1/8 < b(5) < 1/3. Thus 5 < U_5 < 7.
    require(2 * (5 * 32) ** 3 < 243**3 and 243**8 < 2 * (7 * 32) ** 8, 'height cut')
    require(1 << (DURATION + 1) > 8 * 243, 'duration coverage at height eight')
    for t in range(1, DEPTH + 1):
        q = 3 ** (t - 1)
        retained = Counter()
        for y in range(1, q + 1, 2):
            for d in range(DURATION + 1):
                w = Fraction(y << d, 3 * q)
                previous = sum(words[t - 1, j, y % q] for j in range(d))
                current = words[t, d, y]
                cell = (current - Fraction(previous, 3)) / w
                shifted = sum(mass[t - 1, j, y] / (1 << (d - j)) for j in range(d))
                require(current / w == mass[t, d, y], 'forward row')
                require(cell == mass[t, d, y] - shifted, 'free gap subtraction')
                if cell and t == 5 and y < 7 and d >= 6 and 1 <= w <= 8:
                    one_depth[y, d] = cell
                if cell:
                    if y > 1:
                        require(w >= 1, 'ratio lower bound')
                        negative |= cell < 0 and not current
                    for bound in (1, 2, 4, 8, 16):
                        retained[bound] += w <= bound
                tested += 1
        for bound, number in retained.items():
            require(number <= 4 * bound, 'count by possible starts')
    checker.check(f'{tested} duration cells at five depths', tested == 819)
    checker.check('a negative cell without a current list above one', negative)
    checker.check(
        'signed sum at depth five and ratio bound eight',
        set(one_depth) == {(1, 9), (1, 10), (5, 8)}
        and sum(one_depth.values()) == Fraction(-729, 5120),
    )


def main() -> int:
    """Run the same checks in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_pairing(checker)
    check_durations(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
