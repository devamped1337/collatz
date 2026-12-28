"""Check finite cell permutations and the projection identity in L15400.

Run from the repository root with uv run --no-sync python and this file.
Use integer arithmetic on binary, ternary, and composite-base words.
Allow a few seconds for all cases. The quick run uses smaller examples.
Neither mode tests an asymptotic estimate or the prime comparison.
"""

from itertools import product
from math import comb

from tools import Checker, evidence_parser


def cells(base, multiplier, size, check):
    """Compare the run formula with interval tests in the input variable."""
    q = base**base
    count = q**size
    changed = 0
    for remainder in (0, q - 1):
        seen = set()
        for word in range(count):
            # Time t = base, buffer R = base - 1. Include one omitted period.
            start = q * (word + count) + remainder
            digits = []
            for i in range(size):
                scale = multiplier ** ((base - 1) * i)
                cell = (scale * (q * word + remainder) // q ** (i + 1)) % q
                residue = (scale * start) % q ** (i + 2)
                if cell != residue // q ** (i + 1):
                    check.check('cell interval', False, str((start, i)))
                    return
                if remainder and cell != (scale * word // q**i) % q:
                    changed += 1
                digits.append(cell)
            seen.add(tuple(digits))
        check.check(
            f'base {base}, multiplier {multiplier}, remainder {remainder} permutes',
            len(seen) == count,
        )
    check.check(f'fraction matters in base {base}', changed > 0, str(changed))


def output(words):
    """Apply (12) on two-bit cells and test the sign of the final count."""
    buffer = 2 * len(words)
    centered = 0
    for word in words:
        x = 3 ** (centered + buffer) * word
        for _ in range(2):
            centered += x % 2
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        centered -= 1
    return int(centered > 0)


def projection(size, check):
    """Compute every projection and the resampling energy separately."""
    q = 4
    count = q**size
    values = {w: output(w) for w in product(range(q), repeat=size)}
    energy = 0
    for w, value in values.items():
        for i in range(size):
            for y in range(q):
                other = w[:i] + (y,) + w[i + 1 :]
                energy += (value - values[other]) ** 2

    total = dict.fromkeys(values, 0)
    weighted = discarded = 0
    for mask in range(1 << size):
        # Each factor is q times either E_i or 1-E_i.
        part = values
        for i in range(size):
            updated = {}
            for w, value in part.items():
                mass = sum(part[w[:i] + (y,) + w[i + 1 :]] for y in range(q))
                updated[w] = q * value - mass if mask & (1 << i) else mass
            part = updated
        norm = sum(v * v for v in part.values())
        degree = mask.bit_count()
        weighted += degree * norm
        if degree**4 > size**3:
            discarded += norm
        for w, value in part.items():
            total[w] += value

    check.check('all binary tuples', len(values) == count)
    check.check(
        'binomial positive tail',
        2 * sum(values.values()) == count - comb(2 * size, size),
    )
    check.check('direct disagreement count', energy == (180 if size == 3 else 3780))
    check.check(
        'pointwise reconstruction', total == {w: count * v for w, v in values.items()}
    )
    check.check('resampling energy', energy * count**2 == 2 * q * weighted)
    check.check('nonzero discarded part', 0 < discarded < weighted)
    print(
        'Binary test size, passing words, resampling sum',
        size,
        sum(values.values()),
        energy,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    size = 3 if args.quick else 5
    cells(2, 3, size, check)
    cells(3, 5, 2 if args.quick else 3, check)
    if not args.quick:
        cells(4, 3, 2, check)
    projection(size, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
