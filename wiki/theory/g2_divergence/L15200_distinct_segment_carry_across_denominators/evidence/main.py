"""Build the cycles of the carry family and check the constants.

Run it from the repository root; the evidence page gives the command.
Either mode takes a few seconds. Exact integers and fractions only.
The default builds the cycles for k = 1 to 8 (periods 8 to 53760),
--quick for k = 1 to 6. For each k it checks the word, the closed
formula for the cell starts, the denominator and its bound, the
parities, distinctness and size of every state, and the lap count; it
checks the exact product identity of the carry for k <= 6 (k <= 4 with
--quick). Both modes check the binomial bound on lcm(1, ..., k) for
k <= 300, the rational certificates behind the constants, samples of
the proof's remarks on the count of small states for a fixed addend d
or -d, and cycles of the words of L13061 and of L725, which the page on
cited families reads as segments. The bound for every k >= 19 rests on
the proof.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, gcd, lcm, prod

from tools import Checker, evidence_parser

W0 = 'OOOOEEOE'
W1 = 'OOOOEEEO'
LAMBDA = Fraction(243, 256)
SHIFT = {0: Fraction(17, 16), 1: Fraction(21, 16)}


def cell_sequence(k: int) -> list[int]:
    """Return f of period J, or an empty list if two classes overlap."""
    period = k * lcm(*range(1, k + 1))
    f = [0] * period
    for ell in range(1, k + 1):
        for j in range(ell - 1, period, k * ell):
            if f[j]:
                return []
            f[j] = 1
    return f


def least_rotation_period(seq: str | list[int]) -> int:
    """Return the least p dividing len(seq) with seq invariant under p."""
    n = len(seq)
    for p in range(1, n + 1):
        if n % p == 0 and all(seq[i] == seq[(i + p) % n] for i in range(n)):
            return p
    return n


def cell_start(k: int, j: int) -> Fraction:
    """Return Y_j from the closed formula of the proof."""
    total = SHIFT[0] / (1 - LAMBDA)
    for ell in range(1, k + 1):
        g = k * ell
        back = (j - (ell - 1)) % g or g
        total += Fraction(1, 4) * LAMBDA ** (back - 1) / (1 - LAMBDA**g)
    return total


def product_tree(values: list[int]) -> int:
    """Return the product of a list of integers by pairwise merging."""
    if not values:
        return 1
    while len(values) > 1:
        pairs = [values[i] * values[i + 1] for i in range(0, len(values) - 1, 2)]
        if len(values) % 2:
            pairs.append(values[-1])
        values = pairs
    return values[0]


def check_cycle(checker: Checker, k: int, exact_carry: bool) -> None:
    """Build the cycle for one k and check every clause on it."""
    f = cell_sequence(k)
    period = k * lcm(*range(1, k + 1))
    checker.check(f'k={k}: classes disjoint', len(f) == period)
    if not f:
        return
    checker.check(f'k={k}: least period of f is J', least_rotation_period(f) == period)
    word = ''.join(W1 if b else W0 for b in f)
    n = len(word)
    checker.check(f'k={k}: word is primitive', least_rotation_period(word) == n)

    # The closed formula at cell 0, then the cell recursion around the lap.
    starts = [cell_start(k, 0)]
    for j in range(period):
        starts.append(LAMBDA * starts[-1] + SHIFT[f[j]])
    checker.check(f'k={k}: recursion closes', starts[-1] == starts[0])
    checker.check(
        f'k={k}: closed formula at sampled cell starts',
        all(
            cell_start(k, j) == starts[j]
            for j in range(0, period, max(1, period // 50))
        ),
    )
    x0 = starts[0] - 1
    d = x0.denominator
    big_l = lcm(*(2 ** (8 * k * ell) - 3 ** (5 * k * ell) for ell in range(1, k + 1)))
    checker.check(
        f'k={k}: d > 1 odd, prime to 3, divides L, below 2^(4k^2(k+1))',
        d > 1
        and d % 2 == 1
        and d % 3 != 0
        and big_l % d == 0
        and d < 2 ** (4 * k * k * (k + 1)),
    )

    # Follow T_d from the numerator for one lap.
    z = x0.numerator
    states = []
    parity_ok = True
    cells_ok = True
    for i in range(n):
        if i % 8 == 0 and Fraction(z, d) != starts[i // 8] - 1:
            cells_ok = False
        if (z % 2 == 1) != (word[i] == 'O'):
            parity_ok = False
        states.append(z)
        z = (3 * z + d) // 2 if z % 2 else z // 2
    odd = [s for s in states if s % 2]
    checker.check(f'k={k}: parities follow the word', parity_ok)
    checker.check(f'k={k}: cell starts match the recursion', cells_ok)
    checker.check(f'k={k}: lap returns', z == states[0])
    checker.check(f'k={k}: {n} distinct states', len(set(states)) == n == 8 * period)
    checker.check(f'k={k}: 5J odd states', len(odd) == 5 * period)
    checker.check(
        f'k={k}: states positive, prime to d, below 81(4k+17)d/13',
        all(
            s > 0 and gcd(s, d) == 1 and 13 * s < 81 * (4 * k + 17) * d for s in states
        ),
    )
    after_even = [i for i in range(n) if states[i - 1] % 2 == 0]
    checker.check(f'k={k}: a state follows an even state', bool(after_even))
    if exact_carry:
        # prod (1 + d/(3z)) = 2^N/3^K  iff  prod (3z + d) = 2^N prod z.
        lhs = product_tree([3 * s + d for s in odd])
        rhs = 2**n * product_tree(odd)
        checker.check(f'k={k}: lap carry is 2^N/3^K exactly', lhs == rhs)
    print(
        f'  k={k}: J={period}, N={n}, d has {d.bit_length()} bits '
        f'(bound {4 * k * k * (k + 1)}), max state/d < {max(states) // d + 1}'
    )


def exp_lower(x: Fraction, terms: int) -> Fraction:
    """Return a partial Taylor sum, a lower bound for exp(x) at x >= 0."""
    return sum((x**j / prod(range(1, j + 1)) for j in range(terms)), Fraction(0))


def check_constants(checker: Checker) -> None:
    """Check the binomial bound and the rational certificates."""
    ok = True
    for k in range(1, 301):
        m = lcm(*range(1, k + 1))
        c = comb(k, k // 2)
        if m % c or (k + 1) * c < 2**k or k * m < 2 ** (k - 1):
            ok = False
    checker.check('C(k,k//2) | lcm(1..k), C >= 2^k/(k+1), J >= 2^(k-1), k<=300', ok)
    u = Fraction(13, 243)
    checker.check(
        'ln(256/243) > 0.052 via u - u^2/2', u - u * u / 2 > Fraction(52, 1000)
    )
    log2_lower = sum((Fraction(1, j * 2**j) for j in range(1, 40)), Fraction(0))
    checker.check('ln 2 > 0.693', log2_lower > Fraction(693, 1000))
    checker.check('ln 2 < 0.7 via exp(0.7) > 2', exp_lower(Fraction(7, 10), 12) > 2)
    checker.check(
        'ln 0.052 > -2.96 via exp(2.96) > 1/0.052',
        exp_lower(Fraction(296, 100), 30) > Fraction(1000, 52),
    )
    checker.check('ln 131 < 5 via exp(5) > 131', exp_lower(Fraction(5), 30) > 131)
    checker.check('81(4k+17)/13 <= 131k for k >= 1', 81 * 21 <= 131 * 13)
    checker.check('1.41^3 > 2.8', Fraction(141, 100) ** 3 > Fraction(28, 10))
    checker.check(
        '2.8(k+1)(2k+1) >= k+5 for 1 <= k <= 10^4',
        all(28 * (k + 1) * (2 * k + 1) >= 10 * (k + 5) for k in range(1, 10**4 + 1)),
    )
    # 0.693(k-1) - 2.96 > 0.47(k+1) exactly from k = 19 on.
    gap = [693 * (k - 1) - 2960 - 470 * (k + 1) for k in range(1, 400)]
    checker.check(
        'final inequality holds from k = 19, fails at k = 18',
        gap[17] <= 0 < gap[18] and all(g > 0 for g in gap[18:]),
    )


def check_fixed_addend(checker: Checker, top: int) -> None:
    """Check the parity count and the k-step size bound for fixed d."""
    for d in (1, 5, 7, 9, 11, 25, 101):
        words_ok = size_ok = count_ok = True
        for k in range(1, top + 1):
            words = set()
            for start in range(1, 2**k + 1):
                z, word = start, 0
                for _ in range(k):
                    word = 2 * word + z % 2
                    z = (3 * z + d) // 2 if z % 2 else z // 2
                words.add(word)
                a = word.bit_count()
                # z <= 3^a + d((3/2)^a - 1), cleared of 2^a.
                if 2**a * z > 6**a + d * (3**a - 2**a):
                    size_ok = False
            exceptional = sum(5 * w.bit_count() > 3 * k for w in words)
            words_ok = words_ok and len(words) == 2**k
            count_ok = count_ok and exceptional**40 < 2 ** (39 * k)
        checker.check(f'd={d}: parity words biject, k<={top}', words_ok)
        checker.check(f'd={d}: k-step size bound, k<={top}', size_ok)
        checker.check(f'd={d}: E_k < 2^(39k/40), k<={top}', count_ok)
    for d in (1, 5, 7, 17):
        words_ok = size_ok = True
        for k in range(1, top + 1):
            words = set()
            for start in range(1, 2**k + 1):
                z, word, positive = start, 0, True
                for _ in range(k):
                    word = 2 * word + z % 2
                    z = (3 * z - d) // 2 if z % 2 else z // 2
                    positive = positive and z > 0
                words.add(word)
                if positive and z > 3 ** word.bit_count():
                    size_ok = False
            words_ok = words_ok and len(words) == 2**k
        checker.check(f'addend {-d}: parity words biject, k<={top}', words_ok)
        checker.check(f'addend {-d}: positive k-step image <= 3^a, k<={top}', size_ok)
    checker.check('5^40 < 2^55 3^24', 5**40 < 2**55 * 3**24)
    checker.check('3^24 < 2^39 and 3^40 < 2^79', 3**24 < 2**39 and 3**40 < 2**79)
    checker.check('(59/60)^40 > 1/2', 2 * 59**40 > 60**40)


def follow_word(letters: list[int]) -> tuple[int, list[int], bool]:
    """Follow the cycle of a list of divisions, one for each odd step.

    Return its reduced denominator q, the numerators of its lap under
    (3z+q)/2 and z/2, and whether the lap follows the word and returns.
    """
    # The start is the fixed point (3^K x + rho)/2^A = x.
    rho, twos = 0, 0
    for e in letters:
        rho = 3 * rho + 2**twos
        twos += e
    x0 = Fraction(rho, 2**twos - 3 ** len(letters))
    q = x0.denominator
    z, states, follows = x0.numerator, [], True
    for letter in ''.join('O' + 'E' * (e - 1) for e in letters):
        follows = follows and (z % 2 == 1) == (letter == 'O')
        states.append(z)
        z = (3 * z + q) // 2 if z % 2 else z // 2
    return q, states, follows and z == states[0]


def check_macro_family(checker: Checker, periods: tuple[int, int]) -> None:
    """Check the carry reading of a two-class cycle of L13061."""
    two, one = [1, 1, 2, 2], [1, 2, 2]
    macro_u = (two + one) * 17 + one * 7
    macro_v = (two + one) * 8 + one + two + (two + one) * 8 + one * 7
    for name, macro in (('U', macro_u), ('V', macro_v)):
        checker.check(
            f'L13061 {name}: 140 odd steps, 222 divisions',
            len(macro) == 140 and sum(macro) == 222,
        )
    count = 2 * periods[0] * periods[1]
    letters = []
    for i in range(count):
        marked = any(i % (2 * p) == j for j, p in enumerate(periods))
        letters += macro_v if marked else macro_u
    q, states, follows = follow_word(letters)
    checker.check(f'L13061 {periods}: lap follows the word', follows)
    checker.check(
        f'L13061 {periods}: {222 * count} distinct states, {140 * count} odd',
        len(set(states)) == len(states) == 222 * count
        and sum(s % 2 for s in states) == 140 * count,
    )
    checker.check(
        f'L13061 {periods}: states in (0, 5296q), q prime to 6',
        min(states) > 0 and max(states) < 5296 * q and gcd(q, 6) == 1,
    )
    u = Fraction(2**222, 3**140) - 1
    checker.check('ln(2^222/3^140) > 0.07', u - u * u / 2 > Fraction(7, 100))
    checker.check(
        '(3/2)^4 1046 < 5296 < 28*192, ln 28 < 4',
        81 * 1046 < 16 * 5296 and 5296 < 28 * 192 and exp_lower(Fraction(4), 30) > 28,
    )


def check_quadratic_family(checker: Checker, params: tuple[int, ...]) -> None:
    """Check the carry reading of the words of L725."""
    for m in params:
        blocks = 2 * m * (m + 1)
        b = [int((j // 2) % (m + 1 if j % 2 else m) == 0) for j in range(blocks)]
        letters = []
        for j in range(blocks):
            letters += [2, 1, 2 + b[(j + 1) % blocks] - b[j]]
        q, states, follows = follow_word(letters)
        odd = [s for s in states if s % 2]
        checker.check(f'L725 m={m}: lap follows the word', follows)
        checker.check(
            f'L725 m={m}: 10m(m+1) distinct states',
            len(set(states)) == len(states) == 10 * m * (m + 1),
        )
        checker.check(
            f'L725 m={m}: states in (0, 22q), H < 2^(10(2m+1))',
            min(states) > 0
            and max(states) < 22 * q
            and max(q, *states) < 2 ** (10 * (2 * m + 1)),
        )
        checker.check(
            f'L725 m={m}: lap carry is (32/27)^(2m(m+1)) exactly',
            product_tree([3 * s + q for s in odd]) * 27**blocks
            == 32**blocks * 3 ** len(odd) * product_tree(odd),
        )
    u = Fraction(5, 27)
    checker.check('ln(32/27) > 0.16 via u - u^2/2', u - u * u / 2 > Fraction(16, 100))
    checker.check(
        '0.32m(m+1) > 49(2m+1)^2/700 for 8 <= m <= 10^4',
        all(224 * m * (m + 1) > 49 * (2 * m + 1) ** 2 for m in range(8, 10**4 + 1)),
    )


def main() -> int:
    """Run the cycle checks and the constant checks."""
    args = evidence_parser('Check the carry family of T_d cycles.').parse_args()
    checker = Checker()
    top = 6 if args.quick else 8
    carry_top = 4 if args.quick else 6
    print(f'Cycles for k = 1 to {top}; exact carry products for k <= {carry_top}')
    for k in range(1, top + 1):
        check_cycle(checker, k, k <= carry_top)
    check_constants(checker)
    check_fixed_addend(checker, 8 if args.quick else 11)
    check_macro_family(checker, (3, 5))
    check_quadratic_family(checker, (8,) if args.quick else (8, 12))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
