"""Certify the bound on five-prime covers of odd predecessors.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15465_five_prime_covers_of_odd_predecessors/evidence/main.py
Uses the repository tools and integer arithmetic. Both modes check the
complete certificate. Only the extra direct controls are shorter in quick
mode. No actual least miss is available to test.
"""

from heapq import heappop, heappush
from itertools import product
from math import gcd, prod

from tools import Checker, evidence_parser

Q = 2**24 - 1
SMALL = 2**12 - 1
TESTS = (9, 5, 7, 13, 17, 241)


def factors(n):
    """Distinct prime factors by trial division."""
    p = 2
    while p * p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def orders(check):
    expected = {
        2: [5],
        3: [7, 9],
        4: [17],
        5: [11, 31],
        6: [13],
        8: [257],
        9: [19, 73],
        12: [241],
        16: [65537],
    }
    for d, tests in expected.items():
        found = [
            p
            for p in factors(4**d - 1)
            if p > 3 and all(pow(4, j, p) != 1 for j in range(1, d))
        ]
        if d == 3:
            check.check('order at nine', [4**i % 9 for i in range(1, 4)] == [4, 7, 1])
            found.append(9)
        check.check(f'tests at order {d}', sorted(found) == tests, str(found))


def covers(check):
    """Enumerate every subset of the tests with every possible class."""
    periods = [next(d for d in range(1, 13) if pow(4, d, p) == 1) for p in TESTS]
    check.check('periods', periods == [3, 2, 3, 6, 4, 12])
    check.check('two moduli', prod(TESTS[:4]) == SMALL and prod(TESTS) == Q)
    short, long = set(), set()
    for residues in product(*(range(-1, d) for d in periods)):
        use = {p: j for p, j in zip(TESTS, residues) if j >= 0}
        if len(use) > 5:
            continue
        if not all(
            any(j == s % d for d, j in zip(periods, residues)) for s in range(12)
        ):
            continue
        if 9 not in use:
            use[3] = 0
        modulus = prod(use)
        root = 0
        for p, j in use.items():
            m = modulus // p
            root += m * pow(m, -1, p) * pow(4, -j, p)
        for e in (0, 1):
            b = root * pow(2, -e, modulus) % modulus
            if SMALL % modulus == 0:
                short.update(range(b, SMALL, modulus))
            else:
                long.update(range(b, Q, modulus))
    other = {b for b in long if b % SMALL not in short}
    check.check('residue counts', len(short) == 24 and len(other) == 960)
    return short, other


def forward(v):
    return v * ((Q + 1) // 2) % Q, (3 * v + 1) * ((Q + 1) // 2) % Q


def backward(w):
    yield 0, 2 * w % Q
    if w % 3 == 2:
        for j in range(3):
            yield 1, ((2 * w - 1) // 3 + j * (Q // 3)) % Q


def certificate(check, short, other):
    """Reduce all nonempty paths between extra marks to short paths."""
    p = [0] * SMALL
    for _ in range(20):
        new = p.copy()
        for v in range(SMALL):
            for bit, w in enumerate(forward(v)):
                cost = 3 - 16 * (bit and v in short)
                new[w % SMALL] = min(new[w % SMALL], p[v] + cost)
        p = new

    def cost(v, bit, w):
        return 3 - 16 * (bit and v % SMALL in short) + p[v % SMALL] - p[w % SMALL]

    check.check('first potential range', (min(p), max(p)) == (-20, 0))
    if not check.check(
        'every reduced edge has nonnegative cost',
        all(
            cost(v, bit, w) >= 0
            for v in range(SMALL)
            for bit, w in enumerate(forward(v))
        ),
    ):
        return

    # Reverse distances of cost at most 9 to any extra mark.
    tails = {}
    for y in other:
        queue, seen = [(0, y)], set()
        while queue:
            c, w = heappop(queue)
            if w in seen:
                continue
            seen.add(w)
            tails.setdefault(w, []).append((y, c))
            for bit, v in backward(w):
                d = c + cost(v, bit, w)
                if d < 10 and v not in seen:
                    heappush(queue, (d, v))

    # Join at one edge after a prefix of cost at most 13.
    edges = {}
    for x in other:
        queue, seen = [(0, x, True)], set()
        while queue:
            c, v, first = heappop(queue)
            if not first:
                if v in seen:
                    continue
                seen.add(v)
            for bit, w in enumerate(forward(v)):
                if first and bit == 0:
                    continue
                d = c + cost(v, bit, w)
                for y, e in tails.get(w, []):
                    if d + e < 23:
                        edges[x, y] = min(edges.get((x, y), 23), d + e)
                if d <= 13 and w not in seen:
                    heappush(queue, (d, w, False))
    check.check('ordered pairs of cost below 23', len(edges) == 362)

    h = dict.fromkeys(other, 0)
    for _ in range(2):
        new = h.copy()
        for (x, y), c in edges.items():
            new[y] = min(new[y], h[x] + c - 16)
        h = new
    check.check('second potential range', (min(h.values()), max(h.values())) == (-7, 0))
    check.check(
        'all short paths between extra marks',
        all(c >= 16 + h[y] - h[x] for (x, y), c in edges.items()),
    )


def controls(check, short, other, bound):
    for n in range(1, 33):
        x = n
        for _ in range(70):
            if x == 1:
                break
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        check.check(f'{n} reaches one within 70 steps', x == 1)
    check.check('strict density margin', 100**5 < 2**8 * 33**5)

    def direct(b):
        for g in range(1, 25):
            numerator = (b << g) - 1
            if numerator % 3 == 0 and gcd(numerator // 3, Q) == 1:
                return False
        return True

    sample = {n for n in range(1, bound, 2) if n % 3}
    sample.update(b if b % 2 else b + Q for b in other | short)
    check.check(
        'direct divisibility on odd representatives and an initial interval',
        all(direct(b) == (b % SMALL in short or b % Q in other) for b in sample),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    orders(check)
    short, other = covers(check)
    certificate(check, short, other)
    controls(check, short, other, 4096 if args.quick else 131072)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
