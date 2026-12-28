"""Check inverse sections by exact forward and reverse enumeration.

Run from the repository root with uv run --no-sync python and this file.
The full run takes a few seconds. The quick run reduces the maximum date.
No finite run tests the gauge or the distributional limits.
"""

from collections import Counter

from tools import Checker, evidence_parser


def forward(targets, limit):
    """List every visit from a positive integer through the last date."""
    result = {}
    for x in range(1, (max(targets) << limit) + 1):
        z, k = x, 0
        seen = set()
        for n in range(limit + 1):
            if z in targets:
                result[z, n, x] = k, (z << n) - 3**k * x, z not in seen
                seen.add(z)
            if z % 2:
                z = 3 * z + 1
                k += 1
            z //= 2
    return result


def inverse(targets, limit, check):
    result = {}
    all_dates = Counter()
    stopped = Counter()
    cuts = Counter()
    for n in range(limit + 1):
        unique = True
        for word in range(1 << n):
            # The low bit is the first inverse bit. Work over denominator 2^n.
            counts = [(word % (1 << t)).bit_count() for t in range(n + 1)]
            k = counts[n]
            num = sum(
                3 ** (counts[i] - 1) << (n - i)
                for i in range(1, n + 1)
                if word >> (i - 1) & 1
            )
            scale = 3**k
            addresses = [y for y in targets if ((y << n) - num) % scale == 0]
            if not addresses:
                continue

            # A record prefix has negative height relative to every earlier
            # date. Its tail must have positive height at every later date.
            def rises(i, j, counts=counts):
                return 1 << (127 * (j - i)) > 3 ** (128 * (counts[j] - counts[i]))

            choices = [
                i
                for i in range(n + 1)
                if not any(rises(j, i) for j in range(i))
                and all(rises(i, j) for j in range(i + 1, n + 1))
            ]
            if len(choices) != 1:
                unique = False
                continue
            cut = choices[0]
            cuts[cut] += len(addresses)
            for y in addresses:
                x = ((y << n) - num) // scale
                # Only 1 and 2 in the tested rows return. The inverse lap
                # has low bits 01 in reading order at 1, and 10 at 2.
                lap = n >= 2 and (y, word % 4) in {(1, 2), (2, 1)}
                key = y, n, x
                if key in result:
                    unique = False
                result[key] = k, num, not lap
                if not k:
                    continue
                for strict in [False, True]:
                    if strict and cut:
                        continue
                    cell = y, k, num << (limit - n), strict
                    all_dates[cell] += scale << (limit - n)
                    if word >> (n - 1):
                        # The possible zero tails have lengths 0 through limit-n.
                        stopped[cell] += scale * ((1 << (limit - n + 1)) - 1)
        check.check(f'date {n}, unique cut and distinct integer endpoints', unique)
    check.check('both initial and later cuts occur', bool(cuts[0] and cuts[1]))
    check.check(
        'summing zero tails agrees at each offset and count', all_dates == stopped
    )
    return result


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    targets = {1, 2, 3, 4, 5, 7, 11, 16}
    limit = 8 if args.quick else 13
    direct = forward(targets, limit)
    lifted = inverse(targets, limit, check)
    check.check('all visits, offsets, counts and first visits agree', direct == lifted)
    check.check('inverse lap at one', lifted.get((1, 2, 1)) == (1, 1, False))
    check.check('two halvings to one', lifted.get((1, 2, 4)) == (0, 0, True))
    check.check(
        'only doubling at a nonunit',
        {x for y, _, x in lifted if y == 3} == {3 << i for i in range(limit + 1)},
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
