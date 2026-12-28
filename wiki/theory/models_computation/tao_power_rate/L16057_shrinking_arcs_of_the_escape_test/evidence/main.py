"""Test forced residue repeats, period propagation, and adjacent windows.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/evidence/main.py
Uses integer arithmetic and the shared tools. Allow a few seconds.
These finite tests do not certify asymptotic energy or an escaping orbit.
"""

from __future__ import annotations

from itertools import combinations, pairwise

from tools import Checker, evidence_parser


def sites(x: int, size: int) -> list[int]:
    """Follow a positive integer for the requested number of sites."""
    result = []
    for _ in range(size):
        result.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return result


def windows(residues: list[int], check: Checker) -> None:
    """Compare direct smoothing of differences with two window counts."""
    for value in set(residues) - {1, 2}:
        for m in (1, 2, 3):
            data = [0] * (2 * m) + [int(v == value) for v in residues] + [0] * (2 * m)
            diff = [b - a for a, b in pairwise(data)]
            for j in range(len(data) - 2 * m + 1):
                smoothed = sum(diff[j + a + b] for a in range(m) for b in range(m))
                left = sum(data[j : j + m])
                right = sum(data[j + m : j + 2 * m])
                check.check('double smoothing', smoothed == right - left)


def period(path: list[int], modulus: int, check: Checker) -> bool:
    """Test every pair in the unit prefix through the last repeated index."""
    unit = next(i for i, x in enumerate(path) if x % 3)
    path = path[unit:]
    residues = [x % modulus for x in path]
    pairs = [
        (i, j)
        for i, j in combinations(range(len(path)), 2)
        if residues[i] == residues[j]
    ]
    if not pairs:
        return False
    end = max(i for i, _ in pairs)
    found = False
    for a, b in pairs:
        if b > end:
            continue
        found = True
        for i in range(b, end + 1):
            check.check('propagated residue', residues[i] == residues[i - b + a])
            if i < end:
                check.check('propagated bit', path[i] % 2 == path[i - b + a] % 2)
    return found


def main() -> int:
    """Solve directly for the unread quotient forcing a specified repeat."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 5 if args.quick else 8
    cases = repeated = 0
    for size in range(2, limit + 1):
        modulus = 3 ** (3 * size + 5)
        for seed in range(1, 2**size + 1):
            base = sites(seed, size)
            raised = sites(seed + 2**size, size)
            slopes = [y - x for x, y in zip(base, raised, strict=True)]
            for i, j in combinations(range(size), 2):
                factor = slopes[i] >> (size - i)
                if not any(x % 2 for x in base[i:j]):
                    continue
                delta = base[i] - base[j]
                if delta % factor:
                    continue
                coefficient = (slopes[j] - slopes[i]) // factor
                reduced = modulus // factor
                high = (delta // factor) * pow(coefficient, -1, reduced) % reduced
                path = sites(seed + (high << size), size)
                check.check('forced repeat', (path[i] - path[j]) % modulus == 0)
                repeated += period(path, modulus, check)
                if size <= (4 if args.quick else 5):
                    windows([x % modulus for x in path], check)
                cases += 1
    print('Length through, lifts, repeated unit prefixes', limit, cases, repeated)
    check.check(
        'repeat coverage',
        (cases, repeated) == ((268, 93) if args.quick else (6342, 1905)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
