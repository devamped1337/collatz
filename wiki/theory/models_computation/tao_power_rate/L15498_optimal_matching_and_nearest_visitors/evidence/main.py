"""Check dyadic matching capacities, first contractions and reversed offsets.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. The quick run reduces the two
exhaustive ranges. These finite identities do not test limiting laws.
"""

from tools import Checker, evidence_parser


def match(n, mask):
    """Use integer mass in units of the reciprocal of k times (n-k)."""
    k = mask.bit_count()
    balance = [n - k if mask >> i & 1 else -k for i in range(n)]
    edges = []
    widths = [1 << j for j in range((n - 1).bit_length() + 1)]
    for width in widths:
        for start in range(0, n, width):
            block = range(start, min(n, start + width))
            left = [i for i in block if balance[i] > 0]
            right = [i for i in block if balance[i] < 0]
            while left and right:
                i, j = left[-1], right[-1]
                mass = min(balance[i], -balance[j])
                balance[i] -= mass
                balance[j] += mass
                edges.append((i, j, mass))
                if not balance[i]:
                    left.pop()
                if not balance[j]:
                    right.pop()
    # Test every block from the final coupling, including the partial end.
    if any(balance):
        return 0
    for width in widths:
        for start in range(0, n, width):
            stop = min(n, start + width)
            ones = sum(mask >> i & 1 for i in range(start, stop))
            capacity = min(ones * (n - k), (stop - start - ones) * k)
            inside = sum(
                mass for i, j, mass in edges if start <= i < stop and start <= j < stop
            )
            if capacity != inside:
                return 0
    return len(widths)


def words(t):
    """Enumerate one complete period and test all widths first crossed."""
    size = 1 << t
    parity_words = set()
    crossings = 0
    for residue in range(size):
        y = size + residue
        site = y
        scale = 1
        level = 1
        mask = 0
        for step in range(1, t + 1):
            if site % 2:
                mask |= 1 << (step - 1)
                scale *= 3
                site = 3 * site + 1
            site //= 2
            # The running maximum of step - log_2(scale) grows by at most one.
            if scale << level <= 1 << step:
                offset = (site << step) - scale * y
                x = y - (1 << level) + 1
                if not 0 <= 2 * offset <= step << step:
                    return 0, 0
                if 2 * ((site << step) - scale * x) > (step + 2) << step:
                    return 0, 0
                level += 1
                crossings += 1
        parity_words.add(mask)
        numerator = 0
        trits = 0
        weight = 1
        for s in range(1, t + 1):
            if mask >> (t - s) & 1:
                numerator += weight << (t - s)
                trits += weight * pow(2, -s, scale)
                weight *= 3
        if size * site != scale * y + numerator:
            return 0, 0
        if (scale * residue + numerator - size * trits) % (size * scale):
            return 0, 0
    return len(parity_words), crossings


def main():
    """Compare the constructions and check the entropy cutoff by integers."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n_max, t_max = (7, 8) if args.quick else (10, 12)
    levels = 0
    for n in range(2, n_max + 1):
        total = sum(match(n, mask) for mask in range(1, (1 << n) - 1))
        expected = ((1 << n) - 2) * (1 + (n - 1).bit_length())
        check.check(f'all block capacities for {n} sites', total == expected)
        levels += total

    counts = crossings = 0
    for t in range(1, t_max + 1):
        count, crossed = words(t)
        check.check(f'full coverage and identities at {t} bits', count == 1 << t)
        counts += count
        crossings += crossed

    n = 10000
    for k, above in [(6090, True), (6091, False)]:
        check.check(f'{k}/{n} in the contraction range', 3**k < 2**n)
        difference = n**n - (3 * k) ** k * (n - k) ** (n - k)
        check.check(
            f'correct entropy sign at {k}/{n}', difference * (1 if above else -1) > 0
        )
    print('Assignment levels, parity words, first crossings', levels, counts, crossings)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
