"""Check cyclic supports with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
These finite tests do not establish the limiting assertions.
"""

from itertools import combinations
from tools import Checker, evidence_parser


def ranks(quick):
    """Count nonzero evaluations at the t distinct roots modulo 61."""
    # Every period in the list divides the order of the multiplicative group.
    trials = 0
    for t in (2, 3, 4) if quick else (2, 3, 4, 5, 6, 10, 12):
        roots = [x for x in range(1, 61) if pow(x, t, 61) == 1]
        if len(roots) != t:
            raise ArithmeticError('failed check for len(roots) == t')
        for size in range(1, t + 1):
            for support in combinations(range(t), size):
                deg = sum(
                    (sum((pow(x, i, 61) for i in support)) % 61 != 0 for x in roots)
                )
                if size * deg < t:
                    raise ArithmeticError('failed check for size * deg >= t')
                trials += 1
    return trials


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    count = ranks(args.quick)
    checker.check(
        'supports',
        count
        == (25 if args.quick else sum((2**i - 1 for i in (2, 3, 4, 5, 6, 10, 12)))),
        str(count),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
