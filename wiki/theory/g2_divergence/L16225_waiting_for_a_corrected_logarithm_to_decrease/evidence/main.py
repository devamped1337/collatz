"""Check the last-minimum construction and translated interval example.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence/main.py
Allow two seconds. These are finite examples only.
"""

from __future__ import annotations

from tools import Checker, collatz_t, evidence_parser


def value(x: int) -> int:
    """A bounded correction to binary log size, allowing ties."""
    return (x + 1).bit_length() + (x % 3)


def transfer(r: int, m: int, n: int) -> bool:
    """Check every eligible prefix in one progression."""
    starts = set()
    total = 0
    for v in range(2**m, 2 ** (m + 1)):
        x = 2**r * v - 1
        sites = [x]
        for _ in range(r + n):
            sites.append(collatz_t(sites[-1]))
        if sites[r] + 1 != 3**r * v:
            return False
        if min(sites[r:]) != sites[r]:
            continue
        if min(map(value, sites[r:])) <= value(x):
            return False
        j = min(range(r + 1), key=lambda i: (value(sites[i]), -i))
        if not all(value(y) > value(sites[j]) for y in sites[j + 1 :]):
            return False
        total += 1
        starts.add(sites[j])
    return 0 < total <= (r + 1) * len(starts)


def translated() -> bool:
    """Add one to log base two on the specified intervals."""
    for j in range(1, 6):
        lower = 8**j
        for x in range(lower, (4 * lower + 2) // 3):
            y = collatz_t(x)
            if any(8**i <= y and 3 * y < 4 * 8**i for i in range(1, j + 2)):
                return False
            if y + 1 >= 2 * (x + 1):
                return False
    return True


def main() -> int:
    """Test two potentials at finite size."""
    evidence_parser(__doc__ or 'Check corrected logarithms.', quick=False).parse_args()
    checker = Checker()
    checker.check(
        'Last minimum with ties', all(transfer(r, 10, 13) for r in range(7, 11))
    )
    checker.check('Intervals of immediate descent', translated())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
