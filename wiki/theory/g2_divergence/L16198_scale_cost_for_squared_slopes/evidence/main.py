"""Check the scale margins and finite rank examples for squared slopes.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence/main.py

Allow a few seconds. Use tools, integers and fractions. Test eight
scales and all five-column lists over the four specified directions.
Use --quick for four-column lists. These finite tests do not establish
the uniform estimate or any infinite-orbit conclusion.
"""

from __future__ import annotations

import sys
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if p.joinpath('tools', '__init__.py').is_file()
)
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Stop on a failed intermediate identity, including in optimized mode."""
    if not condition:
        raise RuntimeError(message)


def rank(cols):
    """Compute the rank over the rationals in dimension two."""
    x, y = cols[0]
    return 2 if any(x * b != y * a for a, b in cols[1:]) else 1


def main() -> int:
    """Check scale choices and compare ranks across every cut."""
    args = evidence_parser(__doc__ or 'Check finite scale margins.').parse_args()
    chk = Checker()
    for h in (2, 3, 4, 16, 63, 128, 1024, 1 << 32):
        b = (32 * h) ** 8
        a = 64 * b * (b - 1).bit_length()
        gap = 16 * (b - 1).bit_length()
        budget = b // (4096 * h**4)
        require(Q(4, b) + Q(6 * 26**2 * b, budget**2) < Q(1, 2), 'variance margin')
        require(
            (1 << gap) > h * b**5
            and a + b * (gap + 1) < 128 * b * (b - 1).bit_length(),
            'exchange',
        )
        chk.check(
            f'discard cost at scale {h}',
            257**h < (1 << (16 * h)) if h < 2000 else 257 < 1 << 16,
        )
    # Enumeration of prefix and suffix ranks for small families of vectors.
    length = 4 if args.quick else 5
    tests = 0
    for cols in product(((1, 0), (0, 1), (1, 1), (1, 2)), repeat=length):
        gain = sum(
            rank(cols[:i]) + rank(cols[i:]) - rank(cols) for i in range(1, len(cols))
        )
        require(gain >= len(cols) - rank(cols), 'basis spread')
        tests += 1
    chk.check(f'rank comparisons on {length} columns', tests == 4**length)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
