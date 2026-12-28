"""Check ternary classes, density increments and successive odd records.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence/main.py
Full uses words through length 6, dates through 12 and successor excursions
through 8 steps. Quick uses 4, 8 and 4. Both use the repository tools and
exact Python integers, take seconds or less and do not test any limit.
"""

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def reflected(n, h):
    if h > n or (n - h) % 2:
        return 0
    j = (n + h) // 2
    return comb(n, j) - comb(n, j + 1)


def words(k):
    for r in product((0, 1), repeat=k):
        h = 0
        for bit in r:
            h += 2 * bit - 1
            if h < 0:
                break
        else:
            yield r, h


def inverse(r, u):
    for bit in r:
        if bit:
            u, rem = divmod(2 * u - 1, 3)
            if rem:
                return None
        else:
            u *= 2
    return u


def densities(depth, last, check):
    """Scale R_k by 2^k and R_(n,k) by 2^n."""
    count = differences = 0
    previous = []
    for k in range(depth + 1):
        legal = []
        for r, h in words(k):
            modulus = 3 ** sum(r)
            count += 1
            lifts = [u for u in range(1, 3 * modulus + 1) if inverse(r, u) is not None]
            check.check(
                f'one legal class {r}',
                len(lifts) == 3 and len({u % modulus for u in lifts}) == 1,
            )
            legal.append((r, h, modulus))
        total = Counter()
        for u in range(1, 3**k + 1):
            row = Counter()
            for r, h, modulus in legal:
                if inverse(r, u) is None:
                    continue
                row[-1] += modulus * (h + 1)
                for n in range(k, last + 1):
                    row[n] += modulus * reflected(n - k, h)
            total.update(row)
            if k:
                old = Counter()
                correction = Counter()
                for r, h, modulus in previous:
                    y = inverse(r, u)
                    if y is None:
                        continue
                    sign = 3 * (y % 3 == 2) - 1
                    old[-1] += 2 * modulus * (h + 1)
                    correction[-1] += modulus * sign * (h + 2)
                    for n in range(k, last + 1):
                        old[n] += modulus * reflected(n - k + 1, h)
                        correction[n] += modulus * sign * reflected(n - k, h + 1)
                old.update(correction)
                check.check(f'increments {k}, {u}', old == row)
                differences += 1
        check.check(f'harmonic mean {k}', total[-1] == 6**k)
        for n in range(k, last + 1):
            check.check(f'bridge mean {n}, {k}', total[n] == 3**k * reflected(n, 0))
        previous = legal
    return count, differences


def terminal(x):
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
    return x


def successors(depth, check):
    """Enumerate complete odd binary and ternary blocks."""
    cells = 0
    for k in range(0, depth + 1, 2):
        for q in range(3):
            modulus = 3 ** (q + k // 2 + 1)
            actual = Counter()
            expected = Counter()
            for u in range(1, (2 ** (k + 2)) * 3**q, 2):
                site = (3 * u + 1) // 2
                bits = []
                excess = 0
                for _ in range(k):
                    bit = site % 2
                    bits.append(bit)
                    excess += 2 * bit - 1
                    if excess > 0:
                        break
                    site = (3 * site + 1) // 2 if bit else site // 2
                if excess == 0 and site % 2:
                    check.check(f'successor {k}, {q}, {u}', site == terminal(2 * u))
                    actual[tuple(bits), u % 3**q, site % modulus] += 1
            half = pow(2, -1, modulus)
            for r, h in words(k):
                if h:
                    continue
                for u in range(3**q):
                    site = u
                    for bit in (1, *r[::-1]):
                        site = ((3 * site + 1) if bit else site) * half % modulus
                    expected[r[::-1], u, site] += 1
            check.check(f'word and site counts {k}, {q}', actual == expected)
            cells += len(actual)
    return cells


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last, excursion = (4, 8, 4) if args.quick else (6, 12, 8)
    count, differences = densities(depth, last, check)
    cells = successors(excursion, check)
    print('Reverse words, residue rows, successor cells', (count, differences, cells))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
