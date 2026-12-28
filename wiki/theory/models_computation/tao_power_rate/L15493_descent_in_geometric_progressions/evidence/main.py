"""Check the character split and the floor test on geometric progressions.

Run from the repository root with uv run --no-sync python and this file.
The quick run reduces the conductor and orbit ranges. All tests use
integers, including comparisons of rational slopes.
"""

from collections import Counter

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def split(s, b):
    """Compare direct iteration with the two-block formula modulo 2^s."""
    length = (s + 1) // 2
    bits = s - length
    modulus = 1 << s
    tails = 1 << bits
    frequencies = Counter()
    words = set()
    tested = 0
    for x in range(modulus):
        if (x - b) % 2 == 0:
            continue
        y = x
        u = j = word = 0
        for i in range(length):
            if y % 2:
                word += 1 << i
                j += 1
                u += (1 << i) * pow(3, -j, modulus)
            y = step(y)
        c = -u - b
        if (x + u) % (1 << length):
            return False
        f = pow(c * 3**j, -1, tails)
        if ((x - b) * pow(c, -1, modulus) - 1 - (f * y << length)) % modulus:
            return False
        if x < 1 << length:
            frequencies[j, f] += 1
        for i in range(length, s):
            word += (y % 2) << i
            y = step(y)
        words.add(word)
        tested += 1
    return (
        len(words) == tested == modulus // 2
        and sum(frequencies.values()) == 1 << (length - 1)
        and max(frequencies.values()) <= 1 << (length - bits)
    )


def records(power, b, horizon):
    """Recover the added integer from the accumulated affine numerator."""
    x = power + b
    mult, offset = 1, 0
    low, date = 1, 0
    for t in range(horizon + 1):
        if mult << date <= low << t:
            low, date = mult, t
            whole, rem = divmod(power * mult, 1 << t)
            delta = x - whole
            if delta << t != rem + mult * b + offset:
                return False
            if 3 * offset > t << t or abs(delta) > abs(b) + t // 3 + 1:
                return False
        if x % 2:
            mult *= 3
            offset = 3 * offset + (1 << t)
        x = step(x)
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth, count, horizon = (8, 8, 12) if args.quick else (11, 24, 36)
    for s in range(4, depth + 1):
        for b in (0, 1, -2, 17):
            check.check(f'block split s={s}, b={b}', split(s, b))
    for q in (3, 5, 11, 13):
        for d in range(4, depth + 1):
            check.check(
                f'half period q={q}, d={d}',
                pow(q, 1 << (d - 3), 1 << d) == 1 + (1 << (d - 1)),
            )
        for r in (1, 3, 17):
            check.check(
                f'corrected floor at every slope record q={q}, r={r}',
                all(
                    records(r * q**n, b, horizon)
                    for n in range(1, count + 1)
                    for b in (-4, -1, 0, 1, 4)
                    if r * q**n + b > 0
                ),
            )
    # At date two from 3 the slope is 9/4, above the initial slope.
    check.check('nonrecord exceeds the bound', step(step(3)) - (3 * 9 // 4) == 2)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
