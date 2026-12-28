"""Check trit entropy increments, Latin squares and polynomial evaluations.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15814_entropy_of_random_polynomial_images/evidence/main.py
No input files. Uses the shared tools and Python's standard library.
All comparisons use integers. Both modes take a few seconds or less.
The full checks reach depth nine for gap words and digit eleven for
polynomials. Quick mode reduces the ranges. Finite checks test proof
identities without estimating an asymptotic rate.
"""

from collections import Counter
from itertools import permutations, product
from math import prod

from tools import Checker, evidence_parser


def order(x):
    if not x:
        raise ValueError('nonzero argument required')
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


def evaluate(coeffs, x):
    return sum(a * x**j for j, a in enumerate(coeffs))


def derivative(coeffs, x):
    return sum(i * a * x ** (i - 1) for i, a in enumerate(coeffs) if i)


def offset(gaps):
    mod = 3 ** len(gaps)
    value = 0
    for r in reversed(gaps):
        value = ((1 + 3 * value) * pow(2, -r, mod)) % mod
    return value


def increments(n, choices):
    """Compare entropies multiplied by the common sample size."""
    values = [offset(gs) for gs in product(choices, repeat=n)]
    size = len(values)
    den = []
    for k in range(n + 1):
        counts = Counter(v % (3**k) for v in values)
        den.append(prod(w**w for w in counts.values()))
    return den[0] == size**size and all(
        den[k + 1] * den[k - 1] <= den[k] ** 2 for k in range(1, n)
    )


def trit_squares():
    perms = list(permutations(range(3)))
    total = 0
    for cols in product(perms, repeat=3):
        if not all(len({c[r] for c in cols}) == 3 for r in range(3)):
            continue
        total += 1
        for c, d in permutations(cols, 2):
            shift = [d.index(k) for k in c]
            if len({0, shift[0], shift[shift[0]]}) != 3:
                return False
    return total == 12


def det(matrix):
    n = len(matrix)
    return sum(
        (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        * prod(row[j] for row, j in zip(matrix, p, strict=True))
        for p in permutations(range(n))
    )


def reconstruct(coeffs, anchors, i):
    """Apply the adjugate identity to values known only modulo 3^i."""
    h = len(anchors)
    matrix = [[x**d for d in range(h)] for x in anchors]
    vdm = prod(y - x for j, x in enumerate(anchors) for y in anchors[j + 1 :])
    if det(matrix) != vdm or order(vdm) >= i:
        return False
    mod = 3**i
    for j, a in enumerate(coeffs):
        replaced = [row[:] for row in matrix]
        for r, x in enumerate(anchors):
            replaced[r][j] = evaluate(coeffs, x) % mod
        if (det(replaced) - a * vdm) % mod:
            return False
    return True


def predict(coeffs, anchors, low, top):
    """Recover output from an anchor value, a partial input and one trit."""
    v = sum(order(y - x) for k, x in enumerate(anchors) for y in anchors[k + 1 :])
    if v >= low:
        return False, 0, set()
    trials = 0
    valuations = set()
    for x in anchors:
        diff = derivative(coeffs, x)
        if diff == 0 or diff % 3**low == 0:
            continue
        r = order(diff)
        valuations.add(r)
        for i in range(2 * low, top + 1):
            j = i - r
            mod = 3 ** (i + 1)
            # The available coefficients are known modulo 3^(i-v).
            truncated = tuple(a % 3 ** (i - v) for a in coeffs)
            for y in (0, 1, 2, 5, 8, 13):
                past = (x + 3**low * y) % 3**j
                unit = (derivative(truncated, past) // 3**r) % 3
                fixed = (
                    evaluate(coeffs, x)
                    + evaluate(truncated, past)
                    - evaluate(truncated, x)
                )
                for trit, extra in product(range(3), repeat=2):
                    z = past + 3**j * (trit + 3 * extra)
                    predicted = fixed + 3**i * unit * trit
                    trials += 1
                    if not unit or (evaluate(coeffs, z) - predicted) % mod:
                        return False, trials, valuations
    return True, trials, valuations


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 6 if args.quick else 9
    for gaps in ((1, 2), (1, 3), (2, 6)):
        check.check(
            f'Conditional trit entropy increments for {gaps}', increments(n, gaps)
        )
    check.check(
        'Relative column permutations in all ternary Latin squares', trit_squares()
    )
    anchors = (1, 2, 4, 5)
    polynomials = [
        (7, 1, 0, 0),
        (8, 3, 0, 0),
        (-2, 9, 0, 0),
        (2, -1, 3, 2),
        (8, 6, 12, 1),
        (-101, 0, 5, 9),
        (2, 18, 0, -9),
    ]
    top = 7 if args.quick else 11
    check.check(
        'Valuation of the four-point determinant',
        order(prod(y - x for j, x in enumerate(anchors) for y in anchors[j + 1 :]))
        == 2,
    )
    check.check(
        'Polynomial recovery with a loss of two trits',
        all(
            reconstruct(poly, anchors, i)
            for poly in polynomials
            for i in range(3, top + 1)
        ),
    )
    tests = [predict(poly, anchors, 3, top) for poly in polynomials]
    count = sum(t[1] for t in tests)
    check.check(
        f'Prediction in {count} aligned digit tests',
        count > 0 and all(t[0] for t in tests),
    )
    check.check(
        'All admissible derivative valuations tested',
        set.union(*(t[2] for t in tests)) == {0, 1, 2},
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
