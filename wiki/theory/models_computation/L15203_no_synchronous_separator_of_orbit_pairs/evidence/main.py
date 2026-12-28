"""Check the finite steps in the proof of L15203 with exact integers.

Run from the repository root with the repository Python environment. The
``--quick`` flag shortens the ranges. Of the eleven settings for Sections 3
and 4 it skips those whose exponent exceeds 5000.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from itertools import product
from math import gcd, prod
from random import Random

from tools import Checker, evidence_parser

Map = Callable[[int], int]


def valuation(n: int, p: int) -> int:
    """Return the exponent of the prime p in the nonzero integer n."""
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def prime_factors(n: int) -> dict[int, int]:
    """Return the prime factorization of n >= 1."""
    out: dict[int, int] = {}
    p = 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    return out


def order(c: int, m: int) -> int:
    """Return the multiplicative order of c modulo m >= 2."""
    x, t = c % m, 1
    while x != 1:
        x = x * c % m
        t += 1
    return t


def powers(c: int, m: int) -> set[int]:
    """Return the residues of the powers of c modulo m."""
    out: set[int] = set()
    x = 1 % m
    while x not in out:
        out.add(x)
        x = x * c % m
    return out


def level(a: int, c: int) -> int:
    """Return the exponent s of Lemma 1 for coprime a and c."""
    kappa = c ** order(c, 4 * a if a % 2 == 0 else a)
    return max(-(-valuation(kappa - 1, p) // e) for p, e in prime_factors(a).items())


def common_part(a: int, b: int) -> int:
    """Return the largest divisor of b built from the primes of a."""
    return prod(p ** valuation(b, p) for p in prime_factors(a))


def length(n: int, k: int) -> int:
    """Return the number of base-k digits of n >= 1."""
    if k == 2:
        return n.bit_length()
    count = 0
    while n:
        n //= k
        count += 1
    return count


def digits(n: int, k: int) -> list[int]:
    """Return the base-k digits of n >= 1, units digit first."""
    out = []
    while n:
        n, r = divmod(n, k)
        out.append(r)
    return out


def exponent(a: int, b: int, d: int, c: int, y: int, depth: int) -> int | None:
    """Return the least j with b_a a^depth | (a-d) c^j y + b, if any.

    The search lifts j from a^s to a^depth. Lemma 1 gives the order of c
    modulo a^n as a^(n-s) times its order modulo a^s.
    """
    part, s = common_part(a, b), level(a, c)
    if y % part or gcd(y // part, a) > 1:
        return None
    unit, target = (a - d) * (y // part), -(b // part)
    period = order(c, a**s)
    m = a**s
    j = next(
        (j for j in range(period) if (unit * pow(c, j, m) - target) % m == 0), None
    )
    if j is None:
        return None
    for n in range(s + 1, depth + 1):
        m = a**n
        j = next(
            i
            for i in range(j, j + a * period, period)
            if (unit * pow(c, i, m) - target) % m == 0
        )
        period *= a
    return j


def landing(a: int, b: int, d: int, c: int, y: int, j: int, steps: int) -> int:
    """Return the start x of Lemma 3 for given exponent and step count."""
    top, rest = divmod((a - d) * c**j * y + b, a**steps)
    if rest:
        raise ValueError('exponent does not solve the congruence')
    x, rest = divmod(d**steps * top - b, a - d)
    if rest:
        raise ValueError('start is not an integer')
    return x


def reaches(f: Map, x: int, target: int, floor: int, limit: int) -> bool:
    """Test that (x, target) is an orbit pair above floor by iterating f."""
    for _ in range(limit):
        if x <= floor:
            return False
        x = f(x)
        if x == target:
            return True
    return False


def shortcut(a: int, b: int) -> Map:
    """Return the map n/2 on even n and (a n + b)/2 on odd n."""
    return lambda n: n >> 1 if n % 2 == 0 else (a * n + b) >> 1


def base_three(n: int) -> int:
    """Return n/3, (5n+1)/3 or (n+1)/3 according to n modulo 3."""
    return (n // 3, (5 * n + 1) // 3, (n + 1) // 3)[n % 3]


def quarter(n: int) -> int:
    """Return n/4 on 4Z, (7n+1)/2 on odd n and n+1 on 2+4Z."""
    if n % 2:
        return (7 * n + 1) // 2
    return n // 4 if n % 4 == 0 else n + 1


def two_step(n: int) -> int:
    """Return 3n+1 on odd n and n/2 on even n."""
    return 3 * n + 1 if n % 2 else n // 2


# name, map, (a, b, d, c), (k, q, v) with k^q = c^v, threshold, first target
FAMILY: tuple[tuple[str, Map, tuple[int, ...], tuple[int, ...], int, int], ...] = (
    ('3x+1', shortcut(3, 1), (3, 1, 2, 2), (2, 1, 1), 1, 2),
    ('3x+1 in base 8', shortcut(3, 1), (3, 1, 2, 2), (8, 1, 3), 1, 2),
    ('3x-1', shortcut(3, -1), (3, -1, 2, 2), (2, 1, 1), 1, 2),
    ('3x+5', shortcut(3, 5), (3, 5, 2, 2), (2, 1, 1), 5, 7),
    ('3x+9', shortcut(3, 9), (3, 9, 2, 2), (2, 1, 1), 2, 9),
    ('5x+1', shortcut(5, 1), (5, 1, 2, 2), (2, 1, 1), 10, 11),
    ('7x+1', shortcut(7, 1), (7, 1, 2, 2), (4, 1, 2), 3, 4),
    ('15x-7', shortcut(15, -7), (15, -7, 2, 2), (2, 1, 1), 1, 2),
    ('3n+1 and n/2 as two steps', two_step, (3, 1, 2, 2), (2, 1, 1), 4, 5),
    ('modulus three', base_three, (5, 1, 3, 3), (3, 1, 1), 1, 2),
    ('descent by four, base 8', quarter, (7, 1, 2, 4), (8, 2, 3), 0, 1),
)


def check_subgroups(checker: Checker, bound: int) -> None:
    """Test Lemma 1 by listing the powers of c modulo a^N."""
    ok, cases = True, 0
    for a in range(2, 31):
        for c in range(2, 24):
            if gcd(a, c) > 1:
                continue
            s = level(a, c)
            for n in range(s, s + 3):
                if a**n > bound:
                    break
                group = powers(c, a**n)
                ok = ok and all(u in group for u in range(1, a**n, a**s))
                cases += 1
    checker.check(f'classes near one are powers of c ({cases} cases)', ok and cases > 0)
    # the exponent s matters: 4 is one modulo 3 and is no power of 10 modulo 9
    checker.check('level is two for (3, 10)', level(3, 10) == 2)
    checker.check('level one would fail for (3, 10)', 4 not in powers(10, 9))


def check_domain(checker: Checker, bound: int) -> None:
    """Compare the finite test for Y with its definition at high levels."""
    ok = True
    # an even slope with a common factor and descents by other powers
    extra = {(4, 2, 3, 3), (3, 1, 2, 4), (6, 4, 5, 25), (15, 75, 2, 2)}
    for a, b, d, c in sorted({row[2] for row in FAMILY} | extra):
        s, part = level(a, c), common_part(a, b)
        modulus = part * a**s
        n = s + max(valuation(part, p) for p in prime_factors(a))
        while a ** (n + 1) <= bound:
            n += 1
        group = powers(c, a**n)
        low = [
            any(
                ((a - d) * pow(c, j, modulus) * y + b) % modulus == 0
                for j in range(modulus)
            )
            for y in range(1, modulus + 1)
        ]
        high = [
            any(((a - d) * g * y + b) % a**n == 0 for g in group)
            for y in range(1, modulus + 1)
        ]
        ok = ok and low == high and any(low)
        if a == 3:
            v = valuation(b, 3)
            named = [
                y % 3**v == 0 and y // 3**v % 3 != 0 for y in range(1, modulus + 1)
            ]
            ok = ok and (c != 2 or low == named)
    checker.check('finite test for Y agrees with the definition', ok)


def in_domain(n: int, a: int, b: int, d: int, c: int) -> bool:
    """Test membership in Y by the finite criterion."""
    modulus = common_part(a, b) * a ** level(a, c)
    return any(((a - d) * g * n + b) % modulus == 0 for g in powers(c, modulus))


def check_landing(checker: Checker, limit: int) -> None:
    """Build the start of Lemma 3 and the forced pairs of a one-step chain."""
    for name, f, (a, b, d, c), (k, q, v), floor, y in FAMILY:
        ok = k**q == c**v and y > floor and in_domain(y, a, b, d, c)
        steps = 1
        while a**steps < 2 * c**v * y * d**steps:
            steps += 1
        s = level(a, c)
        j = exponent(a, b, d, c, y, s + steps)
        if j is None:
            checker.check(f'{name}: landing', False)
            continue
        while not (
            c ** max(j - v, 0) > 2 * abs(b)
            and d**steps * c**j * y > (abs(b) + max(floor, y)) * a**steps
        ):
            j += order(c, a ** (s + steps))
        if j > limit:
            print(f'  {name}: exponent {j} left to the full run')
            continue
        x = landing(a, b, d, c, y, j, steps)
        # the branch path, its growth, and membership of every point in Y
        n = x
        for _ in range(steps):
            image, rest = divmod(a * n + b, d)
            ok = ok and rest == 0 and image > n and in_domain(n, a, b, d, c)
            ok = ok and reaches(f, n, image, floor, 2)
            n = image
        ok = ok and n == c**j * y and x > max(floor, y) and x < c ** (j - v)
        # the forced pairs as orbit pairs above the threshold, by iteration
        base = c**v
        w = base ** length(x, base) * y
        first = base ** length(y, base) * y
        ok = ok and x < w and reaches(f, x, w, floor, 2 * steps + 2 * j)
        ok = ok and reaches(f, w, y, floor, 2 * j + 2)
        ok = ok and reaches(f, first, y, floor, 2 * length(first, 2))
        checker.check(f'{name}: landing and forced pairs, exponent {j}', ok)


def run(
    table: list[list[int]], pairs: Iterator[tuple[int, int]], k: int, q: int = 0
) -> int:
    """Run a transition table on columns; digit k stands for the marker."""
    for left, right in pairs:
        q = table[q][left * (k + 1) + right]
    return q


def columns(x: int, y: int, k: int, pad: int) -> Iterator[tuple[int, int]]:
    """Return the aligned columns of x and y, units digits first."""
    left, right = digits(x, k), digits(y, k)
    width = max(len(left), len(right))
    left += [pad] * (width - len(left))
    right += [pad] * (width - len(right))
    return zip(left, right, strict=True)


def check_transfer(checker: Checker, trials: int) -> None:
    """Test the block identity behind the transfer on random automata."""
    rng = Random(99104)
    ok, equal, differ = True, 0, 0
    for _ in range(trials):
        k, q, states = rng.choice((2, 3, 4)), rng.choice((1, 2, 3)), rng.randint(1, 4)
        pad = rng.choice((0, k))
        table = [
            [rng.randrange(states) for _ in range((k + 1) ** 2)] for _ in range(states)
        ]
        base = k**q
        labels = {}
        for z in rng.sample(range(1, k**6), 10):
            width = q * length(z, base)
            low = digits(z, k)
            low += [pad] * (width - len(low))
            labels[z] = run(table, ((0, digit) for digit in low), k)
        u = rng.randrange(1, k**5)
        ends = {
            z: run(table, columns(base ** length(z, base) * u, z, k, pad), k)
            for z in labels
        }
        for z, label in labels.items():
            tail = run(table, ((digit, pad) for digit in digits(u, k)), k, label)
            ok = ok and tail == ends[z]
            for t in labels:
                equal += labels[t] == label and t < z
                differ += ends[t] != ends[z]
    checker.check('the end state depends only on the label and the top', ok)
    checker.check(
        'random automata give equal labels and unequal ends', equal > 0 < differ
    )


def end_state(table: tuple[int, ...], x: int, y: int) -> int:
    """Return the end state of a two-state table on zero-padded binary words.

    The automaton is complete and deterministic, so every column acts on the
    states {0, 1} as a constant map, the identity or the swap. The last
    constant column fixes the state, and the later swaps are counted.
    """
    width = max(x.bit_length(), y.bit_length())
    full = (1 << width) - 1
    letters = (full & ~(x | y), x & ~y, y & ~x, x & y)
    constant = swap = 0
    for i, word in enumerate(letters):
        images = table[2 * i : 2 * i + 2]
        if images[0] == images[1]:
            constant |= word
        elif images == (1, 0):
            swap |= word
    start = 0
    top = constant.bit_length()
    if top:
        i = next(i for i, word in enumerate(letters) if word >> (top - 1) & 1)
        start = table[2 * i]
    return (start + (swap >> top).bit_count()) % 2


def forced_verdicts(chain: list[int]) -> tuple[list[tuple[int, int]], ...]:
    """Return the orbit pairs and the reversed pairs of the proof."""
    widths = [1 << y.bit_length() for y in chain]
    last = len(chain)
    kept = [
        (widths[i] * chain[m - 1], chain[i]) for m in range(1, last) for i in range(m)
    ]
    reverse = [(widths[m] * chain[m - 1], chain[m]) for m in range(1, last)]
    return kept, reverse


def survivors(chain: list[int]) -> int:
    """Count two-state tables that keep the orbit pairs and refuse all reverses.

    The tables are the 256 complete deterministic ones.
    """
    kept, reverse = forced_verdicts(chain)
    count = 0
    for table in product(range(2), repeat=8):
        wanted = {end_state(table, *pair) for pair in kept}
        refused = {end_state(table, *pair) for pair in reverse}
        # an accepting set works exactly when these state sets are disjoint
        count += not wanted & refused
    return count


def short_chain(a: int, b: int, y: int, members: int) -> list[tuple[int, int, int]]:
    """Return successive economical landings (start, steps, exponent) for d = c = 2."""
    out = []
    for _ in range(members):
        best = None
        for steps in range(1, 40):
            if best and a**steps > 4 * best[2]:
                break
            j = exponent(a, b, 2, 2, y, level(a, 2) + steps)
            if j is None or (best and j >= best[2]) or j > 10**7:
                continue
            x = landing(a, b, 2, 2, y, j, steps)
            if x > y and x.bit_length() <= j:
                best = (x, steps, j)
        if best is None:
            raise ValueError('no landing in range')
        out.append(best)
        y = best[0]
    return out


def check_two_states(checker: Checker) -> None:
    """Refute every complete deterministic two-state automaton by a short chain."""
    rng = Random(2)
    ok = True
    for _ in range(300):
        table = tuple(rng.randrange(2) for _ in range(8))
        x, y = rng.randrange(1, 4096), rng.randrange(1, 4096)
        slow = 0
        for left, right in columns(x, y, 2, 0):
            slow = table[2 * (left + 2 * right) + slow]
        ok = ok and slow == end_state(table, x, y)
    checker.check('fast two-state evaluation agrees with stepping', ok)
    for name, a, b in (('5x+1', 5, 1), ('7x+1', 7, 1)):
        steps = short_chain(a, b, 2, 2)
        chain = [2] + [x for x, _, _ in steps]
        f, ok = shortcut(a, b), True
        for y, (x, count, j) in zip(chain, steps, strict=False):
            n = x
            for _ in range(count):
                ok = ok and n % 2 == 1 and n > 1
                n = f(n)
            # the halvings from 2^j y stop at multiples of y >= 2
            ok = ok and n == y << j and x.bit_length() <= j
        checker.check(
            f'{name}: chain of bit lengths {[y.bit_length() for y in chain]}', ok
        )
        checker.check(
            f'{name}: no complete two-state DFA separates the forced pairs',
            survivors(chain) == 0,
        )
        checker.check(
            f'{name}: two members leave a two-state separator',
            survivors(chain[:2]) > 0,
        )
    # for 3x+1 the members 2 and 227 suffice: they force (8, 2) and forbid (512, 227)
    f = shortcut(3, 1)
    ok = reaches(f, 227, 512, 1, 2) and reaches(f, 8, 2, 1, 2)
    kept, reverse = forced_verdicts([2, 227])
    checker.check(
        '3x+1: forced pairs of 2 and 227',
        ok and (kept, reverse) == ([(8, 2)], [(512, 227)]),
    )
    checker.check(
        '3x+1: 2 and 227 refute every complete two-state DFA',
        survivors([2, 227]) == 0,
    )


def check_high_threshold(checker: Checker) -> None:
    """Build forced pairs above the listed cycles of 3x-1 and 5x+1."""
    cycles = {
        (3, -1): ((1,), (5, 7, 10), (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
        (5, 1): (
            (1, 3, 8, 4, 2),
            (13, 33, 83, 208, 104, 52, 26),
            (17, 43, 108, 54, 27, 68, 34),
        ),
    }
    for (a, b), listed in cycles.items():
        f = shortcut(a, b)
        ok = all(
            f(x) == y for word in listed for x, y in zip(word, word[1:] + word[:1])
        )
        floor = max(map(max, listed))
        best = None
        for y in range(floor + 1, floor + 60):
            if not in_domain(y, a, b, 2, 2):
                continue
            for steps in range(1, 20):
                if a**steps < 2 * y * 2**steps:
                    continue
                j = exponent(a, b, 2, 2, y, level(a, 2) + steps)
                if j is not None and (best is None or j < best[0]):
                    best = (j, y, steps)
        if best is None:
            checker.check(f'{a}x{b:+d}: landing above {floor}', False)
            continue
        j, y, steps = best
        x = landing(a, b, 2, 2, y, j, steps)
        n = x
        for _ in range(steps):
            ok = ok and n % 2 == 1 and n > floor
            n = f(n)
        ok = ok and n == y << j and y > floor and y < x and x.bit_length() <= j
        checker.check(f'{a}x{b:+d}: forced pairs above {floor}, exponent {j}', ok)


# (a, b, d, c) and threshold for maps whose slope shares a prime with c
SHARED: tuple[tuple[tuple[int, ...], int], ...] = (
    ((4, 1, 3, 2), 0),
    ((4, -1, 3, 2), 9),
    ((3, 1, 2, 6), 0),
    ((4, -1, 3, 6), 1),
    ((6, -7, 5, 3), 7),
    ((10, 3, 7, 4), 20),
)


def climbing(c: int, floor: int) -> Map:
    """Return the first map of Section 8 for the descent c and the threshold."""

    def step(n: int) -> int:
        """Divide by c above the threshold, else go to the next non-multiple."""
        if n % c == 0 and n // c > floor:
            return n // c
        return n + 1 if (n + 1) % c else n + 2

    return step


def step_multiples(state: str, left: int, right: int) -> str:
    """Advance the comparison of the first example by one column."""
    if state == 'start':
        if (left == 0) != (right == 0):
            return 'yes' if left == 0 else 'no'
        state = 'multiple=' if left == 0 else 'other='
    if state in ('yes', 'no') or left == right:
        return state
    return state[:-1] + ('>' if left > right else '<')


def step_ones(state: str, left: int, right: int) -> str:
    """Advance the comparison of the second example by one column."""
    if state == 'ones':
        return {(1, 1): 'ones', (0, 0): 'even=', (1, 0): 'yes', (0, 1): 'no'}[
            left, right
        ]
    if state in ('yes', 'no') or left == right:
        return state
    return state[:-1] + ('>' if left > right else '<')


def check_shared_prime(checker: Checker, edges: int) -> None:
    """Test the assumptions, the automaton and the steps of the first example."""
    ok_map = ok_order = ok_steps = True
    for (a, b, d, c), floor in SHARED:
        f = climbing(c, floor)

        def key(n: int, c: int = c) -> tuple[bool, int]:
            """Return the key whose larger value comes first in the order."""
            return n % c == 0, n if n % c == 0 else -n

        # every assumption except coprimality of a and c
        ok_map = ok_map and a > d and gcd(a, d) == 1 and gcd(a, c) > 1
        ok_map = ok_map and any(b % p for p in prime_factors(gcd(a, c)))
        ok_map = ok_map and all(f(c * y) == y for y in range(floor + 1, edges))
        for n in range(floor + 1, floor + 200):
            image, rest = divmod(a * n + b, d)
            if rest == 0:
                ok_map = ok_map and reaches(f, n, image, floor, 2 * image)
        for x, y in product(range(1, 130), repeat=2):
            state = 'start'
            for left, right in columns(x, y, c, 0):
                state = step_multiples(state, left, right)
            accepted = state in ('yes', 'multiple>', 'other<')
            ok_order = ok_order and accepted == (key(x) > key(y))
        ok_steps = ok_steps and all(key(n) > key(f(n)) for n in range(1, edges))
    checker.check('slope sharing a prime with c: all other assumptions hold', ok_map)
    checker.check('slope sharing a prime with c: the order is automatic', ok_order)
    checker.check('slope sharing a prime with c: the order has the steps', ok_steps)
    # the image 6 of 4 under (4n+2)/3 is even, and the climb skips it
    checker.check(
        'a shared prime that divides b breaks the branch of this map',
        not reaches(climbing(2, 0), 4, 6, 0, 100),
    )


# (a, b, d, c) with b = 0 and threshold for the fourth example of Section 8
HOMOGENEOUS: tuple[tuple[tuple[int, ...], int], ...] = (
    ((5, 0, 3, 2), 0),
    ((5, 0, 3, 2), 100),
    ((4, 0, 3, 5), 7),
    ((7, 0, 2, 3), 40),
    ((9, 0, 4, 5), 0),
    ((11, 0, 5, 6), 20),
)


def homogeneous(a: int, d: int, c: int, floor: int) -> Map:
    """Return the fourth map of Section 8 for the branch a n / d."""

    def step(n: int) -> int:
        """Follow the branch, else lower the exponent of c, else climb."""
        if n % d == 0:
            return a * n // d
        if n % c == 0:
            unit, count = n // c, 0
            while unit % a == 0:
                unit //= a
                count += 1
            for r in range(count, -1, -1):
                image = unit * d**r * a ** (count - r)
                if image > floor:
                    return image
        n += 1
        while n % c == 0 or n % d == 0:
            n += 1
        return n

    return step


def step_zeros(state: str, left: int, right: int) -> str:
    """Advance the comparison of the fourth example by one column."""
    if state == 'zeros':
        if left == right == 0:
            return state
        if left == 0 or right == 0:
            return 'yes' if left == 0 else 'no'
        state = 'equal='
    if state in ('yes', 'no') or left == right:
        return state
    return state[:-1] + ('>' if left > right else '<')


def check_homogeneous(checker: Checker, edges: int) -> None:
    """Test the assumptions, the automaton and the steps of the fourth example."""

    def key(n: int, c: int) -> tuple[int, int]:
        """Return the key whose larger value comes first in the order."""
        return next(i for i in range(n) if n % c ** (i + 1)), -n

    ok_map = ok_order = ok_steps = True
    for (a, b, d, c), floor in HOMOGENEOUS:
        f = homogeneous(a, d, c, floor)
        # every assumption except that b is nonzero
        ok_map = ok_map and a > d and b == 0 and gcd(a, c * d) == gcd(c, d) == 1
        for n in range(floor + 1, floor + edges // 5):
            ok_map = ok_map and reaches(f, c * n, n, floor, 2 * n.bit_length() + 1)
            if n % d == 0:
                ok_map = ok_map and reaches(f, n, a * n // d, floor, 1)
        for x, y in product(range(1, 130), repeat=2):
            state = 'zeros'
            for left, right in columns(x, y, c, 0):
                state = step_zeros(state, left, right)
            ok_order = ok_order and (state in ('yes', 'equal<')) == (
                key(x, c) > key(y, c)
            )
        ok_steps = ok_steps and all(key(n, c) > key(f(n), c) for n in range(1, edges))
    checker.check('branch with b = 0: all other assumptions hold', ok_map)
    checker.check('branch with b = 0: the order is automatic', ok_order)
    checker.check('branch with b = 0: the order has the steps', ok_steps)
    # (5n+1)/3 takes 1 to 2, which raises the exponent of 2
    checker.check('the order misses a step of (5n+1)/3', not key(1, 2) > key(2, 2))
    # with c = d = 2 the first rule takes every even number to 3n/2
    checker.check(
        'a common prime of c and d breaks the descent of this map',
        not reaches(homogeneous(3, 2, 2, 0), 2, 1, 0, 100),
    )


def check_examples(checker: Checker, edges: int) -> None:
    """Test the second and third examples and the edges their orders contain."""

    def ones(x: int) -> tuple[int, int]:
        """Return the key of the second example."""
        return valuation(x + 1, 2), x

    def no_descent(n: int) -> int:
        """Return (3n+1)/2 for odd n and n - 2 for even n > 2."""
        return (3 * n + 1) // 2 if n % 2 else n - 2

    ok = True
    for x, y in product(range(1, 200), repeat=2):
        state = 'ones'
        for left, right in columns(x, y, 2, 0):
            state = step_ones(state, left, right)
        ok = ok and (state in ('yes', 'even>')) == (ones(x) > ones(y))
    ok = ok and all(ones(n) > ones(no_descent(n)) for n in range(1, edges) if n != 2)
    checker.check('no descent: an automatic order', ok)
    ok = True
    for c, y in product(range(2, 9), range(3, 40, 2)):
        n = c * y
        while n != 2:
            n = no_descent(n)
            ok = ok and n != y
    checker.check('no descent: c y misses y for odd y', ok)
    checker.check(
        'no expansion: numerical order', all(n > (n + 1) // 2 for n in range(2, edges))
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(
        'Check the finite steps in the proof of L15203.'
    ).parse_args()
    checker = Checker()
    check_subgroups(checker, 20_000 if args.quick else 200_000)
    check_domain(checker, 2_000 if args.quick else 40_000)
    check_landing(checker, 5_000 if args.quick else 40_000)
    check_transfer(checker, 60 if args.quick else 600)
    check_two_states(checker)
    check_high_threshold(checker)
    check_shared_prime(checker, 5_000 if args.quick else 100_000)
    check_examples(checker, 5_000 if args.quick else 200_000)
    check_homogeneous(checker, 5_000 if args.quick else 100_000)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
