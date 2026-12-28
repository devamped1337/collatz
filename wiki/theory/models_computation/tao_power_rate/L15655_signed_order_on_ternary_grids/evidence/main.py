"""Check normalized endpoints, inverse counts, characters, and signed cutoffs.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence/main.py
Both modes use exact arithmetic and take a few seconds or less.
The tests concern finite identities and examples, not asymptotic estimates.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb

from tools import Checker, evidence_parser


def units(d):
    return [n for n in range(3**d) if n % 3]


def endpoint(p, x):
    j = 0
    for _ in range(p):
        if x % 2:
            x = (3 * x + 1) // 2
            j += 1
        else:
            x //= 2
    return Q(x, 3**j)


@cache
def exact(p, j, n):
    """Count lists with exact total p, keeping just the required trits."""
    if j == 0:
        return int(p == 0)
    count = 0
    for a in range(1, p - j + 2):
        u, rem = divmod((n << a) - 1, 3)
        if rem == 0 and (j == 1 or u % 3):
            count += exact(p - a, j - 1, u % 3 ** (j - 1))
    return count


def row(p, check):
    odd = Counter(endpoint(p, x) for x in range(1, 2**p + 1, 2))
    even = Counter(endpoint(p, x) for x in range(2, 2**p + 1, 2))
    check.check(f'root at {p}', (odd[1], even[1]) == (0, 1))
    targets = 0
    for j in range(1, p + 1):
        total = 0
        for n in units(j):
            r = Q(n, 3**j)
            c = exact(p, j, n)
            earlier = sum(exact(q, j, n) for q in range(j, p))
            check.check(f'starts at {p}, {r}', (odd[r], even[r]) == (c, earlier))
            check.check(f'rank bound at {p}, {r}', c + earlier >= comb(p // 4, j))
            total += c
            targets += 1
        check.check(f'total at {p}, {j}', total == comb(p - 1, j - 1))
    odd.subtract(even)
    return odd, targets


def recursion(p, current, previous, check):
    # Compare jumps on [0,1), including the value at zero.
    for b in (0, 1):
        jumps = Counter()
        for r, value in current.items():
            y = 2 * r - b
            if y < 1:
                jumps[max(y, 0)] += value
        for r, value in previous.items():
            if r == 1:
                continue
            if (r.numerator + b * r.denominator) % 2:
                r += Q(1, 3 * r.denominator)
            jumps[r] -= value
        if b:
            jumps[0] -= 1
            jumps[Q(1, 3)] += 1
        check.check(f'cumulative recursion at {p}, {b}', not any(jumps.values()))


def grid(p, current, depth, check):
    shifted = Counter()
    for r, value in current.items():
        shifted[r + Q(int(value > 0), r.denominator)] += value
    ordinary = sorted(current.items())
    delayed = sorted(shifted.items())
    i = k = s = f = count = 0
    for n in range(3**depth + 1):
        t = Q(n, 3**depth)
        while i < len(ordinary) and ordinary[i][0] <= t:
            s += ordinary[i][1]
            i += 1
        while k < len(delayed) and delayed[k][0] <= t:
            f += delayed[k][1]
            k += 1
        check.check(f'finite sign at {p}, {t}', 0 <= f <= s)
        if p == 2 and t == Q(1, 3):
            check.check('shift affects a coarse atom', (s, f) == (1, 0))
        if not any(v > 0 and r.denominator <= t.denominator for r, v in ordinary):
            check.check(f'equality at {p}, {t}', s == f)
        count += 1
    return count


def corrections(depth, check):
    targets = 0
    for m in range(3, depth + 1):
        for n in units(m):
            hits = []
            for h in range(1, 19):
                q, rem = divmod(2**h * n, 9)
                if q % 2 and q % 3 and rem < 3:
                    hits.append(2**h * n % 27)
            check.check(f'corrections at {m}, {n}', sorted(hits) == [10, 19])
            targets += 1
    return targets


def gaps(n, d, period):
    for a in range(1, period + 1):
        u, rem = divmod((n << a) - 1, 3)
        if rem == 0 and u % 3:
            yield a, u % 3**d


def pairs(d, check):
    # Count a+b by residue and output over a square of two full periods.
    period = 2 * 3 ** (d + 1)
    targets = units(d + 2)
    for n in targets:
        paths = Counter()
        for a, u in gaps(n, d + 1, period):
            for b, v in gaps(u, d, period):
                paths[(a + b) % period, v] += 1
        check.check(
            f'two-gap count at {d}, {n}',
            len(paths) == period * len(units(d)) and set(paths.values()) == {1},
        )
    return len(targets)


def characters(d, check):
    # Express the squared norm as a polynomial in a primitive M-th root.
    m = 2 * 3**d
    residues = units(d)
    powers = {pow(2, a, 3 ** (d + 1)): a for a in range(m)}
    count = 0
    for i in range(m // 3):
        if i % 3 == 0:
            continue
        for k in range(m):
            if k % 3 == 0:
                continue
            phases = [(3 * i * powers[u] - k * powers[1 + 3 * u]) % m for u in residues]
            poly = Counter((a - b) % m for a in phases for b in phases)
            poly[0] -= 3 * len(residues) // 2
            # The primitive root satisfies X^(2t) - X^t + 1 = 0.
            t = m // 6
            for a in range(m - 1, 2 * t - 1, -1):
                c = poly.pop(a, 0)
                poly[a - t] += c
                poly[a - 2 * t] -= c
            check.check(f'character norm at {d}, {i}, {k}', not any(poly.values()))
            count += 1
    return count


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, depth, limit = (6, 3, 2) if args.quick else (8, 5, 3)
    starts = targets = cutoffs = 0
    previous = None
    for p in range(1, last + 1):
        current, size = row(p, check)
        if previous is not None:
            recursion(p, current, previous, check)
        previous = current
        targets += size
        starts += 2**p
        cutoffs += grid(p, current, depth, check)
    residues = corrections(depth, check)
    squares = sum(pairs(d, check) for d in range(1, limit))
    norms = sum(characters(d, check) for d in range(2, limit + 1))
    actual = starts, targets, cutoffs, residues, squares, norms
    print(
        'Starts, targets, cutoffs, correction targets, squares, character pairs', actual
    )
    expected = (
        (126, 1086, 168, 18, 18, 48) if args.quick else (510, 9832, 1952, 234, 72, 480)
    )
    check.check('complete grids', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
