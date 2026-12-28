"""Enumerate binary continuations at a minimum under the two pair maps.

Each partial list of long positions also gives one leaf by finishing with
short steps. All divisions and congruences use exact integers.
"""

from bisect import bisect_left
from functools import cache


def demand(ok, why):
    if not ok:
        raise ArithmeticError(why)


def earliest(j, floor):
    i = j
    while 9**i * (27 * floor + 11) ** j < (9 * floor) ** j << (3 * i + 4 * j):
        i += 1
    return i


def ternary_keys(depth, cut, c):
    """Scaled residues of the predecessor of a long arrival."""
    m = 3**depth
    u = 9 * pow(8, -1, m)
    v = 27 * pow(128, -1, m)
    t = c * pow(128, -1, m)
    a = b = current = [0]
    for _ in range(depth):
        a, b, current = (
            b,
            current,
            [x * u % m for x in b] + [(x * v + t) % m for x in a],
        )
    inv = pow(2, -cut - 7, m)
    a = b = None
    for i, x in enumerate(current):
        current[i] = inv * x % m
    current.sort()
    demand(
        all(current[i - 1] < current[i] for i in range(1, len(current))),
        'duplicate ternary key',
    )
    return m, inv, current


def further(z, c, predecessor):
    """Return the number of valid additional steps, with a survival guard."""
    for i in range(64):
        if z % 8 == 0:
            z = 9 * (z // 8)
        elif z % 128 == predecessor:
            z = (27 * z + c) // 128
        else:
            return i
    raise ArithmeticError(('surviving continuation', z))


def search(cut, depth, bits, c):
    """Test small survivors both with and without prescribed predecessors.

    In the original coordinate check the least positive representative.
    For both translations also test the lifts whose predecessors
    have enough prior legal steps. Return seven counts for reproducibility.
    """
    demand(earliest(1, 1) == 12 and 8**11 == 2**33, 'first 11 short steps')
    floor = 2**33
    demand(c in (1, 11), 'translation')
    base, pre = (10, 47) if c == 11 else (23, 109)
    demand(27 * pre + c == 128 * base, 'predecessor')
    mod, inv, keys = ternary_keys(depth, cut, c)
    top = ((1 << bits) + 5 - 48 * base) // 1296
    demand(top < mod << cut, 'at most one pass through the residue circle')
    ladder = []
    j = 1
    while True:
        lo = earliest(j, floor)
        hi = (cut + 6 - 4 * j) // 3
        ladder.append((lo, hi))
        if lo > hi:
            break
        j += 1

    @cache
    def endings(i, k):
        n = max(i, (cut + 2 - 4 * k) // 3)
        h = 3 * n + 4 * k
        demand(cut <= h <= cut + 6, 'cut')
        mul = 3 ** (2 * n + k)
        return (h, mul, -pow(27 * mul, -1, 1 << h), (1 << h) - 1, 9 ** (n - i))

    @cache
    def children(i, k):
        lo, hi = ladder[k]
        return tuple(
            (r, 3 * 9 ** (r - i), c << (3 * r + 4 * k - 3))
            for r in range(max(i + 1, lo), hi + 1)
        )

    if cut == 275:
        demand([row[0] for row in ladder] == [15, 29, 43, 57, 72, 86], 'long positions')
    leaves = one = first_max = inspected = hits = longest = 0
    stack = [(0, 0, 0)]
    while stack:
        i, k, extra = stack.pop()
        h, mul, inverse, mask, suffix = endings(i, k)
        leaves += 1
        # w_0=base+27v. The exact numerator after n steps is
        # mul*w_0 + extra*9**(n-i). Solve one congruence modulo 2^h.
        total = base * mul + extra * suffix
        v = (total * inverse) & mask
        w = base + 27 * v
        x = (total + 27 * mul * v) >> h
        # Same future without a prescribed past. Every positive w_0
        # no larger than 2^cut is the least positive binary lift.
        q = (w - 1) >> h
        if c == 11 and w - (q << h) <= 1 << cut:
            one += 1
            first_max = max(first_max, further(x - mul * q, c, pre))
        # With the past, predecessor is pre+128v modulo one lift.
        if v <= top:
            y = (inv * (pre + 128 * v)) % mod
            limit = (top - v) >> cut
            pos = bisect_left(keys, y)
            while True:
                if pos == len(keys):
                    y -= mod
                    pos = 0
                d = keys[pos] - y
                if d > limit:
                    break
                inspected += 1
                pos += 1
                if d % (1 << (h - cut)):
                    continue
                hits += 1
                z = x + 27 * mul * (d >> (h - cut))
                longest = max(longest, further(z, c, pre))
        for r, f, translation in children(i, k):
            stack.append((r, k + 1, extra * f + translation))
    return len(keys), leaves, one, first_max, inspected, hits, longest
