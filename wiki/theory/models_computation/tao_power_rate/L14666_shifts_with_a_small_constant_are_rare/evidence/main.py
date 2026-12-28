"""Check the finite steps behind the count of shifts with a small constant.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence/main.py
Allow two minutes. With --quick the run takes a few seconds.

The paths of x and x + k are followed for w steps, for every x modulo 2^w and
every k in [2^w, 2^(w+1)). With exact arithmetic the program checks:

- the number of dates with different parities is exactly binomial over all
  pairs (x, k);
- the mean gap over all pairs is w binom(2w, w)/4^w;
- for every single k and every m <= w, the mean gap is at least E|S_m| less
  the square root of 4 m Pr(fewer than m moves);
- the bounds for E|S_m| used in the proof;
- the entropy bound for the binomial sum at mu = 1/4, by integer powers.

It then prints the bound for the proportion of exceptional shifts at some
lengths. The constant L(0, k) itself is a limit and is not computed.
"""

from __future__ import annotations

import math
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def parities(x: int, w: int) -> list[int]:
    """Return the first w parities of the shortcut path of x."""
    word = []
    for _ in range(w):
        bit = x % 2
        word.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return word


def mean_walk(m: int) -> Fraction:
    """Return the exact mean of |S_m| for the simple symmetric walk."""
    q = (m + 1) // 2
    return Fraction(2 * q * comb(2 * q, q), 4**q)


def check_shells(chk: Checker, widths: range) -> None:
    """Enumerate all starts and all shifts of one dyadic shell."""
    binomial = True
    mean = True
    single = True
    for w in widths:
        size = 2**w
        words = [parities(x, w) for x in range(2 * size + size)]
        moves_all = [0] * (w + 1)
        gap_all = 0
        for k in range(size, 2 * size):
            moves = [0] * (w + 1)
            gap = 0
            for x in range(size):
                first, second = words[x], words[x + k]
                moves[sum(p != q for p, q in zip(first, second, strict=True))] += 1
                gap += abs(sum(second) - sum(first))
            for i, count in enumerate(moves):
                moves_all[i] += count
            gap_all += gap
            below = 0
            for m in range(w + 1):
                loss = mean_walk(m) - Fraction(gap, size)
                single = single and (
                    loss <= 0 or loss**2 <= Fraction(4 * m * below, size)
                )
                below += moves[m]
        binomial = binomial and moves_all == [size * comb(w, i) for i in range(w + 1)]
        mean = mean and Fraction(gap_all, size**2) == Fraction(w * comb(2 * w, w), 4**w)
    chk.check('the move count over a shell is exactly binomial', binomial)
    chk.check('the mean gap over a shell is w binom(2w, w)/4^w', mean)
    chk.check('each shift satisfies the comparison with a fixed walk', single)


def check_walk(chk: Checker, limit: int) -> None:
    """Check the two bounds of E|S_m| with rational bounds for pi."""
    lower = True
    upper = True
    for m in range(limit + 1):
        value = mean_walk(m)
        lower = lower and (value + 1) ** 2 >= Fraction(2 * m * 106, 333)
        upper = upper and value**2 <= Fraction(2 * (m + 1) * 113, 355)
    chk.check('E|S_m| >= sqrt(2m/pi) - 1', lower)
    chk.check('E|S_m| <= sqrt(2(m+1)/pi)', upper)


def check_entropy(chk: Checker, limit: int) -> None:
    """Check the binomial sum at mu = 1/4, where 2^(4 H) = 256/27."""
    entropy = True
    nested = True
    for r in range(1, limit + 1):
        full = sum(comb(r, i) for i in range(r // 4 + 1))
        entropy = entropy and full**4 * 27**r <= 256**r
        if r <= 60:
            top = -(-r // 4)
            total = sum(comb(w, i) for w in range(r) for i in range(top))
            nested = nested and total <= r * full
    chk.check('the binomial sum up to r/4 obeys the entropy bound', entropy)
    chk.check('the shells together are bounded by r such sums', nested)


def display() -> None:
    """Print the bound r^2 2^(-r(1 - H(mu))) for some lengths."""
    print('  bound for the proportion of shifts below sqrt(2 mu r/pi) - 3:')
    for r in (256, 1024, 4096):
        for mu in (0.25, 0.4):
            entropy = -mu * math.log2(mu) - (1 - mu) * math.log2(1 - mu)
            exponent = 2 * math.log10(r) - r * (1 - entropy) * math.log10(2)
            level = math.sqrt(2 * mu * r / math.pi) - 3
            size = f'10^{exponent:.1f}' if exponent < 0 else 'no information'
            print(f'    r={r} mu={mu}: level {level:.2f}, proportion {size}')


def main() -> int:
    """Run every finite check, then print the bounds."""
    args = evidence_parser(__doc__ or 'Check the rare shifts.').parse_args()
    chk = Checker()
    check_shells(chk, range(1, 8 if args.quick else 11))
    check_walk(chk, 200 if args.quick else 1000)
    check_entropy(chk, 100 if args.quick else 400)
    display()
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
