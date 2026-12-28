"""Enclose the multiplier exponents in the proof of L15415.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence/main.py
Both modes use rational arithmetic and the repository tools. The full run
also checks residues and image multiplicity at small cuts on longer paths.
Both take a few seconds or less. Neither tests the asymptotic estimates.
"""

from fractions import Fraction as Q
from functools import cache
from math import gcd

from tools import Checker, evidence_parser

ETA = Q(1, 10**9)
LOW = Q('0.630929753571')
HIGH = Q('0.630929753572')


@cache
def logarithm(x):
    """Enclose the natural log by integrating the geometric series."""
    w = (x - 1) / (x + 1)
    value = 2 * sum(w**j / j for j in range(1, 81, 2))
    error = 2 * abs(w) ** 81 / (81 * (1 - w * w))
    return value - error, value + error


@cache
def bits(x):
    """Include both signs, with positive denominator endpoints."""
    values = [a / b for a in logarithm(x) for b in logarithm(Q(2))]
    return min(values), max(values)


def entropy(x, index):
    """Cross entropy at a fixed x, decreasing in the weight for x > 1/2."""
    weight = (HIGH, LOW)[index]
    return -weight * bits(x)[1 - index] - (1 - weight) * bits(1 - x)[1 - index]


def constants(check):
    left, right = bits(Q(3))
    check('log base three of two', LOW < 1 / right <= 1 / left < HIGH)
    # H_2(x) decreases above one half. The log odds increase.
    h_min = entropy(HIGH, 0)
    h_max = entropy(LOW, 1)
    beta_min = LOW * bits(LOW / (1 - LOW))[0]
    beta_max = HIGH * bits(HIGH / (1 - HIGH))[1]
    check('entropy', Q('.949955') < h_min <= h_max < Q('.949956'))
    check('log odds cost', Q('.488') < beta_min <= beta_max < 1)
    check('prefix count', h_max + ETA < Q('.95'))
    check('upper cut coefficient', 2 * (1 - LOW) / (3 - LOW) < Q('.312'))
    check('large drift cost', Q('.52') * beta_min - (1 - h_min) > Q('.203'))
    check('Fourier error slope', Q('.74') * h_min - Q('.5') > Q('.202'))
    check('Fourier error intercept', h_max + 5 * ETA < Q('.95'))
    for theta in (Q('.84'), Q(1)):
        check(
            f'Fourier mean at {theta}',
            1 - (1 - h_max) * (2 * theta - ETA) + 5 * ETA < Q('.75') + theta / 5,
        )


def cut(check, spectral):
    if spectral:
        a, f = Q('.644632'), Q('.62575')
        cap, horizon = Q('.48'), Q('1.31')
        sigma, tau = Q('.93523'), Q('.967')
        gamma = Q('.115')
    else:
        a, f = Q('.646608'), Q('.62784')
        cap, horizon = Q('.4'), Q('1.14')
        sigma, tau = Q('.9433'), Q('.961')
        gamma = Q('.07')
    ha = [entropy(a, i) for i in (0, 1)]
    hf = [entropy(f, i) for i in (0, 1)]
    z = bits((1 - f) / (1 - a))
    # The signed coefficient is 3/2 - H(f) - H(a)/2 - z.
    errors = [Q(3, 2) - hf[i] - ha[i] / 2 - z[i] for i in (0, 1)]
    check(f'coefficient at {a}', max(map(abs, errors)) < Q('.000002'))
    check(f'weight loss at {f}', HIGH * bits(f / (1 - f))[1] < 1)
    check(f'large X at {cap}', sigma + cap * (tau - sigma) > Q('.95'))
    for theta in (Q(0), cap):
        if spectral:
            p = Q('.93522') + Q('.024') * theta
            b = Q(25, 64) * p - theta / 2
        else:
            p = sigma
            b = p - Q(3, 4)
        label = f'p={p}, theta={theta}'
        check(f'horizon {label}', 0 < b and p + b + 2 * ETA < horizon)
        check(f'cut upper bound {label}', Q('.312') * b < gamma)
        check(f'large K {label}', 1 - p + ETA > 0)
        check(f'small K/Q {label}', p + Q('.532') * b > Q('1.015'))
        upper = p * hf[1] + b * ha[1]
        cost = upper + gamma * max(map(abs, errors)) + ETA
        if spectral:
            mean, root = (
                (Q('.935208'), Q('.935214'))
                if not theta
                else (Q('.946279'), Q('.946510'))
            )
            check(f'mean table {label}', upper + 1 - p - b < mean)
            check(f'root table {label}', (upper + 1 - b) / 2 < root)
            budget = upper + Q('.000001')
            check(f'single line {label}', p + 2 * ETA < sigma + Q('.024') * theta)
            check(f'height cost {label}', Q('.024') < tau - sigma)
        else:
            check(f'variance comparison {label}', theta + gamma < Q('.5'))
            check(f'constant part {label}', upper < Q('1.0798964'))
            budget = Q('1.079897')
        check(f'word cost {label}', cost < budget)
        check(f'mean {label}', budget + 1 - p - b + 4 * ETA < p)
        check(f'root {label}', (budget + 1 - b) / 2 + 4 * ETA < p)


def paths(check, limit, depth):
    """Compare both residue prescriptions and detect actual merging."""
    images = {}
    residues = True
    integral = True
    for d in range(1, limit + 1, 2):
        if d % 3 == 0:
            continue
        for n in range(-2 * d, 2 * d + 1):
            if gcd(n, d) != 1:
                continue
            y = n
            j = carry = 0
            for u in range(depth + 1):
                q = 3**j
                residues &= (2**u * y - d * carry) % q == 0
                z = y
                later = weight = 0
                for t in range(depth):
                    odd = z % 2
                    z = (3**odd * z + d * odd) // 2
                    later = 3**odd * later + 2**t * odd
                    weight += odd
                    residues &= (3**weight * y + d * later) % 2 ** (t + 1) == 0
                starts = images.setdefault((u, j, Q(y, d)), set())
                if starts:
                    integral &= (Q(n, d) - next(iter(starts))).denominator == 1
                starts.add(Q(n, d))
                odd = y % 2
                y = (3**odd * y + d * odd) // 2
                carry = 3**odd * carry + 2**u * odd
                j += odd
    check('both residues at every cut', residues)
    check(
        'distinct starts at one grouped image occur',
        any(len(v) > 1 for v in images.values()),
    )
    check('integral separation at each grouped image', integral)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    constants(checker.check)
    cut(checker.check, False)
    cut(checker.check, True)
    paths(checker.check, 7 if args.quick else 31, 4 if args.quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
