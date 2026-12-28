"""Check contact dates, separated powers, signed lifts, and a four-way meeting.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16036_large_peaks_before_first_contact/evidence/main.py
Full mode tests blocks through N=256 and lifts through j=9, --quick
through N=32 and j=5. Both take a few seconds or less with integers
and the repository evidence helpers. These are finite tests of the
construction, not the asymptotics or the two input estimates.
"""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Use the same shortcut formula at both signs."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def run(x: int, length: int) -> tuple[int, int]:
    """Return the site and number of odd departures."""
    count = 0
    for _ in range(length):
        count += x % 2
        x = step(x)
    return x, count


def contact(m: int) -> tuple[int, int, int] | None:
    """Close the orbits from smaller starts before looking for the first hit."""
    earlier = {1, 2}
    for x in range(3, m):
        for _ in range(200):
            if x in earlier:
                break
            earlier.add(x)
            x = step(x)
        else:
            return None
    z = peak = m
    for t in range(200):
        if z in earlier:
            return t, z, peak
        peak = max(z, peak)
        z = step(z)
    return None


def powers(n: int, u: int) -> bool:
    """Check short separation also after shifting the observation date."""
    length = n.bit_length() - 1
    rows = [[3**h * u - 1] for h in range(n, 2 * n)]
    for h, row in enumerate(rows, n):
        if u == 1 and run(2**h - 1, h) != (row[0], h):
            return False
        odds = 0
        for i in range(1, length + 1):
            odds += row[-1] % 2
            row.append(step(row[-1]))
            carry = ((row[-1] + 1) << i) - u * 3 ** (h + odds)
            if not 0 < carry <= 3**i - 2**i:
                return False
    for j in range(length):
        targets = {row[j] for row in rows}
        if any(z in targets for row in rows for z in row[j + 1 :]):
            return False
    merged = [row[-1] == other[-1] for row, other in pairwise(rows)]
    return any(merged) and not all(merged)


def lifts(j: int, a: int) -> bool:
    """Use actual powers of three over a complete period for four fresh bits."""
    residues = set()
    for h in range(1 << j, 5 << j):
        power = 3**h
        if (power + a) % (1 << j):
            continue
        v = (power + a) >> j
        residues.add(v % 16)
        for i in range(9):
            negative, q = run(-a * 3**i - 1, j)
            if run(power * 3**i - 1, j) != (3 ** (i + q) * v + negative, q):
                return False
    return residues == set(range(16))


def family() -> bool:
    """Check four signed first visits and a common cylinder for their lifts."""
    a, j, length = 21, 128, 739
    images, exponents = set(), set()
    for i, time, count in [(0, 6, 1), (2, 17, 6), (6, 36, 14), (8, 63, 29)]:
        x = -a * 3**i - 1
        if run(x, time) != (-1, count) or run(x, time - 1)[0] == -1:
            return False
        r = i + count + j - time
        exponents.add(r)
        z = 3**r * 59 - 1
        if run(x + (3**i * 59 << j), j) != (z, r - i):
            return False
        end, extra = run(z, length)
        if run(z + (3**r << length), length) != (end + 3 ** (r + extra), extra):
            return False
        images.add((end, r + extra))
    return len(exponents) == 4 and len(images) == 1


def main() -> int:
    """Verify actual finite contacts and both lift calculations."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for m, expected in [(27, (59, 23, 4616)), (31, (0, 31, 31)), (63, (8, 182, 728))]:
        check.check(f'contact and peak from {m}', contact(m) == expected)
    for n in (16, 32) if args.quick else (16, 32, 64, 128, 256):
        for u in (1, 5, 15):
            check.check(f'powers at N={n}, u={u}', powers(n, u))
    for j in range(3, 6 if args.quick else 10):
        for a in (5, 21):
            check.check(f'actual lifts at j={j}, a={a}', lifts(j, a))
    check.check('four signed visits and joint equality', family())
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
