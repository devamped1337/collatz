"""Check odd paths, common differences, digit residues, and the exponent.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15880_repeated_differences_on_separate_odd_paths/evidence/main.py
Full mode reaches radius 256, record length 16, and terminal date 200
in the digit checks. Use --quick for 12, 8, and 16 respectively.
Both take a few seconds or less with integers, fractions, and the
repository evidence helpers. The finite words test the congruences
without a band. The asymptotic assertions need the proof.
"""

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def floor(i):
    """Compute floor(i log_2 3) exactly, including negative dates."""
    if i < 0:
        return -(3 ** (-i)).bit_length()
    return (3**i).bit_length() - 1


def marks(i):
    """Return the four marks in the fixed window."""
    return {
        -3: (4, 2, 2, 4),
        -2: (4, 2, 4, 4),
        -1: (2, 2, 4, 2),
        0: (1, 2, 4, 2),
    }.get(i, (4, 4, 4, 4))


def start(word, clocks):
    """Solve the terminal congruence by stepping backwards."""
    residue, modulus = word[-1], 8
    for i in reversed(range(len(clocks))):
        modulus <<= clocks[i]
        residue = ((residue << clocks[i]) - word[i]) * pow(3, -1, modulus) % modulus
    return residue


def window(k):
    """Iterate four odd sites directly and compare their lifts at every date."""
    clocks = [floor(i + 1) - floor(i) for i in range(-k, k)]
    modulus = 8 << sum(clocks)
    scale = 1 << (2 * k)
    m = modulus * scale << 20
    rows = [marks(i) for i in range(-k, k + 1)]
    lifts = []
    for j, offset in enumerate((-3, 1, 2)):
        residue = start([row[j] for row in rows], clocks)
        target = Fraction(4 * m * (scale + offset) << -floor(-k), 3**k * scale)
        lifts.append(residue + modulus * round((target - residue) / modulus))
    lifts.append(lifts[1] + lifts[2] - lifts[0])

    seen = set()
    for i in range(-k, k + 1):
        a, b, c, d = lifts
        if not (a < b < c < d and a - b - c + d == {-2: 2, -1: 2, 0: 1}.get(i, 0)):
            raise ArithmeticError((k, i, 'order or signed sum'))
        if i == 0 and not (
            a < 4 * m < b and max(4 * m - a, d - 4 * m) * scale < 28 * m
        ):
            raise ArithmeticError((k, i, 'split at zero'))
        next_lifts = []
        for j, y in enumerate(lifts):
            mark = rows[i + k][j]
            x, remainder = divmod(y, mark)
            if remainder or not x % 2 or not m < x < 4 * m or x in seen:
                raise ArithmeticError((k, i, j, 'odd site'))
            seen.add(x)
            if i < k:
                z = 3 * x + 1
                value = rows[i + k + 1][j] * (z // (z & -z))
                if value << clocks[i + k] != 3 * y + mark:
                    raise ArithmeticError((k, i, j, 'lift step'))
                next_lifts.append(value)
        lifts = next_lifts
    return len(seen)


def records(n, last):
    """Vary the ordinary words with date six as a common single change."""
    clocks = [floor(i + 1) - floor(i) for i in range(-4, n + 1)]
    modulus = 8 << sum(clocks)
    prefixes = list(zip(*(marks(i) for i in range(-4, 2)), strict=True))
    differences = set()
    count = 0
    for private in product((2, 4), repeat=n - 2):
        # Leave the single date six for the two different marks.
        left = private[:4] + (2,) + private[4:] + (last,)
        right = private[:4] + (4,) + private[4:] + (last,)
        if any(clocks[i + 6] == 1 and left[i : i + 2] == (4, 2) for i in range(n - 1)):
            continue
        count += 1
        for j in (0, 2):
            starts = []
            for col, suffix in ((j, left), (j + 1, right)):
                word = prefixes[col] + suffix
                y = start(word, clocks)
                starts.append(y)
                for a, f in zip(word[:-1], clocks, strict=True):
                    if y & -y != a:
                        raise ArithmeticError((n, col, 'wrong mark'))
                    y, remainder = divmod(3 * y + a, 1 << f)
                    if remainder:
                        raise ArithmeticError((n, col, 'nonintegral lift'))
                if y % 8 != last:
                    raise ArithmeticError((n, col, 'terminal residue'))
            differences.add((starts[1] - starts[0]) % modulus)
    # The fixed rows contribute 232/243 before the change at date six.
    digit = -(2 << (floor(6) - floor(-4))) * pow(3**11, -1, modulus)
    target = 232 * pow(243, -1, modulus) + digit
    return count, differences == {target % modulus}


def digits(t):
    """Check one-mark changes against the cleared terminal numerator."""
    total = floor(t) - floor(-4)
    modulus = 8 << total
    values = {}
    for i in range(2, t):
        shift = floor(i) - floor(-4)
        value = -(2 << shift) * pow(3 ** (i + 5), -1, modulus) % modulus
        values[i] = value
        change = 3 ** (t + 4) * value + (2 << shift) * 3 ** (t - i - 1)
        if change % modulus or modulus // gcd(modulus, value) != 4 << (total - shift):
            return False
        for j in range(max(2, i - 11), i):
            if (3 ** (i - j) * value - (values[j] << (floor(i) - floor(j)))) % modulus:
                return False
    return True


def logs(x):
    """Bound ln(x) by the odd series with a geometric remainder."""
    t = Fraction(x - 1, x + 1)
    low = 2 * sum(t**i / i for i in range(1, 33, 2))
    return low, low + 2 * t**33 / (33 * (1 - t**2))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for k in (5, 12) if args.quick else (5, 12, 32, 100, 256):
        check.check(f'distinct odd sites at radius {k}', window(k) == 4 * (2 * k + 1))
    cases = [(8, 4, 27), (8, 2, 27), (13, 4, 486), (16, 4, 2916), (16, 2, 1458)]
    for n, last, expected in cases[:2] if args.quick else cases:
        count, common = records(n, last)
        check.check(
            f'{count} private words, n={n}, terminal {last}',
            common and count == expected,
        )
    for t in (4, 7, 16) if args.quick else (4, 7, 16, 33, 200):
        check.check(f'digits through terminal date {t}', digits(t))
    l2, u2 = logs(2)
    l3, u3 = logs(3)
    a, b = l3 / u2, u3 / l2
    check.check(
        'exponent in (0.522248, 0.522249)',
        0 < a < b
        and b**2 < 3
        and Fraction('.522248') < 4 - a - 3 / a < 4 - b - 3 / b < Fraction('.522249'),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
