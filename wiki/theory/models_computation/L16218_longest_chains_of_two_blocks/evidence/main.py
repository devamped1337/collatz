"""Group legal heights by their unique root and check the finite comparison.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L16218_longest_chains_of_two_blocks/evidence/main.py
Allow two seconds. The forward counts and the minimum calculation are independent.
"""

from __future__ import annotations

from collections import Counter

from tools import Checker, evidence_parser


def follow(p: int, q: int, h: int, n: int) -> int | None:
    """Test all n steps from h and return the last height."""
    for _ in range(n):
        b = -h % q
        if b > 1:
            return None
        h = (p * h + (p - q) * b) // q
    return h


def root(p: int, q: int, h: int) -> int:
    """Invert each step until the incoming digit is impossible."""
    while (b := -h % p) <= 1:
        h = (q * h - (p - q) * b) // p
    return h


def minimum(p: int, q: int, depth: int) -> int:
    """Use the forced residue modulo q^depth of every binary word."""
    if q == 2:
        return 1
    modulus = q**depth
    residues = [0]
    for i in range(depth):
        shift = (q - p) * q**i * pow(p, -i - 1, modulus)
        residues += [(r + shift) % modulus for r in residues]
    return min(x or modulus for x in residues)


def row(p: int, q: int, end: int, n: int) -> bool:
    """Compare all the length tests up through the first unsuccessful one."""
    counts = Counter(
        root(p, q, h) for h in range(1, end) if follow(p, q, h, n) is not None
    )
    longest = max(counts.values(), default=0)
    for i in range(longest + 1):
        initial = minimum(p, q, n + i)
        last = follow(p, q, initial, i)
        if last is None or (last < end) != (i < longest):
            return False
    for limit in (2, 3, 9, end + 1):
        kept = max((v for k, v in counts.items() if k + 1 < limit), default=0)
        if kept and p ** (kept - 1) * minimum(p, q, n + kept - 1) >= end * q ** (
            kept - 1
        ):
            return False
        if (
            min(limit * p**kept, end * q**kept)
            > (minimum(p, q, n + kept) + 1) * p**kept
        ):
            return False
    return True


def main() -> int:
    """Exercise both an infinite chain and cases with missing digits."""
    evidence_parser(__doc__ or 'Check chains.', quick=False).parse_args()
    checker = Checker()
    for p, q in ((3, 2), (5, 2), (8, 3), (9, 8)):
        pairs = [(2**m, m // 2) for m in range(1, 11)]
        pairs += [(64, 1), (4096, 4)]
        checker.check(
            f'All length tests for {p}/{q}', all(row(p, q, cut, n) for cut, n in pairs)
        )
    checker.check(
        'Two-block increment bounds', 9**35 < 64 * 8**35 and 9**36 > 64 * 8**36
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
