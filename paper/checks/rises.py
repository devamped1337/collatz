"""Verify the eleven progressions in the first-contact corollary.

Run python3 -I -B checks/rises.py from paper/. Uses integer arithmetic
throughout. The infinite tail and the density transfer are proved in the text.
"""

from __future__ import annotations

from fractions import Fraction

# Rise, inverse word from q, extra bits in the enumeration.
_CASES = (
    (1, '7421', 9),
    (2, '52222', 8),
    (3, '542214', 9),
    (4, '7331223', 10),
    (4, '5425114', 10),
    (5, '54231121', 10),
    (6, '733114112', 10),
    (7, '5423323112', 11),
    (8, '54212413312', 12),
    (9, '542122211214', 10),
    (10, '5421222132321', 12),
)


def _check(name: str, condition: bool) -> None:
    if not condition:
        raise ArithmeticError(name)


def _sites(a: int) -> list[int]:
    """Read the opening, the ten rises, and the last gap."""
    sites = [a]
    for g in (1, 1, 2, *([1] * 10), 7):
        x, rem = divmod(3 * sites[-1] + 1, 1 << g)
        _check('Specified odd step', not rem and x % 2 == 1)
        sites.append(x)
    return sites


def _cost(a: int, y: int, i: int, b: int, d: int, extra: int) -> Fraction:
    """Exclude shorter paths and bound the full sum at the last fixed trit."""
    n = d + i
    cutoff = b + (3**d).bit_length() - 1 + extra
    # All terms below are multiplied by this common denominator.
    scale = 15**n * 4 ** (cutoff + 2)
    powers = [3**j << b for j in range(n)]
    base = 3**i
    tails = [16 * 15**j for j in range(n)]

    def visit(v: int, j: int, total: int) -> int:
        if j == n:
            return scale >> (2 * total)
        if base << total < powers[j] or (base << total == powers[j] and v < a):
            raise ArithmeticError(f'Short path at depth {j}, value {v}')
        if not v % 3:
            return 0
        gap = 3 - v % 3
        remaining = n - j - 1
        weight = 0
        while total + gap + remaining <= cutoff:
            weight += visit(((v << gap) - 1) // 3, j + 1, total + gap)
            gap += 2
        # The first omitted gap and each later pair of bits cost 16/15
        # times the first weight. Each remaining gap costs at most 4/15.
        return weight + (tails[j] << (2 * (cutoff + 2 - total - gap + remaining)))

    return Fraction((9**d << (2 * b)) * visit(y, 0, 0), scale)


def main() -> None:
    """Construct each visitor and test the three excluded targets."""
    for k, word, extra in _CASES:
        seed = 2469735
        f = sum(map(int, word)) - k - 4
        _check('Slope', len(word) == k + 3 and f > 0)
        z = _sites(seed)[k + 3]
        for digit in word:
            z, rem = divmod((z << int(digit)) - 1, 3)
            _check('Integral inverse path', rem == 0)
        c = z - (seed << f)
        _check('Odd unit class', c > 0 and (c + 1) % 3 != 0)
        length = 1
        while 1 << (length + f) >= 3**length:
            length += 1
        d = length + 1
        modulus = 3**d
        offset = (-(seed << f) - c - 1) * pow(2, -22 - f, modulus) % modulus
        a = seed + (offset << 22)
        sites = _sites(a)
        u, p, q, y = sites[3], sites[k + 2], sites[k + 3], sites[13]
        t, h = (y - 21) // 64, 2 * u - 1
        _check('Two progressions', a % 3 != 0 and ((a << f) + c + 1) % modulus == 0)
        _check('Side conditions', (u - 1) % 6 == 0 and (y - 21) % 128 == 64)
        _check('Sizes', a <= min(u, (3 * u - 1) // 4, (y - 1) // 4, sites[-1]))
        x = ((((a << f) + c + 1) // 3**length) << length) - 1
        _check('Unit visitor', x % 6 == 5 and 0 < x < a)
        for g in (*([1] * length), *map(int, word[::-1])):
            before = x
            x, rem = divmod(3 * x + 1, 1 << g)
            _check('Forward path', not rem and x % 2 == 1)
        _check('Target q', x == q)
        if k == 4:
            _check(
                'Final parent',
                before == (64 * p + 21 if word[0] == '7' else 16 * p + 5),
            )
        targets = ((p, k + 2, k + 3), (t, 13, 20), (h, 3, 3))
        costs = [_cost(a, v, i, b, d, extra) for v, i, b in targets]
        bounds = [-(-price.numerator * 10**6 // price.denominator) for price in costs]
        _check('Union bound', sum(bounds) < 800000)
        print(k, word, f, c, length, *bounds, sum(bounds), flush=True)


if __name__ == '__main__':
    main()
