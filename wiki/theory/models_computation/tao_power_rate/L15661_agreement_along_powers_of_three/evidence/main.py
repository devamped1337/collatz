"""Check the exponent periods, prefix reduction and extreme-pair comparison.

Only the standard library and repository evidence helpers are needed.
From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence/main.py
The full run uses dates through 12 and --quick through 8. Both take a
few seconds or less and use integer arithmetic. No limit is tested.
"""

from tools import Checker, evidence_parser


def advance(x: int, count: int, steps: int) -> tuple[int, int]:
    """Return the adjusted count and terminal site."""
    for _ in range(steps):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return count, x


def oriented_pair(w: int) -> tuple[int, int]:
    """Remove three bits from a power and its successor."""
    (a, x), (b, y) = sorted([advance(w, 0, 3), advance(3 * w, 1, 3)])
    return b - a, y - 3 ** (b - a) * x


def prefixes(bits: int, n: int) -> bool:
    """Compare a full period and all three-bit substitutions with direct paths."""
    size = 1 << bits
    powers = [n * pow(3, j, size) % size for j in range(5, 5 + size // 4)]
    expected = {x for x in range(size) if x % 8 in {n % 8, 3 * n % 8}}
    if set(powers) != expected:
        return False
    for v in powers:
        z, w = divmod(v, 8)
        for e, c in [(0, 0), (1, 0), (1, 2), (4, 1)]:
            a, y = advance(3**e * w + c, e, 3)
            if advance(3**a * z + y, a, bits - 3) != advance(3**e * v + c, e, bits):
                return False
    return True


def widths(bits: int, rows: list[tuple[int, int]]) -> tuple[bool, int]:
    """Sum the signed gap and the width left on agreement of the extremes."""
    signed = total = residual = exceptions = 0
    for z in range(1, (1 << bits) + 1):
        pairs = [advance(3**a * z + b, a, bits) for a, b in rows]
        counts = [c for c, _ in pairs]
        width = max(counts) - min(counts)
        total += width
        signed += counts[-1] - counts[0]
        if pairs[0] == pairs[-1]:
            residual += width
            exceptions += len(set(pairs)) > 1
    expected = (rows[-1][0] - rows[0][0]) << bits
    return signed == expected and residual <= total - expected, exceptions


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    last = 8 if args.quick else 12
    print('Dates from 3 through', last)
    table = [oriented_pair(w) for w in (1, 3, 5, 7)]
    check.check('four oriented pairs', table == [(1, -2), (1, -1), (3, -1), (1, 2)])
    check.check(
        'periods and three-bit substitutions',
        all(prefixes(b, n) for b in range(3, last + 1) for n in (1, 5, 15)),
    )
    families = [[(0, 0), (0, 2), (0, 1)], [(0, 0), (1, 2), (2, 0)]]
    tests = [widths(b, rows) for b in range(3, last + 1) for rows in families]
    check.check('mean signed gap and residual width', all(ok for ok, _ in tests))
    count = sum(n for _, n in tests)
    check.check(
        'extremes can meet before full agreement',
        count == (119 if args.quick else 2040),
        str(count),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
