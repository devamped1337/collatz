"""Check the pole bounds, record factorizations and integer cuts of L15380.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/main.py
from the repository root. Both modes use integers, fractions and tools.
Allow a few seconds for the two pole certificates, gap sums through 11
and odd starts below 4096. The passage to integer poles and the limiting
estimates require the analytic proof.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser, syr_step


def logarithm(x: int) -> tuple[Fraction, Fraction]:
    """Enclose ln(x) with 24 terms and a geometric tail."""
    r = Fraction(x - 1, x + 1)
    lo = sum(2 * r**i / i for i in range(1, 49, 2))
    return lo, lo + 2 * r**49 / (49 * (1 - r**2))


def check_poles(checker: Checker) -> None:
    """Bound the phase, contour remainder and admissible strip separately."""
    l0, l1 = logarithm(2)
    h0, h1 = logarithm(3)
    lo = Fraction('1.5849625007')
    hi = Fraction('1.5849625008')
    ell = Fraction('.694')
    h = Fraction('1.099')
    mu = Fraction('.287')
    checker.check(
        'logarithm and drift bounds',
        lo < h0 / l1 < h1 / l0 < hi < Fraction('1.585')
        and l1 < ell
        and h1 < h
        and 2 * l0 - h1 > mu,
    )

    # On |Re z| <= .01 use exp(x) <= 1/(1-x) for the two positive exponents.
    second = 2 * ell**2 / (1 - ell / 100) + h**2 / (1 - h / 100)
    checker.check('second derivative on both disks', second < Fraction('2.3'))
    for j, k, phase, depth, radius in (
        (53, 84, '.019', '.17', '.009'),
        (306, 485, '.00928', '.19', '.0018'),
    ):
        beta = Fraction(phase)
        d = Fraction(depth)
        r = Fraction(radius)
        error = max(abs(j * lo - k), abs(j * hi - k))
        checker.check(
            f'nearest integer and phase at {j}',
            error < Fraction(1, 2) and Fraction(44, 7) * error < beta,
        )
        checker.check(
            f'linear dominance at {j}',
            0 < r < Fraction('.01')
            and (ell * beta / mu) ** 2 + Fraction('1.15') * r**2 < mu * r,
        )
        gap = (1 - d) / Fraction('1.585') - Fraction(1, 2)
        checker.check(f'strip at d={depth}', gap > 0 and 2 * gap**2 > ell * d * r)


def check_records(checker: Checker, limit: int) -> None:
    """Compare coefficients of noncommuting words before evaluating operators."""
    surviving = {()}
    positive = set()
    reversed_negative = set()
    cylinders = set()
    for total in range(1, limit + 1):
        for mask in range(1 << (total - 1)):
            cuts = [i for i in range(1, total) if mask & (1 << (i - 1))]
            cuts.append(total)
            word = tuple(b - a for a, b in zip([0, *cuts[:-1]], cuts))
            signs = [2**b > 3**i for i, b in enumerate(cuts, 1)]
            if not any(signs):
                surviving.add(word)
            if not any(signs[:-1]) and signs[-1]:
                positive.add(word)
            if all(signs[:-1]) and not signs[-1]:
                reversed_negative.add(word[::-1])

            # A fixed terminal residue selects one refined binary cylinder.
            # Compose the offset chronologically and recover the word directly.
            offset = 0
            for length in [0, *cuts[:-1]]:
                offset = 3 * offset + 2**length
            modulus = 2 ** (total + 4)
            slope = 3 ** len(word)
            for tail in range(1, 16, 2):
                n = ((tail << total) - offset) * pow(slope, -1, modulus) % modulus
                x = n
                for g in word:
                    x, actual = syr_step(x)
                    if actual != g:
                        raise ArithmeticError((word, tail, x))
                if x % 16 != tail or (x << total) != slope * n + offset:
                    raise ArithmeticError((word, tail, n, x))
                cylinders.add((total, n))
    checker.check('refined gap cylinders', len(cylinders) == 8 * (2**limit - 1))

    words = (surviving | positive) - {()}
    extended = {
        (*word, g) for word in surviving for g in range(1, limit - sum(word) + 1)
    }
    checker.check('append the last step on the left', words == extended)
    checker.check('order matters', (1, 2) in surviving and (2, 1) not in surviving)

    # A product inserts a reversed first negative record on one end.
    # Check both supports and uniqueness of every nonempty factorization.
    pairs = [
        (v, w) for v in surviving for w in reversed_negative if sum(v) + sum(w) <= limit
    ]
    checker.check(
        'both inverses of the survival series',
        {v + w for v, w in pairs} == {w + v for v, w in pairs} == surviving - {()}
        and len(pairs) == len(surviving) - 1,
    )


def check_crossings(checker: Checker) -> None:
    """Compare each actual odd return with the prediction at gamma=7/8."""
    delays = set()
    for n in range(1, 4096, 2):
        x = n
        total = 0
        floor = 2 ** (7 * (n.bit_length() - 1) // 8)
        for i in range(1, 33):
            x, g = syr_step(x)
            total += g
            if 2 ** (8 * total) <= n * 3 ** (8 * i):
                if x**8 < n**7:
                    raise ArithmeticError((n, i, x))
                continue

            # All earlier states exceed or equal n^(7/8). Bound each
            # correction by replacing its denominator by the dyadic floor.
            lower = n * 3**i
            actual = x << total
            if not (
                lower < actual
                and actual * (3 * floor) ** i <= lower * (3 * floor + 1) ** i
            ):
                raise ArithmeticError((n, i, x))
            if x**8 >= n**7:
                delays.add(n)
            break
    checker.check(
        'delayed crossings through 32 returns', delays == {1, 9, 97, 107, 2557}
    )


def main() -> int:
    """Run all exact cases in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_poles(checker)
    check_records(checker, 11)
    check_crossings(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
