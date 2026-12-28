"""Check the active-date drift and reverse extraction with rational arithmetic.

Run from the repository root with uv run --no-sync python and this file.
The quick run shortens all prefix records. Neither run tests a limit.
"""

from fractions import Fraction
from itertools import groupby, product

from tools import Checker, evidence_parser


def path(z, n):
    sites = [z]
    counts = [0]
    for _ in range(n):
        bit = z.numerator % 2
        z = (3**bit * z + bit) / 2
        sites.append(z)
        counts.append(counts[-1] + bit)
    return sites, counts


def numerator(counts, start, end):
    return sum(
        (1 << (i - start)) * 3 ** (counts[end] - counts[i + 1])
        for i in range(start, end)
        if counts[i + 1] != counts[i]
    )


def reverse(d, q, x, a, y, b, gap):
    n = len(gap) - 1
    signed = y[n] - Fraction(3) ** gap[n] * x[n]
    active = [gap[t] != 0 or gap[t + 1] != 0 for t in range(n)]
    intervals = [(flag, len(list(group))) for flag, group in groupby(active)]
    for flag, length in reversed(intervals):
        start = n - length
        j = b[n] - b[start]
        right = signed * (1 << length)
        if flag:
            right += Fraction(3) ** gap[n] * numerator(a, start, n)
            # Recover the class using only the fractional part of q.
            den = q.denominator
            residue = q.numerator * pow(2**start, -1, den) * 3 ** b[start] % den
            value = right - 3**j * Fraction(residue, den)
            local = numerator(b, start, n)
            if value.denominator != 1 or (value.numerator - local) % 3**j:
                return False
            right -= local
        signed = right / 3**j
        n = start
    return signed == q and gap[0] == d


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 6 if args.quick else 9
    words = {}
    for u in range(1 << n):
        x, a = path(Fraction(u), n)
        words[u] = (x, a)
    keys = {(a[-1], numerator(a, 0, n)) for _, a in words.values()}
    check.check('fixed-count local numerators identify every word', len(keys) == 1 << n)
    states = 0
    signs = set()
    mixed = False
    for d, num, den in product((-2, 0, 1), (-8, -1, 1, 12), (1, 9)):
        q = Fraction(num, den)
        drift = 0
        decodes = True
        preserves = True
        for u, (x, a) in words.items():
            slope = Fraction(3) ** d
            y, b = path(slope * u + q, n)
            gap = [d + j - i for i, j in zip(a, b, strict=True)]
            drift += (
                abs(gap[-1])
                - abs(d)
                - sum(gap[t] == 0 and gap[t + 1] != 0 for t in range(n))
            )
            decodes &= reverse(d, q, x, a, y, b, gap)
            signs.add((gap[-1] > 0) - (gap[-1] < 0))
            mixed |= any(
                gap[i : i + 2] == [0, 0] and gap[i + 2] != 0 for i in range(n - 1)
            )
            lift = num * pow(den, -1, 1 << n) % (1 << n)
            preserves &= path(slope * u + lift, n)[1] == b
            states += 1
        check.check(
            f'degree {d}, translation {q}: drift, lift and reverse',
            drift == 0 and preserves and decodes,
        )
    check.check(
        'all records, both terminal signs, ties and resumption',
        states == 24 << n and signs == {-1, 0, 1} and mixed,
    )
    # The lift preserves a word while changing terminal equality.
    x, a = words[0]
    y, b = path(Fraction(1 << n), n)
    check.check('zero lift loses the terminal difference', a == b and y[n] - x[n] == 1)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
