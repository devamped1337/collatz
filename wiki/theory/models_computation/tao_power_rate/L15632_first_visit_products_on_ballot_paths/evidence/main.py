"""Check the first-visit convolution with four product tests.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence/main.py
Use rational arithmetic through date 22, or 12 with --quick.
Expect a few seconds or less. No limiting estimate is tested.
"""

from collections import Counter
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def preimages(t):
    if not t:
        yield 1
        return
    for y in preimages(t - 1):
        yield 2 * y
        if y % 3 == 2:
            yield (2 * y - 1) // 3


def killed_walk(horizon):
    mass = Counter({(0, 0): Q(1)})
    for t in range(1, horizon + 1):
        for h in range(t + 1):
            mass[t, h] = (mass[t - 1, h - 1] + mass[t - 1, h + 1]) / 2
    return mass


def tests(q):
    return Q(1), q, q**2 / 2, abs(q - Q(3, 4))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    horizon = 12 if args.quick else 22
    mass = killed_walk(horizon)
    source = Counter()
    visits = first = surviving = cells = 0
    for t in range(horizon + 1):
        exact = Counter()
        for x in preimages(t):
            visits += 1
            y = x
            excess = maximum = odd_count = 0
            product = Q(1)
            for _ in range(t):
                if y == 1:
                    break
                if y % 2:
                    odd_count += 1
                    product *= Q(3 * y, 3 * y + 1)
                    y = (3 * y + 1) // 2
                    excess += 1
                    maximum = max(maximum, excess)
                else:
                    y //= 2
                    excess -= 1
            else:
                first += 1
                check.check(
                    f'first product at {x}, {t}',
                    y == 1 and product == Q(x * 3**odd_count, 2**t),
                )
                if not maximum:
                    surviving += 1
                shifted = tests((1 - Q(1, 2 * x)) * product)
                for k, value in enumerate(tests(product)):
                    if not maximum:
                        exact[-excess, k] += value / x
                    weight = -value / x
                    if x % 3 == 2 and x > 2:
                        weight += Q(6, 2 * x - 1) * shifted[k]
                    source[t, -excess, maximum - excess, k] += weight
        for h in range(t + 1):
            prediction = [mass[t, h] * value for value in tests(Q(1))]
            for (i, d, level, k), weight in source.items():
                if level <= h:
                    prediction[k] += weight * mass[t - 1 - i, h + 1 - d] / 2
            for k, value in enumerate(prediction):
                check.check(f'row at {t}, {h}, test {k}', exact[h, k] == value)
                cells += 1
    totals = visits, first, surviving, cells
    print('Visits, first, surviving first, tested cells', totals)
    expected = (177, 86, 56, 364) if args.quick else (3465, 1518, 1034, 1104)
    check.check('product grid', totals == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
