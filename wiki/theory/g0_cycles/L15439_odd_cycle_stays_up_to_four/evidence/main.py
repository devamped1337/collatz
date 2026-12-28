"""Check the two-word constants and the endpoint carry obstruction.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence/main.py
Both modes take about a second or less and use integers and 160-bit Arb
balls. Quick mode shortens the character layer samples. No nontrivial
integer cycle, limiting claim, or external theorem is tested.
"""

from collections import Counter
from itertools import product
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser


def log(x):
    return arb(x).log() / arb(2).log()


def rates(j, tau):
    """Cost of one active alphabet, or zero when equality is forced."""
    if tau is None:
        return arb(0), arb(0)
    t = arb(tau)
    Z = log(j) + t * log(t) + (1 - t) * log(1 - t) - t * log(j - 1)
    W = log(j) / j * (j - 1 - (j - 2) * t - 2 * ((j - 1) * t * (1 - t)).sqrt())
    return Z, W


def bounds(check):
    theta = log(3)
    # Ratio, two sine windows, common bound, stay exponent, reciprocal, visit test.
    rows = [
        ('27/8', '.055846', None, '.2512926', '.251293', '3.9794', '3.97'),
        ('4', '.033588', '.266667', '.3116489', '.311649', '3.2087', '3.2'),
    ]
    for ratio, tau2, tau3, bound, exponent, reciprocal, visit in rows:
        D = log(arb(ratio) / 2)
        pairs = (D - theta + 1) / theta
        singles = D / theta - 2 * pairs
        Z2, W2 = rates(2, tau2)
        Z3, W3 = rates(3, tau3)
        Z = singles * Z2 + pairs * Z3
        W = singles * W2 + pairs * W3
        Q = singles + theta * pairs
        F = Q - Z
        check.check(
            f'{ratio} signed kernel',
            0 < arb(tau2) < arb(1) / 2
            and (tau3 is None or 0 < arb(tau3) < arb(2) / 3)
            and pairs > 0
            and singles > 0
            and F < arb(bound)
            and Z + W < arb(bound) < arb(exponent),
            f'F={F}, Z+W={Z + W}',
        )
        check.check(
            f'{ratio} whole cycles and visits',
            arb(exponent) < arb(1) / 3
            and arb(exponent) * arb(reciprocal) < 1
            and arb(exponent) * arb(visit) < arb('.998'),
        )
        if ratio == '4':
            check.check(
                'wide band difference, sum, and word counts',
                F < arb('.312')
                and Q + W < 2 * arb('.312')
                and singles * theta + pairs * log(7) < arb('.906')
                and singles * theta + pairs * log(6) < arb('.847')
                and Q < arb('.523'),
            )
    for r in (arb(1) / 3, arb('.45')):
        sigma = arb('.989') * r
        check.check(
            f'close pairs at {r}',
            sigma + r < 1
            and sigma > arb('.329')
            and arb('.453') - arb('.141') * (1 - 2 * r) / arb('.312') < sigma,
        )
    check.check(
        'remaining ranges',
        arb('.425') + arb('.56') < 1
        and arb('.425') < arb('.99') * arb('.45')
        and arb('.53') < arb('.99') * arb('.56'),
    )
    check.check(
        'endpoint order and rotation',
        arb('.97') + 3 < arb('3.9794')
        and arb('.75') < 3 * theta - 4 < arb('.79')
        and arb('.92') < 5 * theta - 7 < 1,
    )


def layers(j, n):
    """Count the neighbors of each character by support size."""
    sizes = Counter()
    for x in product(range(j), repeat=n):
        i = n - x.count(0)
        sizes[i] += 1
        counts = Counter()
        for k, a in enumerate(x):
            for b in range(j):
                if a != b:
                    y = (*x[:k], b, *x[k + 1 :])
                    counts[n - y.count(0)] += 1
        expected = Counter({i - 1: i, i: (j - 2) * i, i + 1: (n - i) * (j - 1)})
        if counts != expected:
            return False
    return all(sizes[i] == comb(n, i) * (j - 1) ** i for i in range(n + 1))


def excursion():
    """Positive paths from a zero, with the sixth phase forced."""
    steps = (1, 2, 1, 2, 1)
    states = {(0, 0, 0, 0, 0)}
    for i, f in enumerate(steps):
        following = set()
        for u, left, right, v0, v3 in states:
            for x, y in product(range(4), repeat=2):
                if i and steps[i - 1] == 1 and (x < left or y < right):
                    continue
                v = x - y
                successor, rem = divmod(3 * u + v, 1 << f)
                if rem == 0 and successor > 0:
                    following.add(
                        (successor, x, y, v if i == 0 else v0, v if i == 3 else v3)
                    )
        states = following
    return {(u, v0, v3) for u, _, _, v0, v3 in states if u % 4 == 0}


def paths(check):
    """Follow six separate odd paths and verify their normalized equations."""
    y = [
        1099571170043,
        1099630715975,
        2198666039403,
        2198904176905,
        2198785104763,
        2199380529771,
    ]
    bits = ('110000', '110100', '100000', '111001', '110000', '111111')
    gaps = (1, 2, 1, 2, 1)
    minimum = 1 << 40
    carries = []
    for i, row in enumerate(bits):
        check.check(
            f'date {i} odd sites in the band',
            all(x % 2 and minimum <= x and 8 * x <= 27 * minimum for x in y),
        )
        A = [1 + int(bit) for bit in row]
        Y = [a * x for a, x in zip(A, y, strict=True)]
        carries.append(sum(Y[:3]) - sum(Y[3:]))
        if i == len(gaps):
            break
        values = [3 * x + 1 for x in y]
        y = [x // (x & -x) for x in values]
        following = [(1 + int(bit)) * x for bit, x in zip(bits[i + 1], y, strict=True)]
        check.check(
            f'date {i + 1} normalized recurrence',
            [x << gaps[i] for x in following]
            == [3 * x + a for x, a in zip(Y, A, strict=True)],
        )
    check.check('nonzero forced carry', carries == [0, 1, 1, 2, 2, 4])


def main():
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 160
    check = Checker()
    bounds(check)
    paths(check)
    outcomes = excursion()
    check.check(
        'sign at the forced date',
        (4, 2, 2) in outcomes and outcomes <= {(4, 2, 2), (4, 2, 3)},
        str(sorted(outcomes)),
    )
    for j in (2, 3):
        for n in range(1, 4 if args.quick else 8):
            check.check(f'character neighbors j={j} n={n}', layers(j, n))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
