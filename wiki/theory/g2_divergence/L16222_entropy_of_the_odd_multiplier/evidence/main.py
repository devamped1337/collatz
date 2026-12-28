"""Check constants and joint input laws in the tilted multiplier estimate.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16222_entropy_of_the_odd_multiplier/evidence/main.py
Allow two seconds. All thresholds use integers or rational numbers.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, collatz_t, evidence_parser


def prefix_law(b: int) -> bool:
    """Check inversion of V in the initial block and of Z at every prefix."""
    vs = [v for v in range(2**b, 2 ** (b + 1)) if v % 24 == 15]
    rows = []
    for v in vs:
        words = []
        for z in range(2**b):
            x = (9 * v + 1) // 8 + 9 * v * z
            bits = 0
            for i in range(b):
                bits |= (x % 2) << i
                x = collatz_t(x)
            words.append(bits)
        for i in range(1, b + 1):
            if len({word % (2**i) for word in words[: 2**i]}) != 2**i:
                return False
        if sum(3 ** word.bit_count() for word in words) != 4**b:
            return False
        rows.append(words)
    return all(len(set(col)) == len(vs) for col in zip(*rows, strict=True))


def constants(theta: F) -> bool:
    """Check both endpoints of the affine inequalities for log base two of 3."""
    g = theta - 1
    mu = 3 * theta / 4 - 1
    rate = theta + 4 * g / 5
    return (
        1 - mu < F(812, 1000)
        and F(4, 5) < 2 - F(755, 1000) * theta < 1
        and F(54, 5) * mu < rate < 11 * mu
        and (F(802, 1000) - g) * 4 / 5 > F(11, 64)
    )


def main() -> int:
    """Check the exact bounds in the entropy argument."""
    evidence_parser(__doc__ or 'Check multipliers.', quick=False).parse_args()
    checker = Checker()
    checker.check(
        'Both initial reconstructions', all(prefix_law(b) for b in range(7, 11))
    )
    checker.check('Binary logarithm', 2**15849 < 3**10000 < 2**15850)
    checker.check(
        'Parameter ranges', all(constants(F(i, 10000)) for i in (15849, 15850))
    )
    checker.check('Entropy loss', 2**12937 < (5**5 * 3**9) ** 500)
    r = F(5, 6) ** 10
    checker.check(
        'Ten iterations',
        F(812, 1000) * r + 6 * F(105, 10000) * F(5, 4) * (1 - r) < F(198, 1000),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
