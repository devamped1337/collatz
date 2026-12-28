"""Recover terminal records from lifts of a single word numerator.

Run uv run --no-sync python with this file from the repository root.
The full check exhausts low words through depth eight for two affine
families and four odd moduli. The quick check stops at depth five
and uses two moduli. Both take a few seconds or less, use exact
integers and the repository harness, and test no asymptotic estimate.
"""

from math import gcd

from tools import Checker, evidence_parser


def iterate(y, n):
    """Return the site and count by direct iteration."""
    count = 0
    for _ in range(n):
        if y % 2:
            y = (3 * y + 1) // 2
            count += 1
        else:
            y //= 2
    return y, count


def recover(rows, counts, slopes, high, floors, p, n, modulus, prescription):
    """Decode the base site modulo its lift period and every other site."""
    step = slopes[high]
    offset = 3 ** counts[high] * rows[high][1]
    top = (p + offset) * pow(1 << n, -1, step) % step
    intercepts = [step * q + s * top % step for q, s in zip(floors, slopes)]
    residue, error = divmod(slopes[0] * (p + offset) - (1 << n) * intercepts[0], step)
    if error:
        return None
    period = slopes[0] * modulus
    base = (residue + slopes[0] * prescription) * pow(1 << n, -1, period) % period
    top, error = divmod(step * base + intercepts[0], slopes[0])
    if error:
        return None
    sites = []
    for slope, intercept in zip(slopes, intercepts):
        site, error = divmod(slope * top - intercept, step)
        if error:
            return None
        sites.append(site)
    return tuple(sites)


def compare(rows, depth, modulus, check):
    """Compare exact input lifts and artificial lifts of the highest row."""
    leaders = set()
    tied = shared = negative = 0
    correct = complete = True
    for n in range(1, depth + 1):
        for y in range(1 << n):
            sites, counts = zip(*(iterate(a * y + b, n) for a, b in rows))
            slopes = [a * 3**j for (a, _), j in zip(rows, counts)]
            step = max(slopes)
            high = slopes.index(step)
            leaders.add(high)
            tied += slopes.count(step) > 1
            shared += gcd(gcd(step, slopes[0]), modulus) > 1
            floors = [
                (s * sites[high] - step * z) // step for s, z in zip(slopes, sites)
            ]
            negative += min(floors) < 0
            a, b = rows[high]
            numerator = (sites[high] << n) - 3 ** counts[high] * (a * y + b)
            direct = set()
            predicted = set()
            for lift in range(modulus):
                start = y + (lift << n)
                record = tuple(iterate(a * start + b, n) for a, b in rows)
                expected = tuple(site for site, _ in record)
                direct.add(expected)
                decoded = recover(
                    rows,
                    counts,
                    slopes,
                    high,
                    floors,
                    numerator % (step * modulus),
                    n,
                    modulus,
                    start % modulus,
                )
                correct &= decoded == expected and tuple(j for _, j in record) == counts
                predicted.add(
                    recover(
                        rows,
                        counts,
                        slopes,
                        high,
                        floors,
                        numerator % step + step * lift,
                        n,
                        modulus,
                        y % modulus,
                    )
                )
            complete &= len(direct) == modulus and predicted == direct
    check.check('every prescribed class reproduces its terminal vector', correct)
    check.check(
        'averaging the numerator lifts gives the unrestricted vectors', complete
    )
    return leaders, tied, shared, negative


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 5 if args.quick else 8
    moduli = (9, 15) if args.quick else (9, 15, 25, 45)
    families = (
        ((1, 0), (1, 1), (1, 2), (1, 3)),
        ((1, 0), (3, -112), (5, 2**84 + 9), (15, -11)),
    )
    print('Maximum depth', depth, 'odd moduli', moduli)
    for rows in families:
        for modulus in moduli:
            print('Rows', rows, 'modulus', modulus)
            leaders, tied, shared, negative = compare(rows, depth, modulus, check)
            check.check(
                'different maximizing rows and negative floors',
                len(leaders) > 1 and negative > 0,
            )
            if modulus % 3 == 0:
                check.check('the two steps and the modulus share a factor', shared > 0)
            if rows == families[0]:
                check.check('ties for the maximum occur', tied > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
