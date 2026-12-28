"""Check the averaging identity behind the window mean and a control map.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence/main.py
Allow one minute. With --quick the run takes a few seconds.

All checks use exact arithmetic. For the map T(2x)=x, T(2x+1)=3x+2 and
for its control x/2, (3x-1)/2:

- for each m the sum of |J_m(u+k) - J_m(u)| over all residues u, k modulo
  2^m equals m times the central binomial coefficient C(2m, m). Here
  m <= 9, or m <= 6 with --quick, and u+k is not reduced;
- the mean of |J_m(u+k) - J_m(u)| over u modulo 2^m does not decrease
  in m for shifts 1 <= k <= 32, with m <= 12, or m <= 9 with --quick;
- 4 m C(2m, m)^2 >= 16^m for 1 <= m <= 400, the inequality that turns the
  identity into a lower bound of order sqrt(m).

For the control map, whose three known cycles pass through 1, 5 and 17,
each start is labeled by the cycle that its complete trajectory reaches:

- every start in the table reaches one of the three cycles;
- whenever n and n+i have coalesced by date 40, their labels are equal,
  for n <= 2^13 and i < 32, or n <= 2^10 with --quick.

Last, for the control map the program prints the mean proportion of
unequal labels in windows n, ..., n+K-1 and this number times
sqrt(log_2 X / log_2 K). The theorem is not proved for that map, and no
check reads these numbers.
"""

from __future__ import annotations

import math

from tools import Checker, evidence_parser

CYCLE_MINIMA = (1, 5, 17)


def step(x: int, sign: int) -> int:
    """Apply the shortcut map of 3x + sign."""
    return x // 2 if x % 2 == 0 else (3 * x + sign) // 2


def odd_counts(limit: int, m: int, sign: int) -> list[int]:
    """Count the odd sites before date m for every start below limit."""
    counts = []
    for start in range(limit):
        x = start
        count = 0
        for _ in range(m):
            count += x % 2
            x = step(x, sign)
        counts.append(count)
    return counts


def check_average(chk: Checker, top: int, sign: int) -> None:
    """Check the exact sum over all pairs of residues."""
    ok = True
    for m in range(1, top + 1):
        size = 2**m
        # the unreduced sum u + k stays below 2^(m+1)
        counts = odd_counts(2 * size, m, sign)
        total = sum(
            abs(counts[u + k] - counts[u]) for u in range(size) for k in range(size)
        )
        ok = ok and total == m * math.comb(2 * m, m)
    chk.check(f'3x{sign:+d}: sums over u, k modulo 2^m equal m C(2m, m)', ok)


def check_monotone(chk: Checker, top: int, sign: int) -> None:
    """Check that the mean absolute gap of a shift does not decrease."""
    shifts = range(1, 33)
    # integer sums over u modulo 2^m; the means are these divided by 2^m
    before = dict.fromkeys(shifts, 0)
    ok = True
    for m in range(1, top + 1):
        size = 2**m
        counts = odd_counts(size + 33, m, sign)
        for k in shifts:
            total = sum(abs(counts[u + k] - counts[u]) for u in range(size))
            ok = ok and total >= 2 * before[k]
            before[k] = total
    chk.check(f'3x{sign:+d}: mean gaps of shifts through 32 do not decrease', ok)


def control_labels(limit: int) -> list[int]:
    """Label the starts 1 to limit of 3x-1 by cycle; zero marks a failure."""
    cycle: dict[int, int] = {}
    for minimum in CYCLE_MINIMA:
        x = minimum
        while x not in cycle:
            cycle[x] = minimum
            x = step(x, -1)
    labels = [0] * (limit + 1)
    for start in range(1, limit + 1):
        x = start
        # a site below the start has its label already
        while x >= start and x not in cycle:
            x = step(x, -1)
        labels[start] = cycle[x] if x in cycle else labels[x]
    return labels


def check_labels(chk: Checker, labels: list[int], starts: int) -> None:
    """Check that coalesced starts of the control map have one label."""
    chk.check('3x-1: every start in the table reaches a known cycle', all(labels[1:]))
    states = [(0, 0)]
    for start in range(1, starts + 32):
        x = start
        count = 0
        for _ in range(40):
            count += x % 2
            x = step(x, -1)
        states.append((x, count))
    coalesced = 0
    ok = True
    for n in range(1, starts + 1):
        for i in range(1, 32):
            if states[n] == states[n + i]:
                coalesced += 1
                ok = ok and labels[n] == labels[n + i]
    chk.check('3x-1: coalesced starts have equal labels', ok and coalesced > 0)


def observe(labels: list[int], bits: int) -> None:
    """Print mean proportions of unequal labels in windows of the control map."""
    limit = 2**bits
    print(f'  3x-1, n <= 2^{bits}, mean proportion of unequal labels (no check):')
    differing = 0
    for i in range(1, 64):
        differing += sum(labels[n] != labels[n + i] for n in range(1, limit + 1))
        if i + 1 in (4, 8, 16, 32, 64):
            size = i + 1
            proportion = differing / (limit * i)
            scale = math.sqrt(bits / math.log2(size))
            print(f'    K = {size}: {proportion:.4f}, scaled {proportion * scale:.4f}')


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check the window mean.').parse_args()
    chk = Checker()
    for sign in (1, -1):
        check_average(chk, 6 if args.quick else 9, sign)
        check_monotone(chk, 9 if args.quick else 12, sign)
    chk.check(
        '4 m C(2m, m)^2 >= 16^m for m through 400',
        all(4 * m * math.comb(2 * m, m) ** 2 >= 16**m for m in range(1, 401)),
    )
    bits = 13 if args.quick else 18
    labels = control_labels(2**bits + 64)
    check_labels(chk, labels, 2**10 if args.quick else 2**13)
    observe(labels, bits)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
