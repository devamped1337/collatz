"""Check common rounding at two and cyclotomic interpolation modulo p.

Run with uv run --no-sync python and this file from the repository root.
Both runs take a few seconds or less. The quick run reduces the sets of
weights and primes. Exact integer tests do not establish the cover counts
or the asymptotic probability estimates.
"""

from itertools import combinations, product
from math import comb, prod

from tools import Checker, evidence_parser


def test_rounding(check, quick):
    # Logarithms in units of (ln 2)/6. The determinants are nonzero.
    columns = [(1, 0), (0, 1), (1, 1), (2, 4)]
    costs = {}
    for i, j in combinations(range(4), 2):
        (a, b), (c, d) = columns[i], columns[j]
        det = abs(a * d - b * c)
        costs[i, j] = -6 * ((det & -det).bit_length() - 1)

    def winners(weights):
        scores = {
            (i, j): cost - weights[i] - weights[j]
            for (i, j), cost in costs.items()
            if j < len(weights)
        }
        best = max(scores.values())
        return best, {key for key in scores if scores[key] == best}

    samples = [-7, 0, 2] if quick else [-7, 0, 1, 4, 13]
    failures = []
    for weights in product(samples, repeat=4):
        best, bases = winners(weights)
        total = 0
        for shift in range(6):
            rounded = [6 * ((x + shift) // 6) for x in weights]
            value, after = winners(rounded)
            if not bases <= after:
                failures.append((weights, shift))
            total += value
        if total != 6 * best:
            failures.append((weights, total))
    check.check(
        'common shifts preserve winners and expectation',
        not failures,
        str(failures[:1]),
    )

    # Independent shifts can change even a unique maximizing pair.
    _, before = winners((2, 1, 4))
    _, after = winners((6, 0, 0))
    check.check(
        'separate shifts change the winner', before == {(0, 1)} and after == {(1, 2)}
    )


def test_interpolation(check, p):
    d = p - 1
    g = next(i for i in range(2, p) if len({pow(i, j, p) for j in range(d)}) == d)
    nodes = [pow(g, i, p) for i in range(d)]
    # In F_p[T]/(T^(p-1)) take zeta = 1-T. Index the table by exponents.
    powers = [[(-1) ** k * comb(a, k) % p for k in range(d)] for a in range(p)]
    failures = []
    for i in range(d):
        denominators = [
            prod(x - y for y in nodes[: i + 1] if y != x) for x in nodes[: i + 1]
        ]
        row = [denominators[-1] * pow(z, -1, p) % p for z in denominators]
        for b in range(p):
            terms = [powers[b * x % p] for x in nodes[: i + 1]]
            for k in range(i + 1):
                coefficient = sum(c * term[k] for c, term in zip(row, terms)) % p
                nonzero = k == i and (b != 0 or i == 0)
                if bool(coefficient) != nonzero:
                    failures.append((i, b, k))
        # Evaluate the reduced binomial coefficients for z_i at zeta.
        for k in range(d):
            value = sum(c * powers[u][k] for u, c in enumerate(powers[i])) % p
            if value != (k == i):
                failures.append((i, k))
    check.check(f'p={p}, row orders and multipliers', not failures, str(failures[:1]))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    test_rounding(check, args.quick)
    primes = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in (primes[:3] if args.quick else primes):
        test_interpolation(check, p)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
