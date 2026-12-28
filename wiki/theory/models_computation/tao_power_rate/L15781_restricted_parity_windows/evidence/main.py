"""Compare restricted inverse placements with direct shortcut counts.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/main.py
from the repository root. Integer arithmetic with the shared tools.
Allow several seconds. The asymptotic profile requires the proof.
"""

from __future__ import annotations

from collections.abc import Iterator

from tools import Checker, evidence_parser


def path(x: int, t: int) -> list[int]:
    """Return all sites including both endpoints."""
    sites = [x]
    for _ in range(t):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    return sites


def lift(w: int, a: int, modulus: int) -> int | None:
    """Recover the integer start from the class in (5)."""
    power = modulus & -modulus
    odd = modulus // power
    u = power.bit_length() - 1
    low = a % power
    v = ((a - low) // power) % odd
    prefix = path(low, u)
    degree = sum(x % 2 for x in prefix[:-1])
    slope = 3**degree
    delta = 2 * w - 1 - 3 * (slope * v + prefix[-1])
    k, r = divmod(delta, 3 * slope * odd)
    return None if r else power * (v + odd * k) + low


def residue_check(checker: Checker, limit: int) -> None:
    """Compare complete images of consecutive signed lifts in each class."""
    for modulus in range(1, limit + 1):
        u = (modulus & -modulus).bit_length() - 1
        images = 0
        for a in range(modulus):
            lo = a - 8 * modulus
            hi = a + 8 * modulus
            actual = {}
            for x in range(lo, hi, modulus):
                sites = path(x, u + 1)
                if sites[-2] % 2:
                    actual[sites[-1]] = x
            if len(actual) != 8 or any(w % 3 != 2 for w in actual):
                raise ArithmeticError((modulus, a, actual))
            images += len(actual)
            first = min(actual)
            last = max(actual)
            for w in range(first, last + 1):
                if lift(w, a, modulus) != actual.get(w):
                    raise ArithmeticError((modulus, a, w))
        checker.check(f'signed classes modulo {modulus}', images == 8 * modulus)


def strict(y: int, t: int, j: int) -> Iterator[int]:
    """Read inverse words of exact weight j, checking exponent 1/8."""

    def visit(z: int, depth: int, left: int) -> Iterator[int]:
        if left < 0 or left > t - depth or z**8 <= (y**8 << depth):
            return
        if depth == t:
            if z % 2 and z % 3:
                yield z
            return
        yield from visit(2 * z, depth + 1, left)
        if z % 3 == 2:
            yield from visit((2 * z - 1) // 3, depth + 1, left - 1)

    # The last forward step must halve.
    yield from visit(2 * y, 1, j)


def placement(checker: Checker, y: int) -> None:
    """Compare exact forward and inverse sets at each fixed binary prefix."""
    t, j, h = 34, 14, 17
    lo = ((y - 6) << t) // 3**j + 1
    hi = (y << t) // 3**j + 1
    checker.check(f'window at {y}', 1 <= lo < hi <= 1 + (1 << h))
    # Each pair gives the number of occupied classes and total starts.
    counts = {
        11: {6: (6, 45), 9: (9, 50), 12: (12, 44), 18: (17, 45)},
        17: {6: (6, 8), 9: (6, 10), 12: (4, 4), 18: (8, 8)},
    }[y]
    direct: dict[int, set[int]] = {m: set() for m in counts}
    for x in range(lo, hi):
        sites = path(x, t)
        if sites[-1] != y or sum(z % 2 for z in sites[:-1]) != j:
            continue
        for modulus, starts in direct.items():
            u = (modulus & -modulus).bit_length() - 1
            if sites[u] % 2 == 0 or sites[u + 1] % 2 == 0:
                continue
            if all(sites[i] ** 8 > (y**8 << (t - i)) for i in range(u + 1, t)):
                starts.add(x)
    for modulus, starts in direct.items():
        u = (modulus & -modulus).bit_length() - 1
        constructed = set()
        for a in range(modulus):
            degree = sum(z % 2 for z in path(a, u)[:-1])
            for w in strict(y, t - u - 1, j - degree - 1):
                x = lift(w, a, modulus)
                if x is None:
                    continue
                if x in constructed or x % modulus != a or x not in starts:
                    raise ArithmeticError((y, modulus, a, w, x))
                slope = 1
                for i, z in enumerate(path(x, t)):
                    if (1 << i) >= (slope << h):
                        raise ArithmeticError((y, x, i))
                    if z % 2:
                        slope *= 3
                constructed.add(x)
        size = len({x % modulus for x in constructed})
        checker.check(
            f'coverage at {y} modulo {modulus}',
            (size, len(starts)) == counts[modulus],
        )
        checker.check(f'placement at {y} modulo {modulus}', constructed == starts)


def main() -> int:
    """Check all prescribed moduli, using fewer in quick mode."""
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    residue_check(checker, 12 if quick else 36)
    for y in ((11,) if quick else (11, 17)):
        placement(checker, y)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
