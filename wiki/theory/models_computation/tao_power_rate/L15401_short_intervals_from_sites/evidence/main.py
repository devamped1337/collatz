"""Test the two inverse estimates and the forward averages in L15401.

Run from the repository root with uv run --no-sync python and this file.
Use exact integers and fractions on all starts in two finite intervals.
The quick run takes the smaller interval. Allow a few seconds.
A finite time cap is used for entrances. No limit is tested.
"""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt

from tools import Checker, evidence_parser


def trace(start, base, multiplier, cutoff, date, inverses):
    """Read a date and the first entrance through the last tabulated time."""
    x = start
    count = 0
    entrance = None
    for t, row in enumerate(inverses):
        if t == date:
            site = x, row[count]
        if x <= cutoff and entrance is None:
            entrance = x, row[count]
        if x % base:
            count += 1
            x = (multiplier * x + base - 1) // base
        else:
            x //= base
    return site, entrance


def shifted_masses(bound, length, check):
    """Scale the signed difference of the two sampling laws by X times P_X."""
    starts = range(bound + 1, 2 * bound + 1)
    primes = [x for x in starts if all(x % p for p in range(2, isqrt(x) + 1))]
    weights = dict.fromkeys(starts, -len(primes))
    for prime in primes:
        weights[prime] += bound
    mass = total = 0
    for z in range(bound + 1, 2 * bound + length):
        mass += weights.get(z, 0) - weights.get(z - length, 0)
        total += abs(mass)
        if bound + length <= z <= 2 * bound:
            count = bisect_right(primes, z) - bisect_right(primes, z - length)
            if mass != bound * count - length * len(primes):
                check.check('interior window count', False, str(z))
                break
    check.check('nontrivial signed masses', sum(weights.values()) == 0 and total > 0)
    return weights, total


def sample(root, base, multiplier, check):
    bound = root**8
    error, width, cutoff = root**4, root**5, root**6
    # floor(log_base(X)/(4 gamma)), with exact power comparisons.
    date = 0
    while base ** (4 * (date + 1) * base) <= bound**base * multiplier ** (
        4 * (date + 1) * (base - 1)
    ):
        date += 1
    inverses = [
        [Fraction(base**t, multiplier**j) for j in range(t + 1)]
        for t in range(date + base + 1)
    ]

    @cache
    def choices(site, index):
        offset = index * bound
        return [
            (value, ratio)
            for row in inverses
            for ratio in row
            if bound - error <= (value := site * ratio - offset) <= 2 * bound + error
        ]

    weights, shifted = shifted_masses(bound, cutoff, check)
    laws = [Counter(), Counter()]
    costs = [0, 0]
    good_date = ambiguous = good_pair = spurious = 0
    for x, weight in weights.items():
        (site, true), left = trace(x, base, multiplier, cutoff, date, inverses)
        _, right = trace(x + bound, base, multiplier, cutoff, date, inverses)
        candidates = [
            site * q
            for q in inverses[date]
            if bound - width <= site * q <= 2 * bound + width
        ]
        if abs(site * true - x) <= error:
            good_date += 1
            if site * true not in candidates:
                check.check('true date inverse retained', False, str(x))
                return
            if len(candidates) > 1:
                ambiguous += 1
                if (
                    2 * (bound + error) + width
                    < 2 * x
                    < 2 * (2 * bound - 2 * width - error)
                ):
                    check.check('ambiguity confined to ends', False, str(x))
                    return
        estimate = candidates[0] if candidates else bound

        pair = (left and left[0], right and right[0])
        first = bound
        if left and right:
            matches = [
                (a, q, r)
                for (a, q), (b, r) in product(choices(pair[0], 0), choices(pair[1], 1))
                if abs(a - b) <= 2 * error
            ]
            if matches:
                first = matches[0][0]
            if (
                abs(left[0] * left[1] - x) <= error
                and abs(right[0] * right[1] - x - bound) <= error
            ):
                good_pair += 1
                if not any((q, r) == (left[1], right[1]) for _, q, r in matches):
                    check.check('true entrance inverses retained', False, str(x))
                    return
                for _, q, r in matches:
                    if (q, r) == (left[1], right[1]):
                        continue
                    spurious += 1
                    a, b = q / left[1], r / right[1]
                    if abs((a - b) * x + (1 - b) * bound) > (2 + a + b) * error:
                        check.check('spurious match bound', False, str(x))
                        return

        for i, (label, value) in enumerate(((site, estimate), (pair, first))):
            laws[i][label] += weight
            rounded = min(2 * bound, max(bound + 1, round(value)))
            costs[i] += 2 * abs(weight) * min(cutoff, abs(x - rounded))

    prefix = f'X={bound}, base={base}'
    for law, cost, name in zip(laws, costs, ('date', 'pair'), strict=True):
        check.check(
            f'{prefix}, {name} transfer',
            shifted <= cutoff * sum(map(abs, law.values())) + cost,
        )
    observed = date, good_date, ambiguous, good_pair, spurious
    expected = {
        (256, 2): (9, 236, 0, 102, 435),
        (256, 3): (2, 256, 49, 207, 203),
        (6561, 2): (15, 5911, 0, 1708, 2463),
        (6561, 3): (3, 6561, 466, 5175, 840),
    }
    check.check(
        f'{prefix}, recovery coverage', observed == expected[bound, base], str(observed)
    )
    print(prefix, observed)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    roots = (2,) if args.quick else (2, 3)
    for root in roots:
        sample(root, 2, 3, check)
        sample(root, 3, 2, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
