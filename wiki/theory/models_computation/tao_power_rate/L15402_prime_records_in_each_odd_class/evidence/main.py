"""Check triangular words, the lifted identity and the two adjacent pairs.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence/main.py
This uses the repository tools and standard library integer arithmetic.
The full run uses centers below 2^17 and takes a few seconds or less.
The quick run uses centers below 2^11. Neither tests an asymptotic law.
"""

from math import isqrt

from tools import Checker, evidence_parser


def shortcut(x, steps):
    count = 0
    for _ in range(steps):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def lifted(x, steps):
    for _ in range(steps):
        x = 3 * x + (x & -x)
    return x


def lift_matches(y, t):
    site, count = shortcut(y, t)
    target = t + 3
    return lifted(y, target) == lifted(site, target - count) << t


def cells(x, quarter, lengths):
    offset = 0
    result = []
    for length in lengths:
        scaled = 3 ** (offset // 2) * (4 * x + quarter) >> (offset + 2)
        result.append(scaled % (1 << length))
        offset += length
    return tuple(result)


def phases(limit):
    """Compute time minus twice the count at one, by strong induction."""
    phase = [0] * (limit + 1)
    for y in range(2, limit + 1):
        x = y
        offset = 0
        for _ in range(512):
            offset += 1 - 2 * (x % 2)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            if x < y:
                break
        else:
            return None
        phase[y] = phase[x] + offset
    return phase


def prime_table(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[0] = prime[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (limit - p * p) // p)
    return prime


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    lengths = (2, 4, 2) if args.quick else (2, 4, 2, 4, 2)
    size = 1 << sum(lengths)
    for quarter in range(4):
        words = {cells(x, quarter, lengths) for x in range(size)}
        check.check(f'cell permutation at fraction {quarter}/4', len(words) == size)
    sample = 128 if args.quick else 2048
    check.check(
        'lift by the remaining odd count at every cut through 32',
        all(lift_matches(y, t) for y in range(1, sample + 1) for t in range(33)),
    )
    check.check('bit threshold above every other slope bound', 10**20 < 2**19 * 3**30)
    expected = {
        8: (128, 102, 60, 43, 35, 21),
        10: (512, 389, 234, 137, 110, 63),
        12: (2048, 1462, 877, 464, 330, 200),
        14: (8192, 5678, 3417, 1612, 1117, 668),
        16: (32768, 21972, 13171, 5709, 3828, 2280),
    }
    largest = 10 if args.quick else 16
    limit = (2 << largest) + 1
    phase = phases(limit)
    if not check.check(f'descent for every start through {limit}', phase is not None):
        return check.finish()

    direct = [shortcut(y, 256) for y in range(1, sample + 2)]
    check.check(
        'all direct paths have reached the cycle', all(x <= 2 for x, _ in direct)
    )
    check.check(
        'eventual agreement matches direct simultaneous site and count equality',
        all(
            (phase[y] == phase[y + 1]) == (direct[y - 1] == direct[y])
            for y in range(1, sample + 1)
        ),
    )
    prime = prime_table(limit)
    for bits in range(8, largest + 1, 2):
        x = 1 << bits
        totals = [0] * 6
        for y in range(x + 1, 2 * x, 2):
            right = phase[y] != phase[y + 1]
            left = phase[y] != phase[y - 1]
            for offset in (0, 3) if prime[y] else (0,):
                totals[offset] += 1
                totals[offset + 1] += right
                totals[offset + 2] += left
        print(bits, totals)
        check.check(
            f'odd and prime counts at 2^{bits}', tuple(totals) == expected[bits]
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
