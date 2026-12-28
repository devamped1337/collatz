"""Check the gap principle for the carries of a unit on small cases.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/evidence/main.py
Allow one minute. With --quick the run takes a few seconds.

Every comparison uses Python integers. The checks are:

- clauses (a) and (c) for every unit modulo 3^L: the bound on a run of
  zero carries from every position, a nonzero carry in every window
  x, ..., y with y >= x/gamma, and the count of nonzero carries;
- clause (b) for the units 4^(-p) with 1 <= p <= 80: the run of zero
  carries starts at p and has the largest length the bound allows;
- clause (d) for seeded low frequencies.

It then finds the exact least number of nonzero carries c_1, ..., c_(L-1)
over all units, for L through 50, by a complete search. The least numbers
are compared with the count in clause (c) and printed.
"""

from __future__ import annotations

import random

from tools import Checker, evidence_parser


def balanced(x: int, modulus: int) -> int:
    """Return the representative of x in [-modulus/2, modulus/2)."""
    x %= modulus
    return x - modulus if 2 * x >= modulus else x


def carries(u: int, length: int) -> list[int]:
    """Return c_0, ..., c_(length-1) for the unit u modulo 3^length."""
    out = []
    previous = 0
    power = 1
    for p in range(length):
        current = balanced(u * 4 ** (p + 1), 3 * power)
        out.append((current - 4 * previous) // power)
        previous = current
        power *= 3
    return out


def longest(p: int) -> int:
    """Return the largest l with 2 * 4^l < 3^(p + l)."""
    length = 0
    while 2 * 4 ** (length + 1) < 3 ** (p + length + 1):
        length += 1
    return length


def forced(x: int, y: int) -> bool:
    """Return whether y >= x/gamma, that is 4^(y - x) >= 3^y."""
    return 4 ** (y - x) >= 3**y


def least_count(length: int) -> int:
    """Return 1 + floor(log(length)/log(4.81)), at least the count in (c)."""
    # 4.81 < 1/gamma < 4.82
    count = 1
    while 481**count <= length * 100**count:
        count += 1
    return count


def check_units(chk: Checker, length: int) -> None:
    """Check clauses (a) and (c) for every unit modulo 3^length."""
    top = [longest(p) for p in range(length)]
    windows = [
        (x, y) for x in range(1, length) for y in range(x, length) if forced(x, y)
    ]
    need = [least_count(size) for size in range(1, length + 1)]
    gap = window = number = True
    attained = 0
    for u in range(3**length):
        if u % 3 == 0:
            continue
        c = carries(u, length)
        run = 0
        for p in range(length - 1, 0, -1):
            run = run + 1 if c[p] == 0 else 0
            gap = gap and run <= top[p]
            attained += run == top[p]
        window = window and all(any(c[x : y + 1]) for x, y in windows)
        seen = 0
        for x, wanted in zip(c, need, strict=True):
            seen += x != 0
            number = number and seen >= wanted
    chk.check(f'zero runs of all units modulo 3^{length} satisfy (a)', gap)
    chk.check(f'the bound is attained, at {attained} starts', attained > 0)
    chk.check(f'{len(windows)} windows contain a nonzero carry', window)
    chk.check('the count of nonzero carries satisfies (c)', number)


def check_sharp(chk: Checker, limit: int) -> None:
    """Check clause (b) for 1 <= p <= limit."""
    good = True
    for p in range(1, limit + 1):
        run = longest(p)
        length = p + run + 1
        c = carries(pow(4, -p, 3**length), length)
        good = good and c[p - 1] != 0 and c[p + run] != 0
        good = good and c[p : p + run] == [0] * run
    chk.check(f'the units 4^(-p) attain the bound for p <= {limit}', good)
    shown = [longest(p) for p in (5, 10, 20)]
    chk.check('the runs at p = 5, 10, 20 have length 16, 35, 73', shown == [16, 35, 73])


def is_low(r: int, n: int) -> bool:
    """Return whether |r| lies below a rational lower end of the cutoff."""
    # a/16 >= n^(4/5), so the test implies log_2 |r| <= theta n/2 - n^(4/5)
    a = 0
    while a**5 < n**4 * 16**5:
        a += 1
    return abs(r) ** 32 * 4**a <= 3 ** (16 * n)


def check_low(chk: Checker, runs: int) -> None:
    """Check clause (d) on seeded low frequencies."""
    rng = random.Random(20261224)
    good = True
    windows = tested = 0
    while tested < runs:
        n = rng.randint(60, 400)
        j = rng.randint(0, n // 4)
        r = 3**j * rng.randint(1, 3 ** max(1, n // 4 - j))
        if not is_low(r, n):
            continue
        tested += 1
        while r % 3 ** (j + 1) == 0:
            j += 1
        # the largest L with 4^L |q_j| < 1/2
        first = 4**j * (r // 3**j)
        length = 0
        while 2 * 4 ** (length + 1) * first < 2**n:
            length += 1
        modulus = 2**n
        inverse = pow(3, -1, modulus)
        big = [first]
        for _ in range(length):
            big.append(balanced(4 * big[-1] * inverse, modulus))
        delta = [(4 * big[p] - 3 * big[p + 1]) // modulus for p in range(length)]
        for x in range(1, length):
            y = x
            while not forced(x, y):
                y += 1
            if y < length:
                windows += 1
                good = good and any(delta[x : y + 1])
    chk.check(f'{windows} windows of {runs} seeded low frequencies satisfy (d)', good)


def reachable(length: int, budget: int) -> bool:
    """Return whether some unit has at most budget nonzero c_1..c_(length-1)."""
    # S_1 is 1 or -1, and the sign change u -> -u preserves the count
    stack = [(1, 1, 0)]
    while stack:
        p, value, used = stack.pop()
        if p == length:
            return True
        power = 3**p
        later = []
        for c in range(-3, 4):
            after = 4 * value + power * c
            if 2 * abs(after) >= 3 * power:
                continue
            if c == 0:
                later.append((p + 1, after, used))
            elif used < budget:
                stack.append((p + 1, after, used + 1))
        stack.extend(later)
    return False


def check_least(chk: Checker, limit: int, expected: dict[int, int]) -> None:
    """Find the least number of nonzero carries for every L through limit."""
    budget = 0
    first = {}
    good = True
    for length in range(2, limit + 1):
        while not reachable(length, budget):
            budget += 1
            first[budget] = length
        good = good and budget + 1 >= least_count(length)
    chk.check(f'the least numbers through L = {limit} satisfy (c)', good)
    chk.check(
        'the least number first rises at the lengths on the page', first == expected
    )
    print(f'  least number of nonzero carries: first length L at each value {first}')


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the gap principle.').parse_args()
    chk = Checker()
    chk.check('4.81 < 1/gamma', 4**100 * 3**481 > 4**481)
    chk.check('1/gamma < 4.82', 4**100 * 3**482 < 4**482)
    check_units(chk, 8 if args.quick else 11)
    check_sharp(chk, 80)
    check_low(chk, 100 if args.quick else 1000)
    table = {1: 3, 2: 10, 3: 19, 4: 39, 5: 50}
    limit = 30 if args.quick else 50
    check_least(chk, limit, {k: v for k, v in table.items() if v <= limit})
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
