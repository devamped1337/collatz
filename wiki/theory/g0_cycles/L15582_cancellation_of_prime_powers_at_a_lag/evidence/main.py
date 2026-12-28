"""Check the lag identities, common divisors and finite examples of L15582.

Run from the repository root
uv run --no-sync python wiki/theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/main.py

Full mode checks primitive laps through seven odd dates.
Quick mode stops at five. Both use exact integers and the shared tools.
Allow a few seconds. The asymptotics and abc implication are on paper.
"""

from __future__ import annotations

from itertools import combinations, pairwise
from math import gcd, lcm, prod

from tools import Checker, evidence_parser, v2


def rotate(values: tuple[int, ...], start: int) -> tuple[int, ...]:
    """Read a cyclic list from one date."""
    return values[start:] + values[:start]


def correction(gaps: tuple[int, ...]) -> int:
    """Compute the constant term after clearing powers of two."""
    power, offset = 1, 0
    for gap in gaps:
        offset = 3 * offset + power
        power <<= gap
    return offset


def closes(sites: tuple[int, ...], gaps: tuple[int, ...], q: int) -> bool:
    """Check every edge, including the edge back to the first date."""
    return len(sites) == len(gaps) and all(
        3 * x + q == y << gap
        for x, y, gap in zip(sites, rotate(sites, 1), gaps, strict=True)
    )


def shifted_row(xs: tuple[int, ...], gaps: tuple[int, ...], q: int, lag: int) -> bool:
    """Check the loss per date and the line condition for coincident slopes."""
    ys = rotate(xs, lag)
    other = rotate(gaps, lag)
    if not closes(xs, gaps, q) or not closes(ys, other, q):
        return False
    common = tuple(gcd(x, y) for x, y in zip(xs, ys, strict=True))
    den = tuple(x // g for x, g in zip(xs, common, strict=True))
    if prod(den) * prod(common) != prod(xs):
        return False
    loss = prod(gcd(den[i], den[j]) for i, j in combinations(range(len(xs)), 2))
    if prod(den) > lcm(*den) * loss:
        return False

    # Evaluate the congruences at the correction points, including date zero.
    for j, (x, y, g) in enumerate(zip(xs, ys, common, strict=True)):
        a, c = gaps[:j], other[:j]
        if (q * correction(a) + 3**j * xs[0]) % g:
            return False
        if (q * correction(c) + 3**j * ys[0]) % g:
            return False
        if max(x, y) != g * max(den[j], y // g):
            return False
    for i, j in combinations(range(len(xs)), 2):
        a, c = gaps[i:j], other[i:j]
        u, v = correction(a), correction(c)
        if u % gcd(xs[i], xs[j]) or v % gcd(ys[i], ys[j]):
            return False
        if ys[i] * xs[j] == xs[i] * ys[j] and sum(a) == sum(c):
            if ys[i] * u != xs[i] * v or j == i + 1:
                return False

    # The increment estimate for (9) applies whenever every site is at least one.
    if min(xs) >= q:
        for level in (2, 4, 8, 16, 32, 64):
            height = [max(x, y) for x, y in zip(xs, ys, strict=True)]
            widths = [6 + a + b for a, b in zip(gaps, other, strict=True)]
            count = sum(h**16 > 1 << level for h in height)
            cost = sum(
                w for w, h in zip(widths, height, strict=True) if h**4 > 1 << level
            )
            if cost > 18 * count:
                return False
    return True


def cycles(checker: Checker, limit: int) -> None:
    """Use every primitive positive gap list up to rotation in the strip."""
    laps = lags = 0
    for p in range(2, limit + 1):
        start = laps
        for total in range(p + 1, 2 * p + 1):
            delta = (1 << total) - 3**p
            if delta <= 0:
                continue
            for cuts in combinations(range(1, total), p - 1):
                gaps = tuple(y - x for x, y in pairwise((0, *cuts, total)))
                if any(rotate(gaps, i) <= gaps for i in range(1, p)):
                    continue
                nums = tuple(correction(rotate(gaps, i)) for i in range(p))
                common = gcd(nums[0], delta)
                xs = tuple(n // common for n in nums)
                q = delta // common
                if not checker.check(
                    f'period {p} gaps {gaps}',
                    len(set(xs)) == p
                    and all(gcd(n, delta) == common for n in nums)
                    and all(gcd(x, 6 * q) == 1 for x in xs)
                    and all(shifted_row(xs, gaps, q, lag) for lag in range(1, p)),
                ):
                    return
                laps += 1
                lags += p - 1
        checker.check(f'nonempty period {p}', laps > start)
    print(f'{laps} primitive laps and {lags} shifts')
    if limit == 7:
        checker.check('complete enumeration through period seven', laps == 645)


def examples(checker: Checker, limit: int) -> None:
    """Replay finite pairs without introducing a closing edge."""
    for n in range(1, limit + 1):
        values = [8 ** (n - j + 1) * 9**j - 1 for j in range(n + 1)]
        x, y = 5 * values[0], 7 * values[0]
        valid = True
        for s in values[1:]:
            first, second = 3 * x + 1, 3 * y + 1
            valid &= (v2(first), v2(second)) == (1, 2)
            x, y = first >> 1, second >> 2
            valid &= gcd(x, y) == 1
            first, second = 3 * x + 1, 3 * y + 1
            valid &= (v2(first), v2(second)) == (2, 1)
            x, y = first >> 2, second >> 1
            valid &= (x, y, gcd(x, y)) == (5 * s, 7 * s, s)
        checker.check(f'two paths of length {2 * n}', valid)

    # The three exponential bases in the octave count in Section 4.
    checker.check(
        'octave exponents below 63/64',
        3**192 < 2**315 and 3**320 < 2**635 and 5**320 < 2**443 * 3**192,
    )


def main() -> int:
    """Check both the cyclic and open-path examples."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cycles(checker, 5 if args.quick else 7)
    examples(checker, 8 if args.quick else 64)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
