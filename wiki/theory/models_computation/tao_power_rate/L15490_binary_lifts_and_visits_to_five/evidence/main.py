"""Exact finite checks for binary lifts, cells and character sums.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence/main.py
Uses the repository tools and Python integers, taking a few seconds.
Full mode tests prefixes through 10 and Fourier lengths through 32.
Quick mode stops at 7 and 8. Neither mode tests limits, prime inputs
or a trajectory known to miss one forever.
"""

from __future__ import annotations

from math import comb

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Take one shortcut step, allowing zero for the prefix calculation."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def advance(n: int, k: int) -> tuple[int, int]:
    """Return the site and count of odd departures at date k."""
    count = 0
    for _ in range(k):
        count += n % 2
        n = step(n)
    return n, count


def check_lifts(check: Checker, limit: int) -> None:
    """Compare lifted rows with direct iteration and a finite visit clock."""
    entries = set()
    samples = 0
    for k in range(1, limit + 1):
        counts = [0] * (k + 1)
        for a in range(2**k):
            site, odds = advance(a, k)
            if site >= 2 * 3**odds:
                raise ValueError(('prefix offset', k, a))
            counts[odds] += 1
            for x in range(6, 15):
                lifted = 2**k * x + a
                endpoint = 3**odds * x + site
                if advance(lifted, k) != (endpoint, odds):
                    raise ValueError(('lifted row', k, a, x))
                # All visit clocks through k+40 agree if the first dates agree.
                first = None
                entry = None
                n = lifted
                for date in range(k + 41):
                    if n == 5:
                        first = date
                        break
                    n = step(n)
                n = endpoint
                for date in range(k, k + 41):
                    if n <= 5:
                        entries.add(n)
                        if n == 5:
                            entry = date
                        if n == 3 and date < k + 40:
                            entry = date + 1
                        break
                    n = step(n)
                if entry != first:
                    raise ValueError(('clock from first entry', k, a, x))
                samples += 1
        if counts != [comb(k, j) for j in range(k + 1)]:
            raise ValueError(('binomial counts', k, counts))
    check.check('lifted sites, counts and clocks', {3, 4, 5} <= entries, str(samples))


def check_survival(check: Checker) -> None:
    """Compare two lifts of every finer residue for seven prefix lengths."""
    merged = 0
    survivors = 0
    for k in range(1, 8):
        for a in range(2**k):
            for u in range(16):
                outcomes = set()
                for x in (u + 16, u + 32):
                    outcomes.add(
                        advance(2**k * x + a, k + 4) == advance(2**k * x + 1, k + 4)
                    )
                if len(outcomes) != 1:
                    raise ValueError(('survival on finer class', k, a, u))
                if outcomes.pop():
                    merged += 1
                else:
                    survivors += 1
    check.check('merger determined by the finer residue', merged > 0 and survivors > 0)


def check_cells(check: Checker) -> None:
    """Check all ten-bit inputs split into three successive cell words."""
    sizes = []
    for numerator in range(8):
        words = set()
        for w in range(2**10):
            parts = []
            for a, length in ((0, 4), (4, 2), (6, 4)):
                site = 3 ** (a // 2) * (8 * w + numerator) // (8 * 2**a)
                parts.append(site % 2**length)
            words.add(tuple(parts))
        sizes.append(len(words))
    check.check(
        'cell permutation at eight fixed fractions', sizes == [2**10] * 8, str(sizes)
    )


def check_parseval(check: Checker, limit: int) -> None:
    """Sum squared character factors exactly at dyadic roots of unity."""
    # On units modulo 16 use the character trivial at -1 with value i at 5.
    phase = {(sign * 5**j) % 16: j for j in range(4) for sign in (1, -1)}
    cases = 0
    for s in range(1, 6):
        w = 2**s
        for e in range(limit + 1):
            if s + e < 4:
                continue
            n = 2**e
            order = max(n, 4)
            for c in range(1, w, 2):
                # Accumulate the squared modulus at every frequency as a
                # polynomial at a primitive root of dyadic order, then use
                # z^(order/2) = -1. The Fourier coefficients are unnormalized.
                total = [0] * (order // 2)
                for a in range(n):
                    powers = [
                        (a * v * (order // n) - phase[(c + w * v) % 16] * (order // 4))
                        % order
                        for v in range(n)
                    ]
                    for left in powers:
                        for right in powers:
                            sign, index = divmod((left - right) % order, order // 2)
                            total[index] += 1 - 2 * sign
                if total != [n**2] + [0] * (order // 2 - 1):
                    raise ValueError(('dyadic Parseval', w, n, c))
                cases += 1
    check.check('character factors on prescribed classes', cases > 0, str(cases))


def main() -> int:
    """Run all four checks, reducing the ranges when requested."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    if args.quick:
        print('Quick mode checks k through 7 and dyadic factors of length through 8.')
    check_lifts(check, 7 if args.quick else 10)
    check_survival(check)
    check_cells(check)
    check_parseval(check, 3 if args.quick else 5)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
