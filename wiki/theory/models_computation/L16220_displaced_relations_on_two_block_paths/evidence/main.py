"""Check the spacing argument and growth with and without legal steps.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L16220_displaced_relations_on_two_block_paths/evidence/main.py
Allow one second. All comparisons are integer inequalities.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def residues(length: int) -> set[int]:
    """Enumerate residues that advance legally for the full length."""
    result = set()
    for r in range(8**length):
        h = r
        for _ in range(length):
            if h % 8 not in (0, 7):
                break
            h = (9 * h + 1) // 8
        else:
            result.add(r)
    return result


def spacing(h: int, v: int) -> bool:
    """No two shifted indices up to 2H should agree after scaling."""
    bits = (32 * h - 1).bit_length() + v
    modulus = 8 ** ((bits + 2) // 3)
    seen = {(2**v * pow(81, i, modulus)) % modulus for i in range(1, 2 * h + 1)}
    return len(seen) == 2 * h


def images(length: int, legal: bool) -> int:
    """Follow all initial residues modulo 8^length to the other endpoint."""
    result = set()
    for h in range(8**length):
        for _ in range(length):
            if legal and h % 8 not in (0, 7):
                break
            h = (9 * h + 1) // 8
        else:
            result.add(h % 9**length)
    return len(result)


def main() -> int:
    """Check counts of residues, spacing, growth, and injectivity."""
    evidence_parser(__doc__ or 'Check relations.', quick=False).parse_args()
    checker = Checker()
    checker.check(
        'Allowed residues', all(len(residues(k)) == 2**k for k in range(1, 6))
    )
    checker.check(
        'Distinct indices',
        all(spacing(h, v) for h in (1, 2, 7, 8, 33, 127) for v in range(15)),
    )
    checker.check('Power comparison', 9**35 < 64 * 8**35 and 9**36 > 64 * 8**36)
    values = [(9 * x + 1) // 8 for x in range(1, 1001)]
    checker.check(
        'Unrestricted growth',
        all(8 * (y + 1) <= 9 * (x + 1) for x, y in enumerate(values, 1)),
    )
    checker.check('Strict increase', values == sorted(set(values)))
    for base in (2, 8):
        checker.check(
            f'Endpoint count, {base} digits',
            all(images(k, base == 2) == base**k for k in range(1, 6)),
        )
    checker.check('Exponent comparison', 9**631 > 2**2000)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
