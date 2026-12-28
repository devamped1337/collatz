"""Check the exact odd-count states and the reversed record.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16032_exact_memory_for_the_odd_count/evidence/main.py
Use Python integers and tools to check every word and cut through
length 12 (7 with --quick). Allow a few seconds. No limit is tested.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def follow(x: int, length: int) -> tuple[list[int], int]:
    """Return the successive departure bits and the final site."""
    bits = []
    for _ in range(length):
        bits.append(x % 2)
        x = 3 * (x // 2) + 2 if x % 2 else x // 2
    return bits, x


def ternary_record(bits: list[int]) -> int:
    """Decode the site from inverse powers of two modulo a power of three."""
    modulus = 3 ** sum(bits)
    total = 0
    power = 1
    for position, bit in enumerate(reversed(bits), 1):
        if bit:
            total += power * pow(2, -position, modulus)
            power *= 3
    return total % modulus


def main() -> int:
    """Recover states directly from full-word continuation tables."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum = 7 if args.quick else 12
    peaks = []
    for n in range(1, maximum + 1):
        totals = [sum(follow(x, n)[0]) for x in range(1 << n)]
        widths = []
        for length in range(n + 1):
            stride = 1 << length
            modulus = 1 << (n - length)
            rows = {}
            for v in range(stride):
                bits, site = follow(v, length)
                check.check(f'record {length}, {v}', ternary_record(bits) == site)
                state = sum(bits), site % modulus
                row = tuple(totals[v::stride])
                least = min(row)
                residue = (-(3**least) * row.index(least)) % modulus
                check.check(
                    f'inverse {n}, {length}, {v}',
                    row.count(least) == 1 and (least, residue) == state,
                )
                check.check(
                    f'common state {n}, {length}, {v}',
                    rows.setdefault(state, row) == row,
                )
            widths.append(len(set(rows.values())))
            check.check(f'width {n}, {length}', widths[-1] == len(rows))
        peaks.append(max(widths))
    expected = [2, 3, 4, 5, 8, 10, 13, 20, 27, 36, 51, 73]
    print('Peak state counts by length', peaks)
    check.check('peak widths', peaks == expected[:maximum])
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
