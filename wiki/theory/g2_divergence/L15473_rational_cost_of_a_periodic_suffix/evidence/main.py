"""Check finite periodic extensions of compressed parity words.

Run at the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/evidence/main.py
Exact integers, fractions and repository tools. Test all cuts and
compatible periods at 10 bits (7 with --quick). Both modes take a few
seconds or less. Tests cover finite identities only. They do not verify
the asymptotic cut criterion, its analytic input or any limiting rate.
"""

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def offset(word):
    value = 0
    for i, bit in enumerate(word):
        if bit:
            value = 3 * value + (1 << i)
    return value


def cost(word):
    """Return two to the power B at the end of the word."""
    return max((1 << i) * 3 ** sum(word[i:]) for i in range(len(word) + 1))


def extension(word, cut, p, first):
    prefix = word[:cut]
    block = word[cut : cut + p]
    y = Q(offset(block), (1 << p) - 3 ** sum(block))
    x = y
    for bit in reversed(prefix):
        x = (2 * x - 1) / 3 if bit else 2 * x

    k = sum(prefix)
    value = offset(prefix)
    bound = cost(prefix)
    require(3**k * x == 2**cut * y - value, ('inverse', word, cut, p))
    require(value <= cut * bound, ('upper', word, cut))
    if bound > 1 << cut:
        require(3 * value >= bound, ('lower', word, cut))

    denominator = x.denominator
    states = [x]
    for i, bit in enumerate(word):
        require(x.numerator % 2 == bit, ('parity', word, cut, p, i))
        if i == cut:
            require(x == y, ('entry', word, cut, p))
        if bit:
            x = (3 * x + 1) / 2
            if denominator % 3 == 0:
                denominator //= 3
        else:
            x /= 2
        require(x.denominator == denominator, ('reduction', word, cut, p, i))
        states.append(x)
        if i + 1 == cut + p:
            require(x == y, ('lap', word, cut, p))
    require(
        denominator == y.denominator and denominator % 3 != 0, ('tail', word, cut, p)
    )

    entry = next(i for i, z in enumerate(states) if z in states[i + 1 :])
    period = states.index(states[entry], entry + 1) - entry
    for d in range(1, len(word) - entry - period + 1):
        require(
            first[d] >= entry and (first[d] == entry) == (d % period == 0),
            ('actual entry', word, entry, period, d),
        )


def first_cuts(word):
    n = len(word)
    return {
        p: next(i for i in range(n - p + 1) if word[i : n - p] == word[i + p :])
        for p in range(1, n + 1)
    }


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 7 if args.quick else 10
    total = 0
    for word in product((0, 1), repeat=n):
        first = first_cuts(word)
        for cut in range(n):
            for p in range(1, n - cut + 1):
                if word[cut : n - p] == word[cut + p :]:
                    extension(word, cut, p, first)
                    total += 1
    check.check('all compatible cuts', total == (n - 1) * 2 ** (n + 1) + 2, str(total))

    for a in range(1, n + 1):
        block = (1,) * a + (0,) * a
        word = block * 2
        y = Q(3**a - 2**a, 4**a - 3**a)
        require(y == Q(offset(block), 4**a - 3**a), ('fixed point', a))
        require(y.numerator + y.denominator < 4**a, ('height', a))
        first = first_cuts(word)
        extension(word, 0, 2 * a, first)
        for p in range(1, a + 1):
            require(first[p] == 3 * a, ('first possible cut', a, p))
        check.check(f'prefix cost at {3 * a}', cost(word[: 3 * a]) == 4**a * 3**a)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
