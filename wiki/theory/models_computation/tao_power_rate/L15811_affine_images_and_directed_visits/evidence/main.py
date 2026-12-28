"""Check affine prefix matches, cuts, input residues and letter weights.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15811_affine_images_and_directed_visits/evidence/main.py
Requires the shared tools and Python's standard library. No input files.
The prefix tests use lengths through six in full mode and four in
quick mode. Directed visits use durations through nine and seven.
The sharp visit estimate is tested at depths five and three on
finite laws. Finite overlaps may exceed the exact common masses.
Both use exact integers and fractions and take a few seconds or less.
The checks exercise the identities in the proof, not the asymptotic bounds.
"""

from fractions import Fraction as Fr
from itertools import product

from tools import Checker, evidence_parser


def words(n):
    return product((0, 1), repeat=n)


def data(u):
    j = c = 0
    for e in u:
        c = 2 * c + e * 3**j
        j += e
    return j, c


def word(x, n):
    out = []
    for _ in range(n):
        bit = x % 2
        out.append(bit)
        x = (3**bit * x + bit) // 2
    return tuple(reversed(out)), x


def code(u):
    j, c = data(u)
    return (-c * pow(3**j, -1, 2 ** len(u))) % 2 ** len(u)


def matches(limit):
    """Each affine identity has a shortest pair and a common suffix."""
    items = [(u, *data(u), code(u)) for n in range(limit + 1) for u in words(n)]
    table = set()
    for u, i, c, x in items:
        for v, j, e, y in items:
            nu, nv = len(u), len(v)
            d = j - i
            v2a = nu - nv
            b = (e - Fr(3) ** d * c) / 2**nv
            den = b.denominator
            t = max(-v2a, (den & -den).bit_length() - 1)
            h = t + v2a
            if not (0 <= h <= nu and 0 <= t <= nv and u[h:] == v[t:]):
                return False, set()
            iu, cu = data(u[:h])
            jv, cv = data(v[:t])
            if jv - iu != d or cv - Fr(3) ** d * cu != 2**t * b:
                return False, set()
            if t < nv:
                continue
            table.add((u, v))
            modulus = 2 ** min(h, t)
            if modulus > 1:
                delta = -(2**t * b) / 3**j
                shift = delta.numerator * pow(delta.denominator, -1, modulus)
                if not (shift % 2 and (y - x - shift) % modulus == 0):
                    return False, set()
    return True, table


def weights(n):
    """Use biases 4/5 and 9/10 and clear square roots of denominators."""
    size = 2**n
    parities = [word(x, n)[0] for x in range(size)]
    counts = [sum(u) for u in parities]
    for slope in range(1, size, 2):
        for shift in range(size):
            terms = [0] * (n + 1)
            cross = 0
            for x in range(size):
                y = (slope * x + shift) % size
                mis = sum(a ^ b for a, b in zip(parities[x], parities[y], strict=True))
                terms[mis] += 2 ** (counts[x] + counts[y])
                cross += 2 ** counts[x] * 3 ** counts[y]
            if cross > 7**n:
                return False
            if any(sum(terms[r:]) > 4**r * 5 ** (n - r) for r in range(n + 1)):
                return False
    return True


def count_path(u, v, d):
    """Recover the forward words and the exponent at every inverse cut."""
    n = len(u)
    i, c = data(u)
    j, e = data(v)
    x = code(u)
    y = Fr(3) ** (d + i - j) * x + (Fr(3) ** d * c - e) / 3**j
    y = (y.numerator * pow(y.denominator, -1, 2**n)) % 2**n
    if word(y, n)[0] != v:
        return False
    diff = d + i - j
    for r in reversed(range(1, n + 1)):
        if diff != d + sum(u[:r]) - sum(v[:r]):
            return False
        diff += v[r - 1] - u[r - 1]
    return diff == d


def visits(limit):
    """Compare the time and count condition with a complete numerator lookup."""
    for t in range(limit + 1):
        constants = {data(u) for u in words(t)}
        for y in range(-31, 32, 2):
            z = y
            duration = 0
            for k in range(t + 1):
                for x in range(-25, 26, 2):
                    candidate = (k, 2**t * x - 3**k * y) in constants
                    if candidate != (duration == t and z == x):
                        return False
                z = 3 * z + 1
                while z % 2 == 0:
                    duration += 1
                    z //= 2
    return True


def trits(n, top, bottom):
    """Unnormalized trit law for geometric gaps of bias top / bottom."""
    mass = [1]
    for k in range(1, n + 1):
        mod = 3**k
        order = 2 * 3 ** (k - 1)
        nxt = [0] * mod
        for g in range(1, order + 1):
            factor = top * (bottom - top) ** (g - 1) * bottom ** (order - g)
            mul = pow(2, -g, mod)
            for x, v in enumerate(mass):
                nxt[mul * (3 * x + 1) % mod] += v * factor
        if sum(nxt) != sum(mass) * (bottom**order - (bottom - top) ** order):
            raise ArithmeticError('geometric normalization')
        mass = nxt
    return mass


def common(left, right):
    return sum(min(a, b) for a, b in zip(left, right, strict=True))


def sharp(n, top, bottom):
    mass = trits(n, top, bottom)
    mod = len(mass)

    def affine(scale, offset):
        weights = [0] * mod
        for x, v in enumerate(mass):
            weights[(scale * x + offset) % mod] += v
        return weights

    half = pow(2, -1, mod)
    zero = affine(half, 0)
    one = affine(3 * half, half)
    if any(
        bottom * c != top * b + (bottom - top) * a
        for c, b, a in zip(mass, one, zero, strict=True)
    ):
        return False
    singleton = common(mass, one)
    if bottom * singleton != top * sum(mass) + (bottom - top) * common(zero, one):
        return False
    if singleton != common(mass, affine(3 * half, 5 - 9 * half)):
        return False
    for y in range(-31, 32, 2):
        t = 0
        x = y
        for k in range(1, n + 1):
            x = 3 * x + 1
            while x % 2 == 0:
                x //= 2
                t += 1
            m = 3**k * pow(2, -t, mod)
            observed = common(mass, affine(m, x - m * y))
            if (
                bottom ** (t - 1) * observed
                < top ** (k - 1) * (bottom - top) ** (t - k) * singleton
            ):
                return False
    return True


def unit_sets(n):
    mod = 3**n
    units = {x for x in range(mod) if x % 3}
    if {pow(2, k, mod) for k in range(len(units))} != units:
        return False
    for b in range(mod):
        shifted = {(x + b) % mod for x in units}
        if not units.intersection(shifted) or (units == shifted) != (b % 3 == 0):
            return False
        scaled = {(3 * x + b) % mod for x in units}
        if bool(units.intersection(scaled)) != (b % 3 != 0):
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 4 if args.quick else 6
    for n in range(limit + 1):
        size = 2**n
        residues = {code(u) for u in words(n)}
        checker.check(f'Binary bijection at length {n}', residues == set(range(size)))
        checker.check(
            f'Forward iterates and numerators at length {n}',
            all(
                word(code(u), n) == (u, (3 ** sum(u) * code(u) + data(u)[1]) // size)
                and 0 <= data(u)[1] <= 3**n - size
                for u in words(n)
            ),
        )
    ok, table = matches(limit)
    checker.check('Shortest cuts, equal suffixes and odd translations', ok)
    checker.check('Count of shortest pairs', len(table) == 2 * 4**limit - 1)
    checker.check(
        'Translation by 1/4 at length two',
        [
            (u, v)
            for u in words(2)
            for v in words(2)
            if sum(u) == sum(v) and data(v)[1] - data(u)[1] == 1
        ]
        == [((0, 1), (1, 0))],
    )
    checker.check(
        'Integer translation residues are distinct at the stated precision',
        all(
            len({pow(3, -j, 2 ** (3 + ell.bit_length())) for j in range(ell + 1)})
            == ell + 1
            for ell in range(1, 64 if args.quick else 512)
        ),
    )
    checker.check(
        'Equal and different biases over all affine permutations',
        all(weights(n) for n in range(1, limit + 1)),
    )
    checker.check(
        'Surrogate maps and reversed count differences',
        all(
            count_path(u, v, d)
            for u in words(limit)
            for v in words(limit)
            for d in (-3, 0, 2)
        ),
    )
    checker.check('Directed visits with either sign', visits(limit + 3))

    depth = 3 if args.quick else 5
    checker.check(
        'Sharp visit factor and visit from three to five',
        all(sharp(depth, a, b) for a, b in ((1, 3), (1, 2), (3, 4))),
    )
    checker.check('Unit supports and translated visits', unit_sets(depth))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
