"""Check finite adjusted meetings and inverse correction identities.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16120_one_sided_correction_gaps/evidence/main.py
Use exact integers, rational arithmetic, and the shared evidence tools.
Allow a few seconds. The two modes scan units below 4096 or 512
with --quick. No check assumes or exhibits an escaping trajectory.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Advance one shortcut."""
    return (3 * x + 1 if x % 2 else x) // 2


def path(x: int, steps: int) -> tuple[int, int, Fraction]:
    """Return endpoint, odd count, and correction over a finite path."""
    weight = Fraction(1)
    odds = 0
    for _ in range(steps):
        if x % 2:
            weight *= Fraction(3 * x, 3 * x + 1)
            odds += 1
        x = step(x)
    return x, odds, weight


def meetings(limit: int, exponents: int, check: Checker) -> list[int]:
    """Follow both originals and the constructed unit to the meeting."""
    counts = [0] * exponents
    for m in range(1, limit, 2):
        if m % 3 == 0:
            continue
        for k in range(1, exponents + 1):
            x, y = m, 3**k * m
            diff = k
            t = 0
            while t < 64 and x != y:
                t += 1
                diff += y % 2 - x % 2
                x, y = step(x), step(y)
            if x != y or diff:
                continue
            counts[k - 1] += 1
            endpoint, a, q = path(m, t)
            check.check('adjusted weights', path(3**k * m, t) == (endpoint, a - k, q))
            z = 3 * 4**k * m + 1
            v, b, weight = path(z, t + 2 * k)
            check.check(
                f'unit on next level {m}, {k}',
                v == endpoint
                and b == a - 1
                and m * (weight / q - 1) == Fraction(1, 3 * 4**k),
            )
    check.check('nontrivial meeting', path(209, 17)[:2] == (11, path(1881, 17)[1] + 2))
    check.check('other endpoint', path(1881, 17)[0] == 11)
    return counts


def backward(limit: int, depth: int, check: Checker) -> list[int]:
    """Test the integer recurrence and inverse series on two paths per start."""
    signs = [0, 0]
    for m in range(1, limit, 6):
        # Starting with 4m+1 puts the two sources at the same odd level.
        start = 4 * m + 1
        duration = ((3 * m + 1) & -(3 * m + 1)).bit_length() - 1
        end, _, weight = path(m, duration)
        v, count, q = path(start, duration + 2)
        check.check(
            'spacing at equal depth',
            (v, count) == (end, 1) and 4 * m * (q - weight) == weight,
        )
        for last in (False, True):
            x = start
            elapsed = 0
            partial = Fraction()
            residual = 1
            for k in range(1, depth + 1):
                gaps = [a for a in range(1, 7) if (x << a) % 9 in (4, 7)]
                g = gaps[-1] if last else gaps[0]
                y = ((x << g) - 1) // 3
                u, n, _ = path(y, g)
                check.check('legal inverse', y % 2 and y % 3 and (u, n) == (x, 1))
                elapsed += g
                partial += Fraction(3 ** (k - 1), 1 << elapsed)
                check.check(
                    'series', partial == start - Fraction(3**k * y, 1 << elapsed)
                )
                v, n, product = path(y, elapsed + 2 + duration)
                scaled = m * (product / weight - 1) * (1 << (elapsed + 2))
                check.check(
                    f'inverse spacing {m}, {k}',
                    (v, n) == (end, k + 1)
                    and scaled.denominator == 1
                    and scaled + 3 ** (k - 1) == (1 << g) * residual,
                )
                signs[scaled > 0] += 1
                residual, x = scaled, y
    return signs


def main() -> int:
    """Run the selected scans with exact coverage checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, exponents, depth = (512, 3, 9) if args.quick else (4096, 6, 20)
    print('Exclusive limit, exponents, inverse depth', limit, exponents, depth)
    counts = meetings(limit, exponents, check)
    signs = backward(limit, depth, check)
    print('Meetings by exponent, nonpositive and positive steps', counts, signs)
    expected = (
        ([36, 6, 3], [301, 1247])
        if args.quick
        else ([363, 140, 92, 48, 31, 20], [6377, 20943])
    )
    check.check('all exponents and both signs', (counts, signs) == expected)
    check.check('all paths', sum(signs) == 2 * depth * len(range(1, limit, 6)))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
