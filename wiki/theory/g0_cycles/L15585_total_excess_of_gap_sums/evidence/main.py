"""Check the integer bounds in Appendix A and finite examples of the excess proof.

Run uv run --no-sync python wiki/theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/main.py
from the repository root. Both modes use the complete logarithm certificate.
Quick mode shortens the cyclic word census. Only repository tools are needed.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import accumulate, combinations, product
from math import ceil, gcd, isqrt, lcm

from tools import Checker, evidence_parser


def logarithm(checker: Checker) -> None:
    """Certify both finite ranges in the logarithm estimate with integers."""
    multiple = 1
    for n in range(1, 601):
        multiple = lcm(multiple, n)
        if multiple << n > 7**n:
            raise ValueError(f'lcm bound failed at {n}')
    checker.check('lcm through 600', multiple == lcm(*range(1, 601)))
    checker.check(
        'multinomial base and ratio',
        432**101 * 2**500 <= 7**500 and 432 * 2**5 <= 7**5,
    )
    b = 10000
    minimum = b**17
    for j in range(2 * b, 4 * b):
        numerator = (
            (j + 1 - 2 * b) ** 6
            * max(abs(j - 3 * b), abs(j + 1 - 3 * b)) ** 7
            * (4 * b - j) ** 4
        )
        minimum = min(minimum, b**10 * j**7 - 500000 * numerator)
    checker.check('mesh bound on 20000 cells', minimum >= 0)
    checker.check(
        'lower bounds on both integration intervals',
        Q(3, 10) ** 6 * Q(8, 5) ** 4 * Q(1, 4) ** 7 > Q(1, 2**22)
        and Q(8, 5) ** 6 * Q(3, 5) ** 7 * Q(3, 10) ** 4 / Q(37, 10) ** 7 > Q(1, 2**22),
    )
    checker.check(
        'coefficient and decay margins',
        3**6 * 4**7 * 5**4 < 2**33
        and Q(7, 2) ** 10 / 500000 < Q(3, 5)
        and Q(3, 5) ** 2 < Q(1, 2),
    )


def check_word(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Use both orientations, with p times the height and 2p times the cut."""
    p, total = len(word), sum(word)
    prefix = list(accumulate(word + word, initial=0))
    g = gcd(p, total)
    heights = sorted(p * prefix[i] - i * total for i in range(p))
    marked = sum(
        prefix[i + lag] - prefix[i] != lag * total // p
        for lag in range(1, p)
        for i in range(p)
    )
    excess = marked - p * (p - g) // 2
    pairs = sum(
        1 + int((y - x) % p == 0) for x, y in combinations(heights, 2) if y - x >= p
    )
    if pairs != excess or heights[-1] - heights[0] > 8 * (p + excess):
        raise ValueError(f'pair count or width failed for {word}')
    trim = isqrt(max(p, excess))
    if 2 * trim >= p:
        return g, excess, 0
    cut = 2 * heights[trim] - g
    shifted = [2 * y - cut for y in heights]
    core = [y for y in shifted if 0 < y < 2 * p]
    if len(core) < p - 2 * trim:
        raise ValueError(f'core count failed for {word}')
    outside = 0
    for y in shifted:
        distance = min(2 * p, max(0, -y, y - 2 * p))
        if distance:
            outside += 1
            partners = sum(abs(y - z) >= 2 * p for z in core)
            if 2 * (partners + 2 * trim) < distance:
                raise ValueError(f'partner count failed for {word}')
    return g, excess, outside


def words(checker: Checker, limit: int) -> None:
    """Include ties, repeated words, and exterior dates at both ends."""
    cases = [
        check_word(word)
        for p in range(2, limit + 1)
        for word in product((1, 2, 3), repeat=p)
        if p < sum(word) < 2 * p
    ]
    checker.check(
        f'pair count and width on {len(cases)} words',
        any(g > 1 and excess > 0 for g, excess, _ in cases)
        and any(g == 1 and excess == 0 for g, excess, _ in cases),
    )
    exterior = sum(count for _, _, count in cases)
    checker.check(f'partners at {exterior} exterior dates', exterior > 0)


def translations(checker: Checker) -> None:
    """Check one reduced direction in each case and both signs in the last."""
    long, first, second, tau = 100, 4, 2, Q(1, 4)
    for h, a, error in ((37, 58, 0), (3, 5, 0), (3, 5, Q(1, 200)), (3, 5, Q(-1, 200))):
        slope = (a + error) / h if error else Q(a, h)
        phase = abs(error)
        budget = (first**2 + second * long) / tau
        initial = gcd(h, a) == 1 and phase <= Q(1, ceil(8 * first / tau))
        if h < 4 * second / tau and phase <= tau / long:
            valid = long * h <= 4 * budget
        else:
            large = h >= 4 * second / tau
            start = 1 if large else ceil(1 / phase)
            sign = 1 if large or error > 0 else -1
            other = start + (-sign * pow(a, -1, h) - start) % h
            count = (other * a + sign) // h
            valid = (
                h * count - a * other == sign
                and first * phase + second * abs(other * slope - count) <= tau
                and first * h + second * other <= 20 * budget
            )
        checker.check(f'translations at slope {slope}', initial and valid)


def determinant(columns: list[list[int]]) -> int:
    """Return a signed determinant by fraction-free elimination."""
    matrix = [row.copy() for row in columns]
    factor = previous = 1
    for j in range(len(matrix) - 1):
        k = next((i for i in range(j, len(matrix)) if matrix[i][j]), None)
        if k is None:
            return 0
        if k != j:
            matrix[j], matrix[k] = matrix[k], matrix[j]
            factor *= -1
        pivot = matrix[j][j]
        for row in matrix[j + 1 :]:
            for i in range(j + 1, len(row)):
                value = pivot * row[i] - row[j] * matrix[j][i]
                row[i], rem = divmod(value, previous)
                if rem:
                    raise ValueError('nonintegral elimination')
        previous = pivot
    return factor * matrix[-1][-1]


def column(m: int, i: int, j: int) -> list[int]:
    """Image of X^i Z^j in a lattice basis for the two components."""
    block, r = divmod(j, m)
    result = [0] * (5 * m)
    result[j] = 1
    result[4 * m + r] = ((-1) ** i * 2 ** (3 - block) - int(block == 3)) // 2
    return result


def pencil(checker: Checker, m: int) -> None:
    """Complete actual pencil columns, including a nonmonic specialization."""
    b = 2 * m
    basis = [column(m, 0, j) for j in range(2 * b)]
    basis.extend(column(m, 1, j) for j in range(3 * m, 4 * m))
    checker.check(f'image lattice at m={m}', abs(determinant(basis)) == 1)
    points = [(0, j) for j in range(b)] + [(1, j) for j in range(m)]
    for t in range(-2 * m, 2 * m + 1):
        columns = [
            [
                x - t * y
                for x, y in zip(column(m, i, j + b), column(m, i, j), strict=True)
            ]
            for i, j in points
        ]
        columns.extend(column(m, 0, j) for j in range(b))
        if abs(determinant(columns)) != abs(2 * (4 * t - 1)) ** m:
            raise ValueError(f'wrong completed determinant at {m=}, {t=}')
    checker.check(
        f'merged powers at m={m} and t=1/4',
        all(
            [
                4 * x - y
                for x, y in zip(column(m, 0, j + b), column(m, 0, j), strict=True)
            ]
            == [
                4 * x - y
                for x, y in zip(column(m, 1, j + b), column(m, 1, j), strict=True)
            ]
            for j in range(b)
        ),
    )


def main() -> int:
    """Replay the numerical input and the finite controls."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if args.quick:
        print('Quick mode takes words through length six instead of eight.')
    logarithm(checker)
    words(checker, 6 if args.quick else 8)
    translations(checker)
    for m in range(1, 4):
        pencil(checker, m)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
