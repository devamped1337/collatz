"""Check the finite exclusions, positive examples and suffix construction.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/main.py

The program uses repository tools and exact integers and fractions. Allow
about fifteen seconds. The quick option omits intermediate pair ranges,
padded examples and the triple graph exclusions. The transfer to arbitrary depths requires the proof.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import floor

from tools import Checker, evidence_parser
from util.triple_examples import check_examples
from util.triple_graph import check_exclusions

# First depth of a range, excess, smaller source, terminal and least slope.
PAIRS = [
    (22, 12, 93334428667, 170486354603, Fraction(30, 19)),
    (24, 13, 549553339387, 1129302071903, Fraction(11, 7)),
    (25, 13, 37034065915, 114154471577, Fraction(25, 16)),
    (26, 14, 4791210541051, 11076385226843, Fraction(39, 25)),
    (27, 14, 7265111703547, 25193375010875, Fraction(14, 9)),
    (29, 15, 89060784144379, 347442620764097, Fraction(31, 20)),
    (31, 16, 82453163458555, 361873201681847, Fraction(17, 11)),
    (32, 16, 497835527110651, 3277375819492589, Fraction(37, 24)),
    (33, 17, 93971162333179, 463976752946663, Fraction(20, 13)),
    (35, 18, 2687982964310011, 14930716763419337, Fraction(23, 15)),
    (38, 19, 764905376216776699, 7169776864710951671, Fraction(49, 32)),
    (39, 20, 1854881546775822331, 13039933318252247675, Fraction(55, 36)),
    (41, 21, 19496783601334222843, 154196559526495535903, Fraction(29, 19)),
    (44, 22, 162140878269714530299, 2163953952205516075229, Fraction(32, 21)),
    (47, 24, 6784834476034165309435, 76402670141730653845049, Fraction(35, 23)),
    (49, 23, 9398773235949993197563, 476269713312633205745777, Fraction(38, 25)),
    (50, 25, 220627294659159244406779, 4192492562792905790773919, Fraction(41, 27)),
]

# The last coordinate selects units only or all odd starts.
TRIPLES = [
    (65, 37, 1602058511774096398131405775003, 3254620628537281638783509886317, True),
    (67, 38, 24936727723879069800135145888923, 56992011430680722653953187772555, False),
]


def parameters(n, slope, unlimited):
    """The critical cap uses integer bit lengths. Other slope bounds are strict."""

    def cap(i):
        if not i:
            return 0
        if slope is None:
            return (3**i).bit_length() - 1 - i
        return ((slope.numerator - slope.denominator) * i - 1) // slope.denominator

    c = [cap(i) for i in range(n + 1)]
    b = [Fraction(0)] * (n + 1)
    w = [Fraction(1)] * (n + 1)
    if unlimited:
        a, period = slope.numerator, slope.denominator
        block = sum(
            3 ** (period - j - 1) * 2 ** (j + cap(n + j)) for j in range(period)
        )
        if 3**period <= 2**a:
            raise ArithmeticError('tail does not converge')
        b[n] = Fraction(block, 3**period - 2**a)
    else:
        w[n] = Fraction(0)
    for i in reversed(range(n)):
        b[i] = (2 * b[i + 1] + 2 ** c[i]) / 3
        w[i] = (2 * w[i + 1] + 1) / 3
    return c, b, w


def exclude(n, slope, units, count=2, minimum=4, unlimited=False):
    """Lift every initial tuple. Test all earlier contacts before extinction."""
    c, b, w = parameters(n, slope, unlimited)

    @lru_cache(maxsize=32768)
    def safe(i, e, z, k):
        # Keep a trit for the unit test even at the final reverse site.
        if e > c[i]:
            return False
        if not k or not z % 3 or e <= c[i - k]:
            return True
        for g in range(3 - z % 3, e - c[i - k] + 1, 2):
            parent = ((z << g) - 1) // 3
            if (not units or parent % 3) and not safe(
                i - 1, e + 1 - g, parent % 3**k, k - 1
            ):
                return False
        return True

    width = floor(b[0] - w[0])
    offsets = [
        (0,) + a
        for a in combinations(range(4, width + 1, 4), count - 1)
        if a[-1] >= minimum
    ]
    rows = [
        tuple(z + x for x in off)
        for z in (3, 7, 11)
        for off in offsets
        if not units or all((z + x) % 3 for x in off)
    ]
    peak = len(rows)
    for i in range(1, n + 1):
        # At zero we know both low bits, since the first gap must be one.
        previous = 1 if i == 1 else c[i - 1]
        step = (3 ** (i + 1)) << previous
        choices = 1 << (1 + c[i] - previous)
        limit = [floor(b[i] - w[i] * 2**e) for e in range(c[i] + 1)]
        k = min(i, 4)
        radix = 3 ** (k + 1)
        children = []
        for row in rows:
            # A pair inside a triple can merge first. Keep the other site.
            image = sorted({(3 * z + (z & -z)) // 2 for z in row})
            for shift in range(0, step * choices, step):
                for old in image:
                    z = old + shift
                    e = (z & -z).bit_length() - 1
                    if (
                        e > c[i]
                        or old - image[0] > limit[e]
                        or not safe(i, e, (z >> e) % radix, k)
                    ):
                        break
                else:
                    if len(image) > 1:
                        children.append(tuple(j + shift for j in image))
                    elif safe(i, e, z >> e, i):
                        raise ArithmeticError(('unresolved meeting', i, e, z >> e))
        peak = max(peak, len(children))
        rows = children
        if not rows:
            return i, peak
    raise ArithmeticError(('unresolved prefix', len(rows), n, slope, units))


def path(z, n):
    elapsed = 0
    for _ in range(n):
        num = 3 * z + 1
        g = (num & -num).bit_length() - 1
        z = num >> g
        elapsed += g
    return z, elapsed


def certificate(n, e, y, rho, units):
    """Test the last possible cap violation, then all shortest sources."""
    caps = [min(i + e, int(i * rho)) for i in range(n + 1)]
    d = n + e
    if caps[-1] < d:
        return None
    carry = 0
    high = y << d
    full = []
    attained = n * rho == d

    def matching(i, label, correction):
        length = n - i
        power = 3**length
        step = power << label
        low = max(1, (high - correction + step - 1) // step)
        for v in range(low | 1, high // step + 1, 2):
            if units and v % 3 == 0:
                continue
            if path(v, length) == (y, d - label):
                yield v

    for i in reversed(range(n)):
        length = n - i
        power = 3**length
        term = (power // 3) << caps[i]
        carry += term

        if (
            caps[i + 1] == caps[i] + 2
            and next(matching(i, caps[i] + 1, carry + term), None) is not None
        ):
            return None
        if i == 0:
            full = list(matching(i, 0, carry))
        elif i * rho == caps[i] and next(matching(i, caps[i], carry), None) is not None:
            attained = True
    return full if full and attained else None


def witness(n, e, x, y, rho, units, offsets, t):
    """Lift a base example so that the terminal can take t gaps one."""
    a = -((y + 1) // 2) * pow(3, -n - 1, 2**t) % 2**t
    lifted = y + 2 * 3 ** (n + 1) * a
    target = 3**t * ((lifted + 1) >> t) - 1
    shift = 3 * a << (n + e + 1)
    expect = [x + shift + offset for offset in offsets]
    return (
        y % 6 in (1, 5)
        and 2**rho.numerator < 3**rho.denominator
        and e <= n * (rho - 1)
        and (lifted + 1) % (2 << t) == 0
        and all(path(v, n) == (lifted, n + e) for v in expect)
        and certificate(n + t, e, target, rho, units) == expect
    )


def finite(check, quick):
    for units, name in ((True, 'units'), (False, 'odds')):
        # Equality only at the last index is enough, provided the list is nonempty.
        check.check(
            f'{name} endpoint slope at depth two',
            certificate(2, 1, 13, Fraction(3, 2), units) == [11],
        )
        x = 5422678524189691
        check.check(
            f'{name} tied endpoint slope',
            certificate(31, 18, 5949808221203539, Fraction(49, 31), units)
            == [x, x + 4],
        )
        check.check(
            f'{name} no source at the proposed duration',
            certificate(2, 0, 11 if units else 5, Fraction(1), units) is None,
        )
        through = PAIRS[0][0] - 1
        check.check(
            f'{name} below critical slope through {through}',
            exclude(through, None, units)[0] <= through,
        )
        for row, next_row in zip(PAIRS, PAIRS[1:] + [(51,)], strict=True):
            n, e, x, y, rho = row
            if quick and n not in (22, 31, 50):
                continue
            last = next_row[0] - 1
            check.check(
                f'{name} exclusion through {last} below {rho}',
                exclude(last, rho, units)[0] <= last,
            )
            for t in (0,) if quick else (0, 3 * e):
                check.check(
                    f'{name} pair at {n} plus {t}',
                    witness(n, e, x, y, rho, units, (0, 4), t),
                )
        for rho, n, count, width in (
            (Fraction(31, 20), 33, 2, 8),
            (Fraction(39, 25), 59, 2, 12),
            (Fraction(25, 16), 31, 3, 4),
        ):
            row, peak = exclude(n, rho, units, count, width, unlimited=True)
            check.check(f'{name} all depths below {rho}', row <= n)
            print(name, rho, 'empty at', row, 'peak', peak)
    for n, e, x, y, units in TRIPLES:
        row, peak = exclude(n - 1, None, units, count=3)
        check.check(f'triple exclusion before {n}', row < n)
        print('before', n, 'empty at', row, 'peak', peak)
        for t in (0,) if quick else (0, 3 * e):
            check.check(
                f'triple at {n} plus {t}',
                witness(n, e, x, y, Fraction(84, 53), units, (0, 4, 12), t),
            )
        check.check(
            f'lower slope rejected at {n}',
            certificate(n, e, y, Fraction(19, 12), units) is None,
        )
    check.check('repeated-gap bound', 9**3 > 2 * 7**3)


def closing_inputs():
    for previous, ceiling in ((0, 154), (1, 271)):
        for r in range((3**6 + 9) // 10, ceiling * 3**6 // 100 + 1):
            yield r, previous


def find_words():
    """Generate a candidate closing word for each required state.

    Keep a least-cost suffix per state and first bit, searching backwards.
    Only the separate forward checks are used for correctness.
    """
    powers = [3**i for i in range(8)]
    needed = set(closing_inputs())
    words = {}
    best = {(0, 0, 1): (1, 1, '')}
    frontier = best.copy()
    for _ in range(24):
        changes = set()
        for (p, r, first), (num, den, suffix) in frontier.items():
            for j in (1, 0):
                if not j and (not first or num >= 3 * den):
                    continue
                a, b = 2 * num + den * j, den * powers[j]
                for e in (0, 1):
                    old = p + j - e
                    if not 0 <= old <= 7:
                        continue
                    d, rem = divmod(2 * r - 1 + e + (1 - j) * powers[p], powers[e])
                    if rem or d < 1 - (1 << old) or d > 3 * powers[old]:
                        continue
                    key = old, d, j
                    if key in best and a * best[key][1] >= b * best[key][0]:
                        continue
                    best[key] = a, b, str(j) + suffix
                    changes.add(key)
        for key in sorted(changes):
            k, d, j = key
            a, b, word = best[key]
            if k == 6 and 20 * powers[6] * a <= 23 * (powers[6] + d) * b:
                for previous in (0, 1):
                    state = d, previous
                    if (previous or j) and state in needed:
                        words[state] = word
                        needed.remove(state)
        if not needed:
            break
        frontier = {k: best[k] for k in sorted(changes)}
    return words


def decode(word):
    """Recover a positive start, including the terminal odd bit."""
    offset = 0
    for t, bit in enumerate(map(int, word)):
        offset = 3**bit * offset + (bit << t)
    half = 1 << len(word)
    return (half - offset) * pow(3, -word.count('1'), 2 * half) % (2 * half)


def trace(start, steps):
    bits = []
    for _ in range(steps):
        e = start % 2
        bits.append(str(e))
        start = (3**e * start + e) // 2
    return start, ''.join(bits)


def costs(word):
    values = [Fraction(1)]
    for j in map(int, reversed(word)):
        values.append((2 * values[-1] + j) / 3**j)
    return list(reversed(values))


def close_ok(r, previous, word):
    """Test actual forward orbits independently of the reverse search."""
    if not word or len(word) > 24 or '00' in str(previous) + word:
        return False
    c = costs(word)
    if 20 * 3**6 * c[0] > 23 * (3**6 + r) or any(
        c[i + 1] >= 3 for i, b in enumerate(word) if b == '0'
    ):
        return False
    b = decode(word)
    y, reference = trace(b, len(word))
    z, other = trace(3**6 * (b + 1) + r - 1, len(word))
    if not (b > 0 and y == z and y % 2 and reference == word):
        return False
    gap = 6
    for e, j in zip(other, reference, strict=True):
        gap += int(e) - int(j)
        if gap < 0:
            return False
    return gap == 0


def advance(p, r, j):
    e = (r + j) % 2
    p += e - j
    if p < 0:
        raise ArithmeticError('negative count gap')
    value, rem = divmod(3**e * r + 1 - e - (1 - j) * 3**p, 2)
    if rem:
        raise ArithmeticError('invalid paired parity')
    return p, value


def block(p, r, previous):
    q = 3**p
    if not q <= 10 * r or 100 * r > (271 if previous else 154) * q:
        raise ArithmeticError('outside control interval')
    if 5 * r > 9 * q:
        return '10' if r % 2 else '0'
    if r % 2 or not previous or 5 * r < 6 * q:
        return '1'
    if p % 2:
        return '1' if r % 8 == 2 else '0'
    return '1' if (r & -r) == ((q - 1) & (1 - q)) else '0'


def example(K, extra, words):
    """Check all construction hypotheses on an actual pair, with optional padding."""
    prefix = '10' + '110' * 8
    word = prefix
    p, r = K, 4 * 3**K
    for j in map(int, prefix):
        p, r = advance(p, r, j)
    while p > 6:
        part = block(p, r, int(word[-1]))
        word += part
        for j in map(int, part):
            p, r = advance(p, r, j)
        if len(word) > 100 * K:
            raise ArithmeticError('sample did not close')
    if p != 6:
        return False
    word += words[r, int(word[-1])] + '1' * extra
    c = costs(word)
    length = len(word)
    if not (
        5 < c[0] < Fraction(51, 10) and c[26] < Fraction(3, 2) and '00' not in word
    ):
        return False
    if any(c[i + 1] >= 3 for i in range(25, length) if word[i] == '0'):
        return False
    b = decode(word)
    y, reference = trace(b, length)
    if reference != word or not y % 2:
        return False
    U = word.count('1')
    possible = []
    for a in range(K + 1):
        z, other = trace(3**a * (b + 5) - 1, length)
        if z == y and a + other.count('1') == U:
            possible.append(a)
    if K not in possible or min(possible) < 1:
        return False
    k = min(possible)
    modulus = 2 << (length)
    u = (b + 5) * pow(3, -2 * k, modulus) % modulus
    u += modulus * ((-u * pow(modulus, -1, 3)) % 3)
    w = (u << (3 * k)) - 5
    D = 3 * k + length
    n = 2 * k + U
    y, lhs = trace(w, D)
    z, rhs = trace(w + 4, D)
    if w < 1 or w % 6 != 1 or y != z or y % 6 not in (1, 5) or rhs.count('1') != n:
        return False
    if lhs != '110' * k + word or rhs[: 3 * k] != '1' * (3 * k):
        return False
    site = w
    maximum = Fraction(0)
    t = 0
    for i in range(1, n + 1):
        site, g = path(site, 1)
        t += g
        maximum = max(maximum, Fraction(t, i))
    print('sample', K, 'least', k, 'depth', n, 'duration', D, 'slope', maximum)
    return (site, t, maximum) == (y, D, Fraction(3 * k + 2, 2 * k + 1))


def construction(check, quick):
    words = find_words()
    check.check(
        'required closing inputs',
        len(words) == 2953 and set(words) == set(closing_inputs()),
    )
    for prior, count in ((0, 1050), (1, 1903)):
        cases = [(r, words[r, bit]) for r, bit in closing_inputs() if bit == prior]
        check.check(
            f'actual forward meetings after bit {prior}',
            len(cases) == count and all(close_ok(r, prior, w) for r, w in cases),
        )
        print(
            'closing cases after',
            prior,
            len(cases),
            'longest',
            max(len(w) for r, w in cases),
        )
    check.check('bad closing word rejected', not close_ok(300, 1, '11'))
    for k, t in [(33, 0)] if quick else [(33, 0), (80, 0), (123, 77)]:
        check.check(f'constructed pair {k} with {t} extra bits', example(k, t, words))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    if args.quick:
        print(
            'Quick run uses three of seventeen finite pair ranges, no padding, one construction sample and no triple graph exclusions.'
        )
    finite(check, args.quick)
    construction(check, args.quick)
    check_examples(check, args.quick, witness)
    if not args.quick:
        check_exclusions(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
