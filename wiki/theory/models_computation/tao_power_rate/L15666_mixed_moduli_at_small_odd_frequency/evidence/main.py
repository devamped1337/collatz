"""Test the finite inverse, crossing and period identities in L15666.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15666_mixed_moduli_at_small_odd_frequency/evidence/main.py
Use --quick for smaller domains. Both modes use tools and integer arithmetic
and take a few seconds or less. No asymptotic conclusion is tested.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, lcm

from tools import Checker, evidence_parser


@cache
def row(y, n):
    """Compute (start, odd count) by reversing n shortcut branches."""
    if n == 0:
        return ((y, 0),)
    result = row(2 * y, n - 1)
    if y % 3 == 2:
        result += tuple((x, j + 1) for x, j in row((2 * y - 1) // 3, n - 1))
    return result


def height(x, m):
    for _ in range(m):
        x = (3 * x + (x & -x)) // 2
    return x


def crossings(check, quick):
    """Use Y=h/3. Compare (6) with iterating U and the sign with (5)."""
    max_m, max_b = (3, 4) if quick else (5, 7)
    moduli = (1, 5, 15) if quick else (1, 3, 5, 15, 35, 45)
    cutoffs = classes = ties = exact = multiples = 0
    for m in range(1, max_m + 1):
        for b in range(1, max_b + 1):
            for y in range(2**b, 2 ** (b + 1)):
                for h in (3 * y, 3 * y + 1):
                    tag = f'm={m}, b={b}, 3Y={h}'
                    size = (h << m) // 3 ** (m + 1)
                    starts = range(1, size + 1)
                    direct = [x for x in starts if 3 * height(x, m) > h]
                    kept = [x for x in starts if 3 * height(x, m) <= h]
                    earlier = [
                        x for x in range(1, size // 2 + 1) if 6 * height(x, m) > h
                    ]
                    removed = []
                    for d in range(1, m + 1):
                        den = 3 ** (d + 1) << b
                        for r in range(d, b + d + 1):
                            u, rem = divmod(h << r, den)
                            if u % 2 == 0:
                                continue
                            ties += 3 * rem == den
                            if 3 * rem >= den:
                                continue
                            exact += rem == 0
                            n = m + b - r
                            for x, j in row(u, n):
                                if j == m - d:
                                    removed.append(x)
                                    multiples += u % 3 == 0
                    check.check(f'crossing multiset {tag}', sorted(removed) == direct)
                    cutoffs += 1
                    for q in moduli:
                        losses = Counter(x % q for x in removed)
                        old = Counter(x % q for x in earlier)
                        signed = Counter()
                        for x in kept:
                            signed[x % q] += 1 if x % 2 else -1
                        for a in range(q):
                            first = a or q
                            count = (size - first) // q + 1
                            initial = (count % 2) * (1 if first % 2 else -1)
                            even = old[a * pow(2, -1, q) % q]
                            check.check(
                                f'rotated sign {tag}, q={q}, a={a}',
                                signed[a] == initial + 2 * even - losses[a],
                            )
                            classes += 1
    actual = cutoffs, classes, ties, exact, multiples
    print('Cutoffs, class signs, upper ties, lower ties, nonunit losses', actual)
    expected = (
        (180, 3780, 77, 37, 28)
        if quick
        else (2540, 264160, 1307, 571, 726)
    )
    check.check('all cutoffs, classes, endpoints and nonunit losses', actual == expected)


def pivots(check, quick):
    """Check all switch points and both ends of the crossing test."""
    denominator = 2 ** (6 if quick else 10)
    for h in range(denominator, 2 * denominator):
        if 2 * h >= 3 * denominator:
            d, r = 1, 1
        elif 8 * h >= 9 * denominator:
            d, r = 2, 3
        else:
            d, r = 3, 5
        lower = denominator * 3**d
        check.check(
            f'pivot at {h}/{denominator}',
            lower <= h << r and 3 * (h << r) < 4 * lower,
        )
    for r in range(1, 37):
        for d in (1, 2):
            u, rem = divmod(2**r, 3**d)
            allowed = u % 6 in (1, 5) and 3 * rem < 3**d
            expected = d == 2 and r % 18 in (6, 12)
            check.check(f'dyadic rule d={d}, r={r}', allowed == expected)


def prefix(x, length):
    word = []
    for _ in range(length):
        word.append(x % 2)
        x = (3 * x + 1 if x % 2 else x) // 2
    return tuple(word)


@cache
def offsets(length):
    result = []
    for w in product((0, 1), repeat=length):
        ones = [i for i, bit in enumerate(w) if bit]
        k = len(ones)
        offset = sum(3 ** (k - i - 1) << s for i, s in enumerate(ones))
        result.append((w, k, offset))
    return result


def words(check, quick):
    """Compare actual words with the class at the end of the word in (15)."""
    roots = (1, 5) if quick else (1, 5, 7, 11, 13)
    moduli = (1, 5, 15) if quick else (1, 5, 9, 15, 25, 35, 63)
    depth = 6 if quick else 11
    tests = cells = 0
    for u in roots:
        for n in range(1, depth + 1):
            for length in sorted({0, 1, min(n, 2), min(n, 3), n}):
                for q in moduli:
                    actual = Counter((prefix(x, length), j, x % q) for x, j in row(u, n))
                    rebuilt = Counter()
                    for w, k, carry in offsets(length):
                        divisor = 3**k
                        for y, j in row(u, n - length):
                            residue = ((y << length) - carry) % (divisor * q)
                            a, rem = divmod(residue, divisor)
                            if rem == 0:
                                rebuilt[w, j + k, a] += 1
                    check.check(
                        f'prefix and lift u={u}, n={n}, length={length}, q={q}',
                        rebuilt == actual,
                    )
                    tests += 1
                    cells += len(actual)
    print('Prefix distributions and nonempty cells', tests, cells)
    check.check(
        'complete prefix grid and nonempty cells',
        (tests, cells) == ((144, 565) if quick else (1715, 19586)),
    )


def order(modulus):
    value = 2
    for k in range(1, modulus + 1):
        if value == 1:
            return k
        value = 2 * value % modulus
    raise ValueError(f'no period modulo {modulus}')


def periods(check, quick):
    """Check the unit cylinders of (11) and the count bounds before (16)."""
    trits = 3 if quick else 4
    periods_checked = 0
    for a in range(1, trits + 1):
        m = 3**a
        expected = [i for i in range(m) if i % 3]
        columns = [[] for _ in range(2 * m)]
        for y in range(3 * m):
            if not y % 3:
                continue
            outputs = []
            for g in range(1, 2 * m + 1):
                z, rem = divmod((y << g) - 1, 3)
                if not rem and z % 3:
                    outputs.append(z % m)
                    columns[g - 1].append(z % m)
            check.check(f'one unit period a={a}, y={y}', sorted(outputs) == expected)
            periods_checked += 1
        for g, column in enumerate(columns, 1):
            check.check(f'unit mean a={a}, g={g}', sorted(column) == expected)
    check.check('all unit periods', periods_checked == 3 ** (trits + 1) - 3)
    cases = vectors = 0
    for length in range(1, 3 if quick else 4):
        moduli = (1, 7) if quick or length == 3 else (1, 5, 7, 15, 35)
        for q in moduli:
            period = order(q * 3**length)
            for duration in range(length * period - 1, length * period + 2):
                counts = Counter(
                    tuple(s % period for s in dates)
                    for dates in combinations(range(duration), length)
                )
                lower = comb(duration // period, length)
                upper = comb((duration + period - 1) // period + length - 1, length)
                label = f'period lists L={length}, q={q}, D={duration}'
                check.check(
                    label,
                    all(
                        lower <= counts[residues] <= upper
                        for residues in product(range(period), repeat=length)
                    ),
                )
                cases += 1
                vectors += period**length
    print('Unit periods, grids and vectors', periods_checked, cases, vectors)
    check.check(
        'all exponent grids and residue vectors',
        (cases, vectors) == ((12, 240) if quick else (36, 40068)),
    )


def cancellations(check, quick):
    """Test three distinct lifts in character inversion and the preceding depth."""
    factors = (5, 7, 19) if quick else (5, 7, 13, 19, 25, 35, 91)
    triples = 0
    for d in factors:
        period = order(d)
        b0 = 2
        while period % 3 ** (b0 - 1) == 0:
            b0 += 1
        h = lcm(2 * 3 ** (b0 - 2), period)
        check.check(f'no lift one depth earlier d={d}', pow(2, h, d * 3 ** (b0 - 1)) == 1)
        for b in range(b0, 5 if quick else 6):
            modulus = 3**b * d
            shift = lcm(2 * 3 ** (b - 2), period)
            check.check(f'full mixed period d={d}, b={b}', order(modulus) == 3 * shift)
            for s in range(shift):
                lifts = {pow(2, s + i * shift, modulus) for i in range(3)}
                check.check(
                    f'character triple d={d}, b={b}, s={s}',
                    len(lifts) == 3 and len({y % (modulus // 3) for y in lifts}) == 1,
                )
                triples += 1
    print('Mixed character triples', triples)
    check.check('all mixed character triples', triples == (94 if quick else 1578))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    crossings(check, args.quick)
    pivots(check, args.quick)
    words(check, args.quick)
    periods(check, args.quick)
    cancellations(check, args.quick)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
