"""Check inverse blocks, offsets and the cut at a maximum by integer arithmetic.

Run from the repository root with uv run --no-sync python and this file.
Use --quick for words through length seven instead of ten.
Neither mode estimates an asymptotic rate.
"""

from itertools import pairwise, product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def offset(word):
    """Return the numerator at denominator two to the word length."""
    odd = total = 0
    for e in word:
        total = 2 * total + e * 3**odd
        odd += e
    return total


def heights(word, slope):
    """Numerators and denominators for 2^(8 a_i - slope i)."""
    num = [1]
    den = [1]
    for e in word:
        num.append(num[-1] << (8 - slope))
        den.append(den[-1] * 3 ** (8 * e))
    return num, den


def partition(word, b, slope):
    num, den = heights(word, slope)
    grid = [*range(0, len(word), b), len(word)]
    while len(grid) > 1:
        j = grid.pop()
        while grid and num[grid[-1]] * den[j] > num[j] * den[grid[-1]]:
            grid.pop()
        i = grid[-1] if grid else 0
        low = i if grid else j
        if num[j] * den[i] > num[i] * den[j] << (8 * b):
            return False
        if any(
            num[t] * den[low] << (8 * b) < num[low] * den[t] for t in range(i, j + 1)
        ):
            return False
        if not slope:
            segment = word[i:j]
            if 3 * offset(segment) > (j - i) * 3 ** sum(segment) << (2 * b):
                return False
        elif grid:
            d = (j - i) // 8
            if num[j] * den[j - d] > num[j - d] * den[j] << (16 * b):
                return False
    return True


def path(x, word, y):
    """Trace the common lift and compare the product and additive formulas."""
    states = [x]
    numerator = denominator = 1
    for e in reversed(word):
        v = states[-1]
        if v % 2 != e:
            return False
        if e:
            numerator *= 3 * v
            denominator *= 3 * v + 1
        states.append(step(v))
    n = len(word)
    if states[-1] != y or numerator * y * 2**n != denominator * x * 3 ** sum(word):
        return False

    forward = word[::-1]
    num, den = heights(forward, 1)
    t = 0
    for i in range(1, n + 1):
        if num[i] * den[t] > num[t] * den[i]:
            t = i
    for segment, before in ((forward[:t][::-1], True), (forward[t:], False)):
        a, b = heights(segment, 1)
        if any(u < v if before else u > v for u, v in zip(a, b, strict=True)):
            return False
    suffix = forward[t:]
    odds = sum(suffix)
    shift = sum(
        2**i * 3 ** (odds - sum(suffix[:i]) - 1) for i, e in enumerate(suffix) if e
    )
    return 2 ** len(suffix) * y == 3**odds * states[t] + shift


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for n in range(1, 8 if args.quick else 11):
        words = list(product(range(2), repeat=n))
        groups = {}
        valid = True
        for word in words:
            k = sum(word)
            m = 3**k
            u = offset(word)
            y = u * pow(2**n, -1, m) % m or m
            x, remainder = divmod(2**n * y - u, m)
            valid &= not remainder and x > 0 and path(x, word, y)
            groups.setdefault((k, y), []).append(u)
        check.check(f'Length {n} forward trajectories and both cut conditions', valid)
        check.check(
            f'Length {n} offset spacing at common lifts',
            all(
                all(b - a >= 3**k for a, b in pairwise(sorted(offsets)))
                for (k, _), offsets in groups.items()
            ),
        )
        for b, slope in product((1, 3, 4), (0, 1)):
            check.check(
                f'Length {n} grid spacing {b} and slope {slope}/8',
                all(partition(word, b, slope) for word in words),
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
