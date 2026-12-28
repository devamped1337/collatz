"""Check ternary tests on finite Collatz words.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/evidence/main.py
The full run checks blocks through length seven, quadratics on a
finite grid, and a two-group example. The quick run uses smaller
grids. Both runs use integers and fractions and should take a few
seconds at most. Neither proves the asymptotic assertions.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def branch(word):
    j = c = 0
    for i, e in enumerate(word):
        j += e
        c = 3**e * c + e * 2**i
    return j, c


def lift(word):
    j, c = branch(word)
    m = 2 ** len(word)
    return (-c * pow(3**j, -1, m)) % m


def replay(x, n):
    seq = [x]
    for _ in range(n):
        seq.append(step(seq[-1]))
    return seq


def weights(lim):
    tested = 0
    for length in range(1, lim + 1):
        w = 2**length
        m = 3**length
        inv = pow(w, -1, m)
        rows = []
        seen = set()
        for word in product((0, 1), repeat=length):
            j, c = branch(word)
            x = lift(word)
            seq = replay(x, length)
            if tuple(y % 2 for y in seq[:-1]) != word or not 0 <= c <= m - w:
                return False, tested
            seen.add(x)
            rows.append((3**j * inv % m, c * inv % m, j))
        if len(seen) != w:
            return False, tested
        for z in range(m):
            images = [((a * z + b) % m, j) for a, b, j in rows]
            if len(set(images)) != w:
                return False, tested
            for u, v in ((1, 1), (1, 2), (3, 2)):
                factors = [u**j * v ** (length - j) for j in range(length + 1)]
                masses = Counter()
                for y, j in images:
                    masses[y] += factors[j]
                if max(masses.values()) > sum(factors):
                    return False, tested
            tested += 1
    return True, tested


def interpolation(bound):
    tested = 0
    for a, b, c in product(range(-bound, bound + 1), repeat=3):
        if not (a or b or c):
            continue
        d = 2 if a else int(bool(b))
        for length in (1, 2, 3):
            r = 1 + d * (length - 1)
            if all(t % 3 == 0 for t in (a, b, c)):
                r += 1
            roots = {
                z % 3**length
                for z in range(3 ** max(length, r))
                if (a * z * z + b * z + c) % 3**r == 0
            }
            if len(roots) > d:
                return False, tested
            tested += 1
    return True, tested


def groups(length):
    # First two dates are neighbors. The third starts a fresh group.
    r = 2 * (length + 1) + 3
    m = 3**r
    prefix = (1,) * r
    n = r + 2 * length + 1
    dates = (r + length, r + length + 1, n)
    seen = Counter()
    errors = Counter()
    for suffix in product((0, 1), repeat=n - r):
        word = prefix + suffix
        x = lift(word)
        seq = replay(x, n)
        alt = replay(x + 2**n, n)
        if any((seq[i] - alt[i]) % m for i in dates):
            return False
        a, b, c = [seq[i] for i in dates]
        e = suffix[length]
        seen[e] += 1
        for label, value, identity in [
            ('odd', 2 * b - 3 * a - 1, e == 1),
            ('even', 2 * b - a, e == 0),
            ('quadratic', (2 * b - 3 * a - 1) * c, e == 1),
            ('product', a * c + 2 * b - 1, False),
            ('square', a * a - b * c, False),
            ('mixed', 2 * b - 3 * c - 1, False),
        ]:
            if identity and value:
                return False
            if value % m == 0 and not identity:
                errors[e, label] += 1
    return seen[0] == seen[1] == 2 ** (2 * length) and all(
        Q(count, seen[e]) <= Q(2 * (length + 1), 2**length)
        for (e, _), count in errors.items()
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    good, n = weights(5 if args.quick else 7)
    check.check(f'One word per count and weighted masses for {n} input residues', good)
    good, n = interpolation(1 if args.quick else 3)
    check.check(f'Interpolation on {n} polynomial and precision choices', good)
    check.check(
        'Independent group variables and two binary lifts',
        groups(4 if args.quick else 6),
    )
    # An all-even word may begin at a multiple of any 3^r.
    # This shows why the prefix or an input residue is needed.
    check.check(
        'Zero trits need not force an identity at a fixed start',
        replay(2**9 * 3**10, 9)[-1] == 3**10,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
