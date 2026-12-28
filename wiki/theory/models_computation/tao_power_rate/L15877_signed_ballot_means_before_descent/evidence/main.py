"""Check the moved negative threshold and the fair-period lattice formula.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence/main.py
Use integers on parity periods through date 16 and the negative interval
through 512, reduced to 10 and 64 with --quick. Expect a few seconds or
less. These finite checks establish no asymptotic formula.
"""

from math import comb

from tools import Checker, evidence_parser


def marks(x, p):
    excess = maximum = 0
    for _ in range(p):
        if x % 2:
            x = (3 * x + 1) // 2
            excess += 1
            maximum = max(maximum, excess)
        else:
            x //= 2
            excess -= 1
    return excess, maximum


def check_period(check, p):
    counts = [0] * (p + 1)
    for x in range(2**p):
        excess, high = marks(x, p)
        if not high:
            counts[-excess] += 1
    for j in range(3 * p + 2):
        # Multiply both means by 3 * 2^p at threshold b = j/3.
        value = sum(max(3 * h - j, 0) * count for h, count in enumerate(counts))
        k = j // 3 + 1
        k += (p - k) % 2
        top = (p - k) // 2
        expected = 0
        if top >= 0:
            expected = (3 * k - j) * comb(p, top)
            expected += 6 * sum(comb(p, i) for i in range(top))
        check.check(f'lattice at {p}, {j}/3', value == expected)


def check_negative(check, upper):
    last = 0
    while 4 ** (last + 1) <= upper**2 * 3 ** (last + 1):
        last += 1
    alive = 0
    for p in range(1, last + 1):
        for x in range(1, upper + 1):
            excess, high = marks(-x, p)
            # D_p >= -b after exponentiating, with no log rounding.
            check.check(f'negative at {p}, {x}', upper**2 * 3 ** (p + excess) >= 4**p)
            alive += high == 0 and excess < 0
    print('Descent date and surviving positive heights on negative inputs', last, alive)
    check.check('the threshold removes positive heights', alive > 0)
    return last


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    period, upper = (10, 64) if args.quick else (16, 512)
    print('Last full period and negative interval size', period, upper)
    for p in range(1, period + 1):
        check_period(check, p)
    last = check_negative(check, upper)
    check.check('negative grid', last == (28 if args.quick else 43))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
