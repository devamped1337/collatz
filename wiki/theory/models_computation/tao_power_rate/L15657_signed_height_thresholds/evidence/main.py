"""Compare the two inverse cuts and the signed threshold with forward iteration.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence/main.py
All tests use integers or fractions. The full run takes a few seconds.
The checks concern identities, not the asymptotic sign or prefactor.
"""

from collections import defaultdict
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def height(x, m):
    for _ in range(m):
        x = (3 * x + (x & -x)) // 2
    return Q(x << m, 3**m)


def orbit(x):
    """Track odd sites through an upper bound on the first minimum time."""
    spare = (x & -x).bit_length() - 1
    sites = [x >> spare]
    dates = [spare]
    while dates[-1] < 128 * x.bit_length():
        y = 3 * sites[-1] + 1
        g = (y & -y).bit_length() - 1
        sites.append(y >> g)
        dates.append(dates[-1] + g)
    return sites, dates


def offset(dates, a, b):
    """The local inverse order starts at forward index b."""
    return sum(
        (Q(3 ** (b - i - 1), 2 ** (dates[b] - dates[i])) for i in range(a, b)),
        Q(0),
    )


def rectangles(check, limit, depth):
    tests = early = late = ties = weights = 0
    for x in range(1, limit + 1):
        sites, dates = orbit(x)
        scores = [y**128 << t for y, t in zip(sites, dates)]
        j = scores.index(min(scores))
        z, t = sites[j], dates[j]
        start = z - offset(dates, 0, j)
        check.check(f'head identity at {x}', Q(2**t, 3**j) * start == x)
        for m in range(2, depth + 1):
            y, v = sites[m], dates[m]
            local = offset(dates, 0, m)
            value = height(x, m)
            if j < m:
                f = height(z, m - j)
                early += 1
            else:
                f = z - offset(dates, m, j)
                late += 1
            check.check(
                f'cuts at {x}, {m}',
                Q(2**t, 3**j) * f == value == Q(y << v, 3**m)
                and Q(2**v, 3**m) * (y - local) == x
                and (j >= m) == (min(scores[:m]) > min(scores[m:])),
            )
            cases = [(Q(x), value - x, Q(1))]
            for p in (2 * m - 1, 2 * m, 2 * m + 1):
                bound = Q(2**p, 3**m)
                b = 1 - Q(m, p)
                moment = 1 / (4 * b * (1 - b))
                scale = Q(1, 2**p) / (1 - b) ** m / b ** (p - m)
                for source in (Q(236), Q(301)):
                    d = source * Q(3**j, 2**t)
                    target = source * Q(3**m, 2**v)
                    # Combine the two powers containing log_2(3) before evaluating.
                    global_factor = (2 * b) ** (p - t + 2 * (j - m)) * moment ** (j - m)
                    global_weight = 3**j * (1 - b) ** j * b ** (t - j)
                    local_weight = 3**m * (1 - b) ** m * b ** (v - m)
                    check.check(
                        f'weights at {x}, {m}, {p}, {source}',
                        source * scale * global_factor * global_weight / d
                        == source * scale * (2 * b) ** (p - v) * local_weight / target
                        == 1,
                    )
                    weights += 1
                    for alpha in (1, 1 - bound / source, 1 - bound / (2 * source)):
                        cases.append((source, bound, alpha))
                for source in (bound, bound / 2):
                    for alpha in (0, Q(3, 5), 1):
                        cases.append((source, bound, alpha))
            for source, bound, alpha in cases:
                d = source * Q(3**j, 2**t)
                target = source * Q(3**m, 2**v)
                threshold = bound * Q(3**m, 2**v)
                keep = x <= source and value - alpha * x <= bound
                first = start <= d and source * (f - alpha * start) <= bound * d
                second = (
                    y - local <= target and (1 - alpha) * y + alpha * local <= threshold
                )
                check.check(
                    f'crossing at {x}, {m}, {source}, {bound}, {alpha}',
                    keep == first == second,
                )
                tests += 1
                ties += keep and value - alpha * x == bound
    return tests, early, late, ties, weights


def cumulatives(check, limit):
    starts = cutoffs = 0
    for p in range(1, limit + 1):
        atoms = defaultdict(int)
        weak = [0] * (p + 1)
        strict = [0] * (p + 1)
        for x in range(1, 2**p + 1):
            y, j = x, 0
            for _ in range(p):
                j += y % 2
                y = (3 * y + 1 if y % 2 else y) // 2
            sign = 1 if x % 2 else -1
            atoms[Q(y, 3**j)] += sign
            starts += 1
            u = x
            for m in range(1, p + 1):
                u = (3 * u + (u & -u)) // 2
                weak[m] += sign * (u <= 2 ** (p - m))
                strict[m] += sign * (u < 2 ** (p - m))
        for m in range(1, p + 1):
            cutoff = Q(1, 3**m)
            left = sum(w for r, w in atoms.items() if r < cutoff)
            right = left + atoms.get(cutoff, 0)
            shifted = sum(
                w
                for r, w in atoms.items()
                if r + Q(int(w > 0), r.denominator) <= cutoff
            )
            check.check(
                f'height sums at {p}, {m}',
                (left, right) == (strict[m], weak[m]) and shifted == min(left, right),
            )
            cutoffs += 1
    return starts, cutoffs


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth, dates = (64, 5, 7) if args.quick else (300, 8, 12)
    cases = rectangles(check, limit, depth)
    print('Rectangles, earlier cuts, later cuts, ties, weight pairs', cases)
    counts = cumulatives(check, dates)
    print('Forward starts, cumulative cutoffs', counts)
    expected = (
        (9472, 91, 165, 277, 1536, 254, 28)
        if args.quick
        else (77700, 548, 1552, 2148, 12600, 8190, 78)
    )
    check.check('complete test ranges', cases + counts == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
