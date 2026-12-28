"""Build exact and scheduled returns in L16075 with integer arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/evidence/main.py
Both modes take seconds or less with the standard library and tools.
Use --quick for one prefix and one schedule. The checks replay selected
segments, not the asymptotic assertions or the impossibility proof.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

MODULUS = 3600
PREFIX = '0101'
SUFFIX = '1100'
PAIRS = 24


def numerator(word: str, x: int) -> int:
    """Evaluate the word without dividing by two to its length."""
    for i, bit in enumerate(word):
        if bit == '1':
            x = 3 * x + 2**i
    return x


def aligned(pattern: int, limit: int, growing: bool) -> tuple[int, int]:
    """Find padding and an exponent passing the two-sided relative test."""
    counts = range(limit, 0, -1) if growing else range(1, limit + 1)
    for a in counts:
        power = 3 ** (a + PAIRS + PREFIX.count('1') + SUFFIX.count('1'))
        for exponent in (power.bit_length() - 1, power.bit_length()):
            if abs(power - 2**exponent) * 8 * (pattern + 1) <= 2**exponent:
                return a, exponent
    raise ArithmeticError('no aligned power in the sample')


def word_for(k: int, a: int) -> str:
    """Return to two modulo 25 by enumerating attainable pair outputs."""
    zeros = k - a - len(PREFIX + SUFFIX) - 2 * PAIRS
    if zeros < 1:
        raise ArithmeticError('no even run')
    front = PREFIX + '1' * a + '0' * zeros
    value = numerator(front, 2) * pow(2, -len(front), 25) % 25
    choices = {value: ''}
    for _ in range(PAIRS):
        choices = {
            numerator(pair, x) * pow(4, -1, 25) % 25: previous + pair
            for x, previous in choices.items()
            for pair in ('01', '10')
        }
    return next(
        front + pairs + SUFFIX
        for y, pairs in choices.items()
        if (numerator(SUFFIX, y) - 2 ** (len(SUFFIX) + 1)) % 25 == 0
    )


def representative(word: str, lower: int) -> int:
    """Solve the endpoint congruence at two, then the odd part at the start."""
    k = len(word)
    base = 2 ** (k + 4)
    value = ((2 << k) - numerator(word, 0)) * pow(3, -word.count('1'), base) % base
    value += base * ((2 - value) * pow(base, -1, 225) % 225)
    return lower + (value - lower) % (MODULUS << k)


def labels(x: int) -> list[int]:
    """Read six exact valuations at each of the three primes."""
    result = []
    for prime in (2, 3, 5):
        for y in (x, x + 1, x - 1, x + 3, 3 * x + 1, x + 2):
            if not y:
                raise ValueError(x)
            valuation = 0
            while y % prime == 0:
                valuation += 1
                y //= prime
            result.append(valuation)
    return result


def replay(
    check: Checker,
    pattern: int,
    scale: int,
    word: str,
    exponent: int,
    growing: bool,
    schedule: tuple[int, int, int] | None,
) -> None:
    """Step the literal orbit, recomputing hop boundaries at the actual sites."""
    k = len(word)
    x = representative(word, (2 * pattern + 1) << (scale - 1))
    name = f'p={pattern}, k={k}, growing={growing}, schedule={schedule}'
    check.check(
        f'interval {name}',
        scale >= k + 2
        and (4 * pattern + 1) << (scale - 2) <= x < (4 * pattern + 3) << (scale - 2),
    )
    y = x
    boundary = 0
    hops = 0
    for i, bit in enumerate(word):
        if schedule and i == boundary:
            a, b, _ = schedule
            boundary += ((y**a).bit_length() - 1) // b
            hops += 1
        if y % 2 != int(bit) or y < 2**16:
            raise ArithmeticError('wrong parity or low site')
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    if schedule:
        check.check(f'chain {name}', boundary == k and hops == schedule[2])
    shift = exponent - k
    check.check(f'ratio {name}', (y > 16 * x if growing else x > 16 * y) and y >= 2**16)
    check.check(
        f'residue {name}', x % MODULUS == y % MODULUS == 2 and labels(x) == labels(y)
    )
    check.check(f'digits {name}', x >> scale == y >> (scale + shift) == pattern)
    check.check(
        f'bits {name}',
        y.bit_length() - x.bit_length() == shift and set(word) == {'0', '1'},
    )


def scheduled(check: Checker, pattern: int, rate: tuple[int, int], hops: int) -> None:
    """Predict boundaries at the center and test a nearby integer return."""
    a, b = rate
    scale = 3072
    center = (2 * pattern + 1) << (scale - 1)
    first = ((center**a).bit_length() - 1) // b
    for growing in (False, True):
        padding, exponent = aligned(
            pattern, first - len(PREFIX + SUFFIX) - 2 * PAIRS - 1, growing
        )
        count = 1 if growing else hops
        value = numerator(PREFIX + '1' * padding, center)
        k = first
        for _ in range(1, count):
            k += ((value**a).bit_length() - 1 - a * k) // b
        word = word_for(k, padding)
        replay(check, pattern, scale, word, exponent, growing, (a, b, count))


def main() -> int:
    """Check exact lengths and chains with a fixed residue and varying prefixes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for pattern in [5] if args.quick else [1, 5, 7]:
        for k in (256, 257):
            for growing in (False, True):
                padding, exponent = aligned(
                    pattern, k - len(PREFIX + SUFFIX) - 2 * PAIRS - 1, growing
                )
                replay(
                    check,
                    pattern,
                    k + 20,
                    word_for(k, padding),
                    exponent,
                    growing,
                    None,
                )
        scheduled(check, pattern, (1, 2), 3)
        if not args.quick:
            scheduled(check, pattern, (2, 3), 3)
            scheduled(check, pattern, (1, 3), 1)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
