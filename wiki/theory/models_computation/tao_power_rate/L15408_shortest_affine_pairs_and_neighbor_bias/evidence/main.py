"""Check the affine restarts, length identity and finite partitions exactly.

Run from the repository root with uv run --no-sync python and this file.
The quick run uses a single small octave and a shorter lift grid.
Neither run estimates an asymptotic error.
"""

from math import isqrt

from tools import Checker, evidence_parser


def shortcut(site, steps, count=0):
    for _ in range(steps):
        if site % 2:
            site = (3 * site + 1) // 2
            count += 1
        else:
            site //= 2
    return site, count


def ordered(first, second):
    if first[1] > second[1]:
        first, second = second, first
    gap = second[1] - first[1]
    return gap, second[0] - 3**gap * first[0]


def restarts(check):
    transitions = (
        ((0, 1), (1, 2), (1, -1)),
        ((1, 2), (1, 1), (1, 2)),
        ((1, 1), (2, 2), (0, 0)),
        ((1, 0), (1, 0), (1, -1)),
        ((1, -1), (2, -1), (0, -1)),
        ((2, 2), (2, 1), (2, -1)),
        ((2, 1), (3, 2), (1, -1)),
    )
    for (gap, shift), even, odd in transitions:
        children = [
            ordered(shortcut(u, 1), shortcut(3**gap * u + shift, 1, gap))
            for u in (0, 1)
        ]
        check.check(f'children of {(gap, shift)}', children == [even, odd])
    for w in (0, 1):
        u = 948 + 2048 * w
        triple = [shortcut(site, 11, j) for j, site in enumerate((u, 3 * u, 9 * u + 1))]
        end = (38 + 3**4 * w, 4)
        check.check(
            f'eleven-step class at quotient {w}',
            triple == [end, (338 + 3**6 * w, 6), end]
            and ordered(*triple[:2]) == (2, -4),
        )


def lifted(site, steps):
    for _ in range(steps):
        site = 3 * site + (site & -site)
    return site


def phases(limit):
    # Each successful descent joins a previously checked orbit.
    phase = [0] * (limit + 1)
    for y in range(2, limit + 1):
        z = y
        offset = 0
        for _ in range(4096):
            if z % 2:
                z = (3 * z + 1) // 2
                offset -= 1
            else:
                z //= 2
                offset += 1
            if z < y:
                phase[y] = phase[z] + offset
                break
        else:
            return None
    return phase


def census(size, phase):
    prime = bytearray([1]) * (2 * size + 1)
    prime[0] = prime[1] = 0
    for p in range(2, isqrt(2 * size) + 1):
        if prime[p]:
            prime[p * p :: p] = bytes(1 + (2 * size - p * p) // p)
    samples = [[0] * 6, [0] * 6]
    for y in range(size + 1, 2 * size, 2):
        left, center, right = phase[y - 1 : y + 2]
        classes = len({left, center, right})
        for i in range(1 + prime[y]):
            counts = samples[i]
            counts[0] += 1
            counts[1] += center != right
            counts[2] += center != left
            counts[3] += classes > 1
            counts[4] += left == right != center
            counts[5] += classes == 3
    return samples


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    restarts(check)
    starts, depth = (128, 12) if args.quick else (2048, 32)
    cases = 0
    for y in range(1, starts + 1):
        for n in range(1, depth + 1):
            z, j = shortcut(y, n)
            cases += lifted(y, n) == (lifted(z, n - j) << n)
    check.check('length reconstruction', cases == starts * depth)
    check.check('strict bit threshold', 10**20 < 2**19 * 3**30)

    small = [[128, 102, 60, 106, 24, 32], [43, 35, 21, 38, 8, 10]]
    large = [
        [524288, 334680, 200382, 368527, 98234, 68301],
        [73586, 47004, 28194, 51822, 13785, 9591],
    ]
    grids = [(2**8, small)]
    if not args.quick:
        grids.append((2**20, large))
    limit = 2 * grids[-1][0] + 1
    phase = phases(limit)
    if not check.check(f'descent through {limit}', phase is not None):
        return check.finish()
    check.check('isolated center at 263', phase[262:265] == [5, -3, 5])
    check.check('three distinct at 283', phase[282:285] == [7, 0, -7])
    direct = [shortcut(y, 256) for y in range(1, starts + 2)]
    check.check('direct paths reach the cycle', all(z <= 2 for z, _ in direct))
    check.check(
        'direct agreement matches arrival phases',
        all(
            (direct[y - 1] == direct[y]) == (phase[y] == phase[y + 1])
            for y in range(1, starts + 1)
        ),
    )
    for size, expected in grids:
        samples = census(size, phase)
        check.check(f'odd and prime triple counts at {size}', samples == expected)
        for count, right, left, split, isolated, distinct in samples:
            check.check(
                f'partition identity for {count} centers',
                right + left == split + isolated + distinct,
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
