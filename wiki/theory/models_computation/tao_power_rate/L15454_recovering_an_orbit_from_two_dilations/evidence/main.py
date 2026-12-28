"""Check signed dilation identities and the tie conventions by integer arithmetic.

Run from the repository root with uv run --no-sync python and this file.
The full run takes a few seconds. The quick run reduces the depths and
offsets. Neither tests an infinite limit or an orbit missing one.
"""

from collections import Counter
from math import gcd

from tools import Checker, evidence_parser


def site_count(x, t):
    """Return the site at t and the number of earlier odd departures."""
    count = 0
    for _ in range(t):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return x, count


def dilation_sums(a, t):
    """Sum over all odd slopes for each common input before taking powers."""
    q = 1 << t
    modulus = 2 * q
    left = [site_count(x + a, t) for x in range(modulus)]
    right = [site_count(x + 1, t) for x in range(modulus)]
    gaps = [u[1] - v[1] for u, v in zip(left, right)]
    bits = [u[0] % 2 - v[0] % 2 for u, v in zip(left, right)]
    sums = []
    for u in range(modulus):
        d = z = b = 0
        for c in range(1, modulus, 2):
            i = c * u % modulus
            d += gaps[i]
            z += abs(gaps[i])
            b += bits[i]
        sums.append((d, z, b))

    # Predict the conditional means from the undilated orbits.
    prefix = []
    for h in range(t + 1):
        y, j = site_count(a, h)
        x, k = site_count(1, h)
        prefix.append((j - k, y % 2 - x % 2))
    for u, (d, z, b) in enumerate(sums):
        h = (u & -u).bit_length() - 1 if u else t + 1
        gap, bit = prefix[min(h, t)]
        if h < t:
            gap -= bit
            cohort = gaps[1 << h :: 2 << h]
            absolute = sum(map(abs, cohort)) * (q // len(cohort))
        else:
            absolute = q * abs(gap)
        step = 0 if h < t else (-bit if u else bit)
        if (d, z, b) != (q * gap, absolute, q * step):
            return False

    # Both copies of a slope sum use the same u.
    packed = sum(bit**2 << (t - 1 - h) for h, (_, bit) in enumerate(prefix[:-1]))
    return (
        sum(d**2 for d, _, _ in sums) == 4 * q**2 * packed
        and sum(b**2 for _, _, b in sums) == 2 * q**2 * prefix[t][1] ** 2
    )


def dyadic_choices(limit):
    """Check both encodings at the last switch before an alternating tail."""
    endings = set()
    for a in range(1, limit + 1):
        x = a
        bits = []
        for h in range(256):
            if x <= 2:
                break
            bits.append(int(x % 2 != (1 - h % 2)))
            x, _ = site_count(x, 1)
        else:
            return False
        tail = int(x % 2 != (1 - len(bits) % 2))
        if not bits:
            if (a, tail) not in {(1, 0), (2, 1)}:
                return False
            continue
        endings.add(tail)
        if bits[-1] == tail:
            return False
        # Flip the last digit and constant tail. Both numbers agree.
        value = sum(d << i for i, d in enumerate(reversed(bits))) + tail
        other = [*bits[:-1], 1 - bits[-1]]
        if sum(d << i for i, d in enumerate(reversed(other))) + 1 - tail != value:
            return False
        h = len(bits) - 1
        if site_count(a, h)[0] != 4 or x != 2:
            return False
        if (other[-1] ^ (1 - h % 2), (1 - tail) ^ (h % 2)) != (1, 1):
            return False
    return endings == {0, 1}


def tie_checks(check):
    """Distinguish an outside crossing, an interior tie, and a merger."""
    first = [site_count(11, t) for t in range(1, 10)]
    second = [site_count(51, t) for t in range(1, 10)]
    cross = [x[1] - y[1] for x, y in zip(first, second)]
    check.check(
        'the first rows cross while both pairs keep strict order',
        cross[6:] == [1, 0, -1]
        and all(
            site_count(x, t)[1] > site_count(x + 1, t)[1]
            for t in range(1, 10)
            for x in (11, 51)
        ),
    )
    check.check(
        'a count tie can survive and reverse the sign',
        [site_count(36, t)[1] - site_count(35, t)[1] for t in (4, 5, 6)] == [-1, 0, 1]
        and site_count(35, 5) == (10, 2)
        and site_count(36, 5) == (11, 2),
    )
    check.check(
        'simultaneous site and count equality persists',
        site_count(2, 4) == site_count(3, 4) == (2, 2)
        and all(site_count(2, t) == site_count(3, t) for t in range(5, 16)),
    )


def main():
    """Use full binary periods in both modes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 6 if args.quick else 8
    offsets = [*range(1, 9 if args.quick else 33), 85, 97, 255, 256, 257]
    for t in range(depth + 1):
        modulus = 2 << t
        target = dict.fromkeys(range(1, modulus, 2), 2)
        check.check(
            f'depth {t} has two admissible lifts per odd residue in each interval',
            all(
                Counter(
                    c % modulus
                    for c in range(start, start + 3 * modulus)
                    if gcd(c, 6) == 1
                )
                == target
                for start in (1, 1 + 3 * modulus)
            ),
        )
        failures = [a for a in offsets if not dilation_sums(a, t)]
        check.check(
            f'depth {t} gives the class means and both signed identities',
            not failures,
            str(failures),
        )
    check.check('both dyadic choices and both endpoints', dyadic_choices(128))
    tie_checks(check)
    check.check(
        'the four lifts at date ten for the separated slopes',
        all(
            [site_count(c * u + b, 10) for c in (1, 3) for b in (1, 2)]
            == [(81 * v + 1, 4), (243 * v + 2, 5), (81 * v + 1, 3), (243 * v + 2, 4)]
            for v in range(16)
            for u in [5 + (v << 10)]
        ),
    )
    print(f'{len(offsets)} offsets at depths 0 through {depth}')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
