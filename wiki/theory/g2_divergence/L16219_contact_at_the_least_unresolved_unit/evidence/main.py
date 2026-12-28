"""Recompute the power lifts, high odd sites, and the logarithmic thresholds.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence/main.py
Allow one second. All checks use integer comparisons.
"""

from __future__ import annotations

from tools import Checker, collatz_t, evidence_parser, syracuse


def lifts(bits: int) -> bool:
    """Track one full period of the power of nine and the chosen lift."""
    period = 1 << bits
    values = [(pow(9, i, 8 * period) - 1) // 8 for i in range(1, period + 1)]
    if len(set(values)) != period:
        return False
    qs = [
        2 * i
        for i, v in enumerate(values, 1)
        if (15 * (8 * v + 1) + 1) % (8 * period) == 0
    ]
    if len(qs) != 1:
        return False
    q = qs[0]
    factor = (3**bits) // (2**bits)
    denominator = 1
    while 3 * denominator <= factor:
        denominator *= 3
    power = 3**q
    x = (15 << q) - 1
    translated = (15 * power + 1) // 2
    if syracuse((30 * power // 3) - 1) != translated - 1:
        return False
    return translated * 3**bits > (power * denominator + 1) * 2**bits and x % 6 in (
        1,
        5,
    )


def common_phase(q: int) -> bool:
    """Compare the affine formula with the actual odd and shortcut steps."""
    phase = (3**q - 1) // 8
    for v in range(15, 200, 24):
        x = (v << q) - 1
        for _ in range(q):
            x = syracuse(x)
        if 2 * x != v * 3**q - 1 or x % 4 != 3:
            return False
        if collatz_t(collatz_t(x)) != (9 * v + 1) // 8 + 9 * v * phase:
            return False
    return True


def main() -> int:
    """Use small ceilings to check the formulas independently of the limit."""
    evidence_parser(__doc__ or 'Check contacts.', quick=False).parse_args()
    checker = Checker()
    checker.check(
        'Power sequence and terminal height', all(lifts(i) for i in range(1, 13))
    )
    checker.check('Common affine phase', all(common_phase(i) for i in range(2, 66, 2)))
    checker.check('Lower limit on length', 27**2 < 3 * 16**2)
    checker.check('Upper limit on length', 27**675 * 2**4 > 16**675 * 3**304)
    checker.check('Gain from varying the multiplier', 4**100 > 3**100 * 2**41)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
