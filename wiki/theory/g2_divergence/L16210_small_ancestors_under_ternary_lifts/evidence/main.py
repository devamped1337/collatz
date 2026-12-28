"""Test word copying, including a repeated visit and the ternary boundary.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence/main.py

Allow a second. These integer examples test the finite identities in the
proof. They do not check the density estimate.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser, syr_step


def _undo(z: int, word: tuple[int, ...]) -> int | None:
    """Return the unique start or None if the word is illegal."""
    for g in reversed(word):
        z, remainder = divmod((z << g) - 1, 3)
        if remainder:
            return None
    return z


def _check_copies(k: int) -> bool:
    """Test both legal and illegal words through the last fixed trit."""
    for z in range(1, 32, 2):
        for j in range(k + 1):
            for word in product(range(1, 5), repeat=j):
                y = _undo(z, word)
                x = _undo(z + 2 * 3**k, word)
                if x is None or y is None:
                    if x != y:
                        return False
                    continue
                if x - y != (2 << sum(word)) * 3 ** (k - j):
                    return False
                if j < k and (x - y) % 6:
                    return False
                for g in word:
                    x, actual = syr_step(x)
                    if g != actual:
                        return False
                if x != z + 2 * 3**k:
                    return False
    return True


def main() -> int:
    """Check affine shifts, the boundary case and the two geometric ratios."""
    evidence_parser(__doc__ or 'Check affine copies.', quick=False).parse_args()
    checker = Checker()
    checker.check(
        'Word copies at depths 1 through 5', all(_check_copies(k) for k in range(1, 6))
    )
    checker.check(
        'At the last division, the start may be a multiple of three',
        _undo(1, (2,)) == 1 and _undo(7, (2,)) == 9,
    )
    checker.check(
        'At C=16/9 the two-lap word copies, including at the endpoint',
        _undo(1, (2, 2)) == 1 and _undo(55, (2, 2)) == 97 and 9 * 97 <= 16 * 55,
    )
    checker.check('Both ratios are below one since 1+sqrt(3)<2sqrt(2)', 4 * 3 < 4**2)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
