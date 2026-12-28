"""Compare the complete offset search with exact inverse paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16049_offsets_chosen_after_the_bits/evidence/main.py
Use the repository tools and exact Python integers. Allow a few seconds.
Quick mode uses five bits instead of seven and keeps the example with
a missing exponent. The finite checks do not prove the probability bounds.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def orbit(y: int, t: int) -> list[tuple[int, int]]:
    """Return sites and prior odd counts from date zero through t."""
    result = [(y, 0)]
    odd = 0
    for _ in range(t):
        if y % 2:
            odd += 1
            y = 3 * y + 1
        y //= 2
        result.append((y, odd))
    return result


def inverse(x: int, t: int) -> set[tuple[int, int]]:
    """Find all candidate exponents and offsets by pulling the site back."""
    y, count = orbit(x, t)[-1]
    paths = {(y, count)}
    for _ in range(t):
        parents = {(2 * v, k) for v, k in paths}
        parents.update(((2 * v - 1) // 3, k - 1) for v, k in paths if k and v % 3 == 2)
        paths = parents
    return {(a, v - 3**a * x) for v, a in paths if abs(v - 3**a * x) <= 1 << t}


def direct(x: int, t: int) -> set[tuple[int, int]]:
    """Try all offsets on every track through exponent t."""
    site, count = orbit(x, t)[-1]
    result = set()
    for a in range(t + 1):
        base = 3**a * x
        for b in range(-(1 << t), (1 << t) + 1):
            if orbit(base + b, t)[-1] == (site, count - a):
                result.add((a, b))
    return result


def crossings(x: int, t: int, pairs: set[tuple[int, int]]) -> tuple[bool, int, int]:
    """Check all admissible crossing levels, including negative grid shifts."""
    ok = True
    number = negative = 0
    anchor = t - 2 * orbit(x, t)[-1][1]
    for a, b in pairs:
        path = orbit(3**a * x + b, t)
        walk = [i - 2 * j for i, (_, j) in enumerate(path)]
        budget = max(0, abs(b) - 1).bit_length()
        for level in range(budget, walk[-1]):
            s = walk.index(level)
            g = 2 * a - level
            y, j = path[s]
            power = a + j
            shift = y - ((3**power * x) >> s)
            ok &= 2 * power == s + g and -1 <= shift <= 8
            ok &= budget <= s < t and 2 * (path[-1][1] - j) - (t - s) == -anchor - g
            number += 1
            negative += g < 0
    return ok, number, negative


def grid(check: Checker, n: int) -> None:
    """Test every lift, deadline, budget, and prefix offset on a complete grid."""
    matches = filled = crossed = True
    total = levels = negative = 0
    tail = [0] * (2 * n)
    chosen = [0] * 4
    for residue in range(1 << n):
        x = (8 << n) + residue
        states = orbit(x, n)
        excursion = 0
        for t in range(n + 1):
            pairs = direct(x, t)
            matches &= inverse(x + (1 << n), t) == pairs
            ok, number, below = crossings(x, t, pairs)
            crossed &= ok
            levels += number
            negative += below
            for u in range(t + 1):
                allowed = {(a, b) for a, b in pairs if abs(b) <= 1 << u}
                total += len(allowed)
                exponents = {a for a, _ in allowed}
                first = next(i for i in range(t + 2) if i not in exponents)
                excursion = max(excursion, 2 * max(exponents) - u, u - 2 * (first - 1))
                for j, (site, a) in enumerate(states[: u + 1]):
                    b = (site << j) - 3**a * x
                    if b <= 1 << u:
                        filled &= b >= 0 and (a, b) in allowed
        for h in range(1, 5):
            b = (-9 * x) % (1 << (4 - h))
            chosen[h - 1] += (2, b) in pairs
        for h in range(1, excursion + 1):
            tail[h - 1] += 1
    check.check('direct search versus all inverse paths on another lift', matches)
    check.check('halving constructions across every admissible budget', filled)
    check.check('first crossings and terminal displacements', crossed)
    expected = (1808, 333, 79) if n == 5 else (18403, 2677, 873)
    check.check(
        'offsets, crossing levels, and negative shifts',
        (total, levels, negative) == expected,
    )
    expected_tail = [32, 26, 8, 3, 1] if n == 5 else [128, 114, 55, 28, 9, 2, 1]
    check.check('joint excursion tail', tail == expected_tail + [0] * n, str(tail))
    expected_chosen = [9, 1, 1, 0] if n == 5 else [43, 12, 8, 0]
    check.check(
        'least nonnegative offset at exponent two',
        chosen == expected_chosen,
        str(chosen),
    )


def main() -> int:
    """Test the simultaneous search and a hole in its exponent set."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    grid(check, 5 if args.quick else 7)
    exponents = {a for a, b in direct(263, 7) if abs(b) <= 4}
    check.check(
        'hole below the largest exponent', exponents == {0, 1, 3}, str(exponents)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
