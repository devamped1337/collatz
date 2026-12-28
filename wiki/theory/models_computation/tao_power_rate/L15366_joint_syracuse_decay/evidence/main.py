"""Check the digit norms, primitive peaks and finite identities of L15366.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/main.py
from the repository root with tools and Clang available. Allow one CPU minute
for all 16 levels, a few seconds for --quick through level 8. Python generates
intervals with integers and checks both recurrences from the integer C helper.
Exact folded probabilities through five and small word checks exercise the
identities, without testing the asymptotic conclusions.
"""

from __future__ import annotations

import subprocess
from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import comb, factorial, isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

# Floor of 10^10 D_k, maximizing representative and floor of 10^10 M_k.
ROWS = (
    (6666666666, 1, 5773502691),
    (4761904761, 4, 3779236318),
    (4057403783, 8, 2522368376),
    (3425128104, 16, 1769988763),
    (2972143455, 32, 1292735713),
    (2626778209, 64, 961063914),
    (2348518613, 256, 758700380),
    (2127335691, 512, 608907392),
    (1942495974, 1024, 480261536),
    (1782512565, 4096, 382783171),
    (1640464235, 8192, 319441890),
    (1513413788, 16384, 264581692),
    (1399073985, 65536, 220524263),
    (1295954066, 131072, 191279906),
    (1202493195, 262144, 162844842),
    (1117486636, 1048576, 144094931),
)

UNIT = 1 << 224
SCALE = 1 << 60
GRID = 10**10
Interval = tuple[int, int]
Rectangle = tuple[Interval, Interval]
ONE = ((UNIT, UNIT), (0, 0))


def require(ok: bool, message: str) -> None:
    """Reject a failed internal condition even in optimized Python."""
    if not ok:
        raise ValueError(message)


def multiply(x: Interval, y: Interval) -> Interval:
    """Enclose a product with both endpoints rounded outwards."""
    values = [a * b for a in x for b in y]
    return min(values) // UNIT, -(-max(values) // UNIT)


def times(z: Rectangle, w: Rectangle) -> Rectangle:
    """Compute a complex interval product."""
    x, y = z
    u, v = w
    a, b = multiply(x, u), multiply(y, v)
    c, d = multiply(x, v), multiply(y, u)
    return (a[0] - b[1], a[1] - b[0]), (c[0] + d[0], c[1] + d[1])


def trisect(t: int) -> int:
    """Floor the inverse of 4x^3 - 3x on [1/2, 1] at the working scale."""
    lo, hi = UNIT // 2, UNIT
    while hi - lo > 1:
        x = (lo + hi) // 2
        if 4 * x**3 <= (t + 3 * x) * UNIT**2:
            lo = x
        else:
            hi = x
    return lo


def phase_tables(last: int) -> Iterator[list[Rectangle]]:
    """Enclose the powers for three base-512 places at each level."""
    cosine = (-UNIT // 2, -UNIT // 2)
    for k in range(1, last + 1):
        if k > 1:
            cosine = trisect(cosine[0]), trisect(cosine[1]) + 1
        lo, hi = multiply(cosine, cosine)
        sine = isqrt(UNIT * (UNIT - hi)), isqrt(UNIT * (UNIT - lo)) + 1
        root = cosine, sine
        row = []
        for _ in range(3):
            powers = [ONE, root]
            for i in range(2, 512):
                powers.append(times(powers[i // 2], powers[(i + 1) // 2]))
            row.extend(powers)
            root = times(powers[256], powers[256])
        yield row


def coordinate(x: Interval) -> int:
    """Use the lower endpoint with at most two scaled units of error."""
    step = UNIT // SCALE
    require(0 <= x[1] - x[0] < step, 'phase interval too wide')
    return x[0] // step


def run_levels(last: int) -> list[str]:
    """Compile in a temporary directory and supply fresh phase tables."""
    source = Path(__file__).resolve().parent / 'util' / 'levels.c'
    data = [str(last)]
    for row in phase_tables(last):
        data.extend(f'{coordinate(x)} {coordinate(y)}' for x, y in row)
    with TemporaryDirectory() as tmp:
        program = Path(tmp) / 'levels'
        subprocess.run(  # noqa: S603
            [  # noqa: S607
                'clang',
                '-std=c11',
                '-O2',
                '-Wall',
                '-Wextra',
                '-Werror',
                '-ftrapv',
                '-fsanitize=undefined',
                '-fno-sanitize-recover=all',
                str(source),
                '-o',
                str(program),
            ],
            cwd=tmp,
            check=True,
        )
        result = subprocess.run(  # noqa: S603
            [str(program)],
            cwd=tmp,
            text=True,
            input='\n'.join(data) + '\n',
            stdout=subprocess.PIPE,
            check=True,
        )
    return result.stdout.splitlines()


def check_levels(checker: Checker, last: int) -> None:
    """Certify both floors and the strict gap to all other pairs."""
    # Each product uses a phase of error below 3 and rounds by less than 2.
    require(3**16 < 512**3 and SCALE > 3 * 16 * 20000, 'phase error budget')
    require(SCALE < 2**100 and 2 ** (64 + 15) < 4**100, 'initial errors')
    lines = run_levels(last)
    require(len(lines) == last, 'incomplete level output')
    error = 0
    for k, line in enumerate(lines, 1):
        q, total, winner, first, second = map(int, line.split())
        require(q == 3**k and first >= second >= 0, 'invalid level output')
        if k > 1:
            error = 2 * error + 4
        d_lo = (total - q * error) * GRID // (q << 64)
        d_hi = (total + q * error) * GRID // (q << 64)
        radius = 20000 * k
        m_lo = (isqrt(first) - radius) * GRID // SCALE
        m_hi = (isqrt(first) + 1 + radius) * GRID // SCALE
        gap = isqrt(first) - isqrt(second) - 1 - 2 * radius
        checker.check(
            f'k={k} D={d_lo} a={winner} M={m_lo} (floors at 10^10), unique pair',
            gap > 0
            and d_lo == d_hi
            and m_lo == m_hi
            and (d_lo, winner, m_lo) == ROWS[k - 1],
            f'upper floors {d_hi}, {m_hi}, scaled gap {gap}',
        )


def check_folded(checker: Checker) -> None:
    """Compute the law and the squared Fourier moduli without either recurrence."""
    counts, denominator = [1], 1
    for k, row in enumerate(phase_tables(5), 1):
        q, period = 3**k, 2 * 3 ** (k - 1)
        old, block = counts, 2**period - 1
        denominator *= block
        counts = [0] * q
        for g in range(1, period + 1):
            inverse = pow(2, -g, q)
            for x, mass in enumerate(old):
                counts[(1 + 3 * x) * inverse % q] += mass << (period - g)
        require(sum(counts) == denominator, 'folded mass')
        require(
            all(sum(counts[i :: len(old)]) == block * n for i, n in enumerate(old)),
            'parent projection',
        )
        shell = [3 * n - block * old[i % len(old)] for i, n in enumerate(counts)]
        norm = Fraction(sum(map(abs, shell)), 3 * denominator)
        energy = Fraction(q * sum(n * n for n in shell), (3 * denominator) ** 2)
        if k <= 3:
            require(
                norm == (Fraction(2, 3), Fraction(10, 21), Fraction(622, 1533))[k - 1],
                'initial norm',
            )
        # Autocorrelation gives positive weights on the cosines.
        weights = [
            sum(n * counts[(i + j) % q] for i, n in enumerate(counts)) for j in range(q)
        ]
        bounds = {}
        for a in range(1, q // 2 + 1):
            if a % 3:
                bounds[a] = tuple(
                    sum(w * row[a * j % q][0][side] for j, w in enumerate(weights))
                    for side in range(2)
                )
        d, winner, m = ROWS[k - 1]
        lower, upper = bounds[winner]
        divisor = UNIT * denominator**2
        checker.check(
            f'k={k} folded norm, primitive peak and Parseval',
            int(norm * GRID) == d
            and m**2 * divisor <= lower * GRID**2 <= upper * GRID**2
            and upper * GRID**2 < (m + 1) ** 2 * divisor
            and all(hi < lower for a, (_, hi) in bounds.items() if a != winner)
            and 2 * sum(lo for lo, _ in bounds.values())
            <= energy * divisor
            <= 2 * sum(hi for _, hi in bounds.values()),
        )


def numerators(length: int, total: int) -> list[int]:
    """List 2^total times the offset for all compositions with given total."""
    values = [
        3 ** (length - 1) + sum(3**i << (total - t) for i, t in enumerate(cuts))
        for cuts in combinations(range(1, total), length - 1)
    ]
    require(len(set(values)) == comb(total - 1, length - 1), 'word recovery')
    return values


def difference(counts: Counter[int], q: int) -> list[int]:
    """Subtract the average of the three lifts, clearing a factor of three."""
    parent: Counter[int] = Counter()
    for x, mass in counts.items():
        parent[x % (q // 3)] += mass
    return [3 * counts[x] - parent[x % (q // 3)] for x in range(q)]


def check_transfer(checker: Checker) -> None:
    """Retain both totals as we test the parent difference and prefix packing."""
    tested = collisions = 0
    for k, extra in product(range(2, 6), (0, 1)):
        q = 3 ** (k + extra)
        for r in range(1, k):
            t = k - r
            suffix = 3 ** (t + extra)
            for left in range(r, r + 7):
                words = numerators(r, left)
                prefix = Counter(x * pow(2, -left, q) % q for x in words)
                collisions += len(words) - len(prefix)
                require(
                    q * sum(n**2 for n in prefix.values())
                    <= q * len(words) + 2 * sum(words),
                    'prefix packing',
                )
                for right in range(t, t + 5):
                    tails = numerators(t, right)
                    whole = Counter(
                        ((x << right) + 3**r * y) * pow(2, -left - right, q) % q
                        for x in words
                        for y in tails
                    )
                    counts = Counter(y * pow(2, -right, suffix) % suffix for y in tails)
                    out = [0] * q
                    slope = 3**r * pow(2, -left, q)
                    for z, value in enumerate(difference(counts, suffix)):
                        for x, mass in prefix.items():
                            out[(x + slope * z) % q] += mass * value
                    require(out == difference(whole, q), 'two-total difference')
                    tested += 1
    checker.check(
        f'{tested} transfer cells, {collisions} prefix collisions',
        tested == 700 and collisions > 0,
    )


def check_crossings(checker: Checker) -> None:
    """Compare direct residues with the odd lift at and after a crossing."""
    checked = 0
    for n in (8, 11, 14):
        for a in (1, -1, 2**7, 2**12, 5 * 2**9):
            for increments in product(range(2, 7), repeat=3):
                heights = [sum(increments[:i]) for i in range(4)]
                sites = []
                for i, height in enumerate(heights):
                    q = 3 ** (n - 2 * i)
                    residue = a * pow(2, -height - 2, q) % q
                    if 2 * residue > q:
                        residue -= q
                    power = abs(residue) & -abs(residue)
                    sites.append(
                        (q, residue, height + power.bit_length() - 1, residue // power)
                    )
                for i, (q, _, top, odd) in enumerate(sites):
                    if heights[-1] <= top:
                        continue
                    lift = -odd * pow(q, -1, 1 << (heights[-1] - top))
                    require(lift % 2 == 1, 'odd lift')
                    for j in range(i + 1, 4):
                        if heights[j] <= top:
                            continue
                        mod, residue, later, y = sites[j]
                        # Multiply the phase congruence by the new modulus.
                        new, rem = divmod(odd + q * lift, 1 << (heights[j] - top))
                        require(
                            rem == 0 and (new - residue) % mod == 0, 'crossing identity'
                        )
                        link = odd - (y << (later - top))
                        require(
                            link % mod == 0 and link % 2 == 1,
                            'successive ternary difference and binary order',
                        )
                        checked += 1
    checker.check(f'{checked} crossings and later shifts', checked == 8546)
    checker.check(
        'order of nine through 64 bits',
        all(pow(9, 2 ** (d - 4), 2**d) == 1 + 2 ** (d - 1) for d in range(4, 65)),
    )
    slow, fast, sigma = Fraction(399, 100), Fraction(401, 100), Fraction(8, 5)
    eta = Fraction(1, 10**5)
    checker.check(
        'crossing, weight, packing and observation margins',
        3**5 < 2**8
        and 1 - 2 * sigma / slow > Fraction(1, 6)
        and 6 * (fast / 2 + sigma) < 30
        and (slow / 2 - sigma) * 99 / 100 - slow * 3 / 100 - 2 * slow * eta
        > Fraction(1, 8)
        and Fraction(9, 10) * Fraction(9, 5) > sigma
        and Fraction(7, 400) < Fraction(1, 10),
    )


def check_degrees(checker: Checker) -> None:
    """Test polynomial lifts, finite differences and the two resonances."""
    for m in range(1, 17):
        q = 3**m
        for h in range(1, min(m, 6) + 1):
            step = 2 * 3 ** (h - 1)
            degree = (m - 1) // h
            u, rem = divmod(2**step - 1, 3**h)
            require(rem == 0 and u % 3 != 0, 'order of two')
            values = [pow(2, step * y, q) for y in range(20)]
            lifted = [0] * len(values)
            for j in range(degree + 1):
                unit, v = factorial(j), 0
                while unit % 3 == 0:
                    unit //= 3
                    v += 1
                coeff = 3 ** (h * j - v) * pow(u, j, q) * pow(unit, -1, q)
                for y in range(len(values)):
                    lifted[y] += coeff * factorial(j) * comb(y, j)
            require([x % q for x in lifted] == values, 'polynomial lift')
            for _ in range(degree + 1):
                require(all(values), 'premature zero difference')
                values = [(y - x) % q for x, y in pairwise(values)]
            require(not any(values), 'next difference')
        if m >= 4:
            v = m // 4
            b = 2 ** (2 * m + v)
            for total in range(2 * m - v, 2 * m + v + 1):
                require(
                    b * pow(2, -total, q) % q == 2 ** (2 * m + v - total),
                    'central resonance',
                )
    count = 0
    for r in range(1, 6):
        for total in range(r, 3 * r + 1):
            for x in numerators(r, total):
                require(
                    2 * (x << (3 * r - total)) <= 2 ** (3 * r) * 3**r,
                    'prefix resonance',
                )
                count += 1
    checker.check(
        f'degree tests through 16, {count} prefix resonances',
        count == sum(comb(3 * r, r) for r in range(1, 6)),
    )


def main() -> int:
    """Run the full table unless quick mode limits it to the first eight rows."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_crossings(checker)
    check_transfer(checker)
    check_degrees(checker)
    check_folded(checker)
    check_levels(checker, 8 if args.quick else 16)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
