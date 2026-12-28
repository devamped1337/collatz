"""Check gain accounting and opposite triangular bases of the clock argument.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/evidence/main.py
Uses the shared tools and the Python standard library. No input files.
Both modes use integer and rational arithmetic and reductions modulo 101.
Full mode tries 240 relation spaces, quick mode 40. Both take seconds.
The finite tests do not certify sublinear errors or a theorem about limits.
"""

from fractions import Fraction as F
from itertools import product
from random import Random

from tools import Checker, evidence_parser

rng = Random(291226)


def reduction(rows, order, p):
    rows = [row.copy() for row in rows]
    pivots = []
    for col in order:
        r = len(pivots)
        pos = next((i for i in range(r, len(rows)) if rows[i][col] % p), None)
        if pos is None:
            continue
        rows[r], rows[pos] = rows[pos], rows[r]
        scale = pow(rows[r][col], -1, p)
        rows[r] = [scale * x % p for x in rows[r]]
        for i in range(r + 1, len(rows)):
            coef = rows[i][col]
            rows[i] = [
                (a - coef * b) % p for a, b in zip(rows[i], rows[r], strict=True)
            ]
        pivots.append(col)
    return pivots


def triangular_basis(size, order, p):
    rows = [[0] * size for _ in range(size)]
    for t, i in enumerate(order):
        rows[i][i] = 1
        for j in order[:t]:
            rows[i][j] = rng.randrange(p)
    return rows


def rank_checks(trials):
    p = 101
    cases = 0
    for _ in range(trials):
        blocks = rng.randrange(2, 6)
        width = rng.randrange(1, 5)
        size = blocks * width
        rank = rng.randrange(1, size - width + 1)
        ids = list(range(size))
        rows = [[rng.randrange(p) for _ in ids] for _ in range(rank)]
        if any(
            len(reduction(rows, [i for i in ids if i // width != b], p)) < rank
            for b in range(blocks)
        ):
            continue
        rev = [i // width * width + width - 1 - i % width for i in ids]
        left = reduction(rows, rev, p)
        right = reduction(rows, ids[::-1], p)
        if not all(
            a // width < b // width for a, b in zip(left, right[::-1], strict=True)
        ):
            return False
        for order, deleted in ((ids, right), (rev[::-1], left)):
            basis = triangular_basis(size, order, p)
            restricted = [row for i, row in enumerate(basis) if i not in deleted]
            if len(reduction(rows + restricted, ids, p)) != size:
                return False
        cases += 1
    return 5 * cases >= 4 * trials


def gains(k):
    # Entries are upper bounds on base-two log gains. The argument uses
    # order and addition, so no approximation to log(3) is needed here.
    branches = set()
    for a, b, u, v, m in product(
        range(k + 1), range(k + 1), range(-k, k + 1), range(-k, k + 1), range(2 * k)
    ):
        if a < u or b < v:
            continue
        f = max(a, b) if u == v else max(a, b, m + u, m + v)
        if f == max(a, b):
            new = m + min(a, b)
            branches.add(0 if u == v else 1)
        else:
            new = max(b + u, a + v) - max(u, v)
            branches.add(2)
        if new < 0 or new + f > m + a + b:
            return False
    return branches == {0, 1, 2}


def residual(k):
    samples = 0
    for d, p in product(range(-k, k + 1), repeat=2):
        t = F(3) ** p / F(2) ** d
        if t == 1:
            continue
        if abs(1 - t) < F(1, t.denominator):
            return False
        for ex, ey in ((-2, 1), (1, -2), (0, 2), (1, 1)):
            intercept, err, old = F(7, 9), F(-3, 5), F(9, 4)
            x = intercept + err + ex
            y = t * (intercept - old + err) + ey
            new = x - y
            r = new - (1 - t) * intercept - t * old
            z = intercept + r / (1 - t)
            e = (ey - t * ex) / (1 - t)
            if x != z + e or y != z - new + e:
                return False
            samples += 1
    return samples == 4 * ((2 * k + 1) ** 2 - 1)


def cancellation(k):
    for n in range(1, k + 1):
        for j in range(n + 1):
            c = F(j, n)
            for d, p in product(range(-3, 4), repeat=2):
                # The identities are linear in theta. Test two rational values.
                for theta in (F(3, 2), F(5, 3)):
                    real = theta * p - d
                    delta = (1 - c) * d + c * theta * p
                    if (d, -theta * p) != (-c * real + delta, -(1 - c) * real - delta):
                        return False
                    left, right = F(-7, 3), F(19, 7)
                    # Weighted log contributions for two unrelated rates.
                    if -c * left - (1 - c) * right + c * left + (1 - c) * right != 0:
                        return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    k = 2 if args.quick else 5
    trials = 40 if args.quick else 240
    checker.check('Gap costs in all three branches', gains(k))
    checker.check('Residual reconstruction with signed errors', residual(k))
    checker.check('Clock mismatch and paired rates', cancellation(k))
    checker.check('Chronological pivots and both real bases', rank_checks(trials))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
