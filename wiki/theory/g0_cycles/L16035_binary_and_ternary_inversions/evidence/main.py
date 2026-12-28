"""Check short blocks and binary versus ternary reversals.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16035_binary_and_ternary_inversions/evidence/main.py
Full mode reaches length 20 and shifts 1 to 12. Add --quick for
length 6 and shifts 1 to 7. Both take a few seconds or less using
integer arithmetic and the repository evidence helpers. The tests
use finite paths, with no nontrivial positive cycle assumed.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(z: int) -> int:
    """Apply the positive shortcut map."""
    return (3 * z + 1) // 2 if z % 2 else z // 2


def block(z: int, length: int, date: int) -> list[int]:
    """Place z at a prescribed date using genuine predecessors."""
    first = z
    for _ in range(date):
        first = (2 * first - 1) // 3 if first % 3 == 2 else 2 * first
    sites = []
    for _ in range(length):
        sites.append(first)
        first = step(first)
    return sites


def planted(length: int) -> bool:
    """Recover the only restricted inversion, also counting all shifts at x."""
    for i in range(length):
        j = length - 1 - i
        k = 2 * length + (i % 3)
        x = (1 << (6 * length)) + 2 * i + 1
        t = (1 << (k - 2)) - 1
        y = (x << k) + t
        outer = block(x, length, i)
        inner = block(y, length, j)
        pairs = []
        fixed = []
        for u in outer:
            if not u % 2 or u < 1 << (6 * length):
                continue
            for v in inner:
                if not v % 2:
                    continue
                shift = v.bit_length() - u.bit_length()
                if shift > 0 and u << shift < v and (3 * u + 1) << shift > 3 * v + 1:
                    if shift >= 2 * length:
                        pairs.append((u, v, shift))
                    if x == u:
                        fixed.append((u, v, shift))
        if pairs != [(x, y, k)] or fixed != pairs:
            return False
    return True


def compare(k: int) -> bool:
    """Test actual lifted order, retaining ties and both strict failures."""
    reversals = 0
    for x in range(3, 20, 2):
        for t in range(-3, (1 << k) + 4, 2):
            y = (x << k) + t
            w, r = y, 0
            for _ in range(k):
                r += w % 2
                w = step(w)
            binary = x << k < y and (3 * x + 1) << k > 3 * y + 1
            ternary = 3**r * x < w and 3**r * (3 * x + 1) > 3 * w + w % 2
            if binary != ternary:
                return False
            reversals += ternary
    # Positive odd t with 3t <= 2^k - 2.
    return reversals == 9 * (((2**k - 2) // 3 + 1) // 2)


def main() -> int:
    """Test all block lengths and shifts in the prescribed grid."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for length in range(2, 7 if args.quick else 21):
        check.check(f'planted crossings at length {length}', planted(length))
    for k in range(1, 8 if args.quick else 13):
        check.check(f'two orders at shift {k}', compare(k))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
