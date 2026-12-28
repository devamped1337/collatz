"""Check the finite steps behind the local-time formula for the pair constant.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence/main.py
Allow one minute. With --quick the run takes a few seconds.

A pair (a, I) stands for the two starts u and 3^a u + I. The program checks,
with exact integers and fractions:

- the transition of (a, I) under one bit against the two integer paths;
- the bounds on the normalized intercept |I|/3^a after one step;
- the inequality behind the constant 5 in the collapse date;
- by complete enumeration of the first bits, that the mean gap at the
  collapse date, cut at a fixed date, is the initial gap plus the mean number
  of departures from a tie, and that the mean square of the displacement of
  the signed gap is the mean number of moves;
- on the integer paths themselves, that the first j bits decide whether the
  count gap changes at date j, and that the two signs are equally likely;
- the elementary inequality for sqrt(x^2 + t) on a rational grid;
- the example that shows the exponents of the comparison lemma are sharp.

It does not check the bound on departures after the collapse date, which the
proof takes from the manuscript, or any limit.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser

Pair = tuple[int, int]

STARTS: tuple[Pair, ...] = (
    (0, 12345),
    (0, 4096),
    (0, 99991),
    (0, -2560),
    (2, -777),
    (3, 5000),
    (1, 6),
)


def shortcut(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def successors(pair: Pair) -> tuple[Pair, Pair]:
    """Return the pairs after one step for lower parity 0 and 1."""
    a, i = pair
    if i % 2 == 0:
        return ((a, i // 2), (a, (3 * i + 1 - 3**a) // 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) // 2), (a - 1, (i - 3 ** (a - 1)) // 2))
    return ((1, (3 * i + 1) // 2), (1, (1 - 3 * i) // 2))


def collapsed(pair: Pair) -> bool:
    """Return whether the normalized intercept is at most five."""
    return abs(pair[1]) <= 5 * 3 ** pair[0]


def check_transition(chk: Checker) -> None:
    """Compare the transition with two integer paths and bound the ratio."""
    paths = True
    upper = True
    lower = True
    for a in range(4):
        for i in range(-60, 61):
            ratio = Fraction(abs(i), 3**a)
            for low in range(-8, 24):
                high = 3**a * low + i
                bit = low % 2
                b, j = successors((a, i))[bit]
                x, y = shortcut(high), shortcut(low)
                gap = a + high % 2 - bit
                if gap < 0:
                    x, y = y, x
                paths = paths and b == abs(gap) and x == 3**b * y + j
            for bit, (b, j) in enumerate(successors((a, i))):
                after = Fraction(abs(j), 3**b)
                factor = Fraction(3**bit, 2)
                tie = a == 0 and i % 2 == 1
                kept = Fraction(1, 2) if tie else factor
                upper = upper and after <= factor * ratio + Fraction(1, 2)
                lower = lower and after >= kept * ratio - Fraction(1, 2)
    chk.check('the transition of (a, I) agrees with two integer paths', paths)
    chk.check('the normalized intercept obeys the upper recursion', upper)
    chk.check('the normalized intercept obeys the lower recursion', lower)
    chk.check(
        'the product (1 + 1/5)(1 + 1/15) is below 4/3',
        Fraction(6, 5) * Fraction(16, 15) < Fraction(4, 3),
    )


def check_stopped(chk: Checker, depth: int) -> None:
    """Check the stopped identities by a complete count over the first bits."""
    first = True
    second = True
    signs = True
    print(f'  mean gap at the collapse date cut at {depth}:')
    for start in STARTS:
        # state: pair, signed displacement of the gap, with the number of words
        states = {(start, start[0]): 1}
        departures = 0
        moves = 0
        stopped: dict[int, int] = {}
        for j in range(depth):
            weight = 2 ** (depth - j)
            following: dict[tuple[Pair, int], int] = {}
            for (pair, signed), count in states.items():
                if collapsed(pair):
                    stopped[signed] = stopped.get(signed, 0) + count * weight
                    continue
                moving = pair[1] % 2 == 1
                moves += moving * count * weight
                departures += (moving and pair[0] == 0) * count * weight
                for bit, image in enumerate(successors(pair)):
                    if not moving:
                        after = signed
                    elif signed > 0:
                        after = signed + 1 - 2 * bit
                    elif signed < 0:
                        after = signed - 1 + 2 * bit
                    else:
                        after = 1 - 2 * bit
                    if signed < 0 and after == 0:
                        image = (0, -image[1])
                    signs = signs and abs(after) == image[0]
                    key = (image, after)
                    following[key] = following.get(key, 0) + count
            states = following
        for (_, signed), count in states.items():
            stopped[signed] = stopped.get(signed, 0) + count
        total = 2**depth
        mean = Fraction(sum(abs(s) * c for s, c in stopped.items()), total)
        square = Fraction(
            sum((s - start[0]) ** 2 * c for s, c in stopped.items()), total
        )
        first = first and mean == start[0] + Fraction(departures, total)
        second = second and square == Fraction(moves, total)
        print(f'    pair {start}: {float(mean):.4f}')
    chk.check('the mean stopped gap counts the departures from a tie', first)
    chk.check('the mean squared displacement counts the moves', second)
    chk.check('the signed gap and the pair stay consistent', signs)


def check_fair_moves(chk: Checker, depth: int) -> None:
    """Check on integer paths that each move is announced and has a fair sign."""
    ok = True
    for a, i in STARTS:
        # displacement of the signed gap at every date, for every residue
        rows = []
        for u in range(2**depth):
            x, y, gap = 3**a * u + i, u, a
            row = [gap]
            for _ in range(depth):
                gap += x % 2 - y % 2
                x, y = shortcut(x), shortcut(y)
                row.append(gap)
            rows.append(row)
        for j in range(depth):
            for u in range(2**j):
                steps = [rows[v][j + 1] - rows[v][j] for v in (u, u + 2**j)]
                ok = ok and rows[u][j] == rows[u + 2**j][j]
                ok = ok and sorted(steps) in ([0, 0], [-1, 1])
    chk.check('each move is known one bit ahead and its sign is fair', ok)


def check_root(chk: Checker) -> None:
    """Check sqrt(x^2 + t) <= |x| + t/(2 b) + (b/2) 1{|x| < b} by squares."""
    ok = True
    for x in range(0, 41):
        for t in range(0, 200, 7):
            for b in range(1, 41):
                bound = x + Fraction(t, 2 * b) + (Fraction(b, 2) if x < b else 0)
                ok = ok and bound**2 >= x * x + t
    chk.check('the inequality for the square root holds on the grid', ok)


def check_sharpness(chk: Checker, sizes: tuple[int, ...]) -> None:
    """Compute the example that leaves a strip after n steps."""
    delay = True
    gain = True
    print('  walk of n steps, then exit from (-b, b) if inside:')
    for n in sizes:
        root = 1
        while (root + 1) ** 2 <= n:
            root += 1
        cube = 1
        while (cube + 1) ** 3 <= n:
            cube += 1
        for b in sorted({2, cube - cube % 2, root - root % 2} - {0}):
            extra = Fraction(0)
            more = Fraction(0)
            for j in range(-b + 2, b, 2):
                mass = Fraction(comb(n, (n + j) // 2), 2**n)
                extra += mass * (b * b - j * j)
                more += mass * (b - abs(j))
            delay = delay and extra**2 * n <= b**6
            gain = gain and 64 * more**2 * n >= b**4
            print(f'    n={n} b={b}: delay {float(extra):.3f}, gain {float(more):.3f}')
    chk.check('the mean delay is at most b^3/sqrt(n)', delay)
    chk.check('the gain in the mean absolute value is at least b^2/(8 sqrt(n))', gain)


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check the local-time formula.').parse_args()
    chk = Checker()
    check_transition(chk)
    check_stopped(chk, 14 if args.quick else 20)
    check_fair_moves(chk, 8 if args.quick else 12)
    check_root(chk)
    check_sharpness(chk, (64, 1024) if args.quick else (4, 64, 1024, 16384))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
