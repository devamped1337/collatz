"""Check the moving shifts, walk kernels and projected labels exactly.

From the repository root run uv run --no-sync python and this file.
Both modes take a few seconds or less. The full limits on word length,
walk length and label length are 10, 16 and 8. Quick mode uses 6, 8 and 4.
These are finite integer and rational checks, with no test of a limit.
"""

from fractions import Fraction
from functools import cache
from math import comb

from tools import Checker, evidence_parser


def paths(x, n):
    yield 0, x
    count = 0
    for _ in range(n):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
        yield count, x


@cache
def count(x, n):
    return list(paths(x, n))[-1][0]


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def shifted(n, i, a):
    """Compare the full harmonic expansion in the basis of K values and ln 3."""
    k = n // 2
    m = n - i
    size = 1 << n
    observed = [int(count(x + (a << m), n) == k) for x in range(size)] + [0]
    predicted = [0] * (size + 1)
    predicted[-1] = m * comb(n, k)
    for y in range(1 << i):
        for ell in range(i + 1):
            if count(y + a * 3 ** (k - ell), i) == ell:
                predicted[y << m] += choose(m, k - ell)

    for j in range(m):
        t = m - 1 - j
        period = 1 << (i + j)
        inverse = pow(3, -1, 2 * period)
        for r in range(period):
            y = r - period
            u, z = list(paths(y, j))[-1]
            direct = sum(
                choose(t, k - 1 - u - ell)
                for ell in range(i + 1)
                if count(z + a * 3 ** (k - ell), i) == ell
            )
            joint = sum(
                choose(t, k - 1 - d)
                for d in range(k)
                if count(r + (a << j) * 3 ** (k - d), i + j) == d
            )
            if direct != joint:
                return False
            odd = (2 * r - 1) * inverse % (2 * period)
            predicted[odd << t] += joint
            predicted[(2 * r) << t] -= joint
            predicted[-1] -= 2 * joint
    return predicted == observed


@cache
def occupation(n, v):
    distance = sum(comb(n, ell) * abs(2 * ell - n - v) for ell in range(n + 1))
    return Fraction(distance, 1 << n) - abs(v)


def walk(n, i):
    k = n // 2
    m = n - i
    for r in range(-k, k + 1):
        for s in (1, 2):
            for ell in range(i + 1):
                total = sum(
                    (1 << j) * choose(m - 1 - j, k - 1 - ell - (j + r + s - 1) // 2)
                    for j in range(m)
                    if (j - r) % 2 == s - 1
                )
                if Fraction(total, 1 << (m - 1)) != occupation(m, i - 2 * ell - r - s):
                    return False

    # Average the kernel deficit over the actual translated terminal sites.
    for low, stride in ((0, 1), (1, 2)) if i else ((0, 1),):
        numerators = range(low, 1 << i, stride)
        total = sum(
            occupation(n, 0) - occupation(m, i - 2 * ell)
            for a in numerators
            for s in (1, 2)
            for ell in range(i + 1)
            if count(s + a * 3 ** (k - ell), i) == ell
        )
        if total != 2 * len(numerators) * occupation(i, 0):
            return False
    return True


def labels(i, y):
    size = 1 << i
    for word in range(size):
        weight = word.bit_count()
        full = 3**weight * y + sum(
            (1 << h) * 3 ** (word >> (h + 1)).bit_count()
            for h in range(i)
            if word >> h & 1
        )
        label = y
        for b in range(i):
            if word >> b & 1:
                label = 3 * label + (1 << b)
            suffix = (word >> (b + 1)).bit_count()
            if (full - label * 3**suffix) % (1 << (b + 1)):
                return False
        x = (y - pow(3, -weight, size) * full) % size
        observed = sum((z % 2) << h for h, (_, z) in enumerate(paths(x, i - 1)))
        if observed != word:
            return False
    return True


def first_visit(y):
    orbit = list(paths(y, 128))
    hit = next((j for j, (_, z) in enumerate(orbit) if z == 1), None)
    if hit is None:
        return False
    label = 2 * orbit[hit][0] - hit
    for j, (u, z) in enumerate(orbit):
        if j <= hit and (z << j) * 3**u > y * 10**u:
            return False
        if z in (1, 2):
            if z != 1 + (j - label) % 2 or 2 * u - j != label + z - 1:
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    end, length = (6, 4) if args.quick else (10, 8)
    for n in range(2, end + 1, 2):
        for i in range(n // 2):
            check.check(
                f'length {n} depth {i} all translated expansions',
                all(shifted(n, i, a) for a in range(1 << i)),
            )
    for k in range(1, length + 1):
        check.check(f'length {2 * k} walks', all(walk(2 * k, i) for i in range(k)))
        check.check(
            f'length {k} projected labels',
            all(labels(k, y) for y in (-17, -1, 0, 1, 2, 29)),
        )
    check.check(
        'drift and labels through date 128',
        all(first_visit(y) for y in range(1, 65)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
