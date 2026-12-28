"""Check the finite-date steps of the partition law by enumeration.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence/main.py
Allow two minutes. With --quick the run takes a few seconds.

A map (a, b) is x -> 3^a x + b. For a family S of five maps the program
follows the shortcut paths of all maps from every residue u modulo 2^n
and records, at every date, the partition of S into the maps with the
same site and the same adjusted odd count. The full run uses n = 13 and
the quick run n = 9. All arithmetic is exact. The checks are the steps
that the proof takes at finite dates:

- the partition through date 8 is a function of u modulo 2^8;
- partitions only coarsen, and a partition at an earlier date that
  differs from the final one has more blocks than the final one;
- the sites after t steps are 3^P V + c with the stated P and c;
- on each residue r modulo 2^t whose partition has at least three
  blocks, one map from each block gives a restarted family. Its number
  of survivors and its sorted counts at date n - t agree with those of
  the original family at date n;
- the same holds after the restart from the site of least count;
- the elementary bound for the logarithm of a restarted intercept;
- the number of u whose partition is Q at both dates t and n does not
  decrease in t. For a family of three maps and the partition into
  three single maps it does not depend on t.

Last, it prints seeded estimates for four consecutive starts. For each
date n and the partitions into three blocks together it prints
n^(3/2) times the probability and c_3 times the mean product of the
gaps. The theorem and its proof say that each has the same limit. No
check reads these numbers.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from collections.abc import Sequence
from fractions import Fraction

from tools import Checker, evidence_parser

Map = tuple[int, int]
State = tuple[int, int]
Partition = tuple[tuple[int, ...], ...]

FAMILY: tuple[Map, ...] = ((0, 0), (0, 1), (0, 3), (1, 2), (1, -1))
TRIPLE: tuple[Map, ...] = ((0, 0), (0, 1), (1, 2))


def step(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def run(maps: Sequence[Map], u: int, n: int) -> list[tuple[State, ...]]:
    """Return the sites and adjusted counts of all maps at dates 0 to n."""
    states = tuple((3**a * u + b, a) for a, b in maps)
    history = [states]
    for _ in range(n):
        states = tuple((step(x), count + x % 2) for x, count in states)
        history.append(states)
    return history


def partition(states: Sequence[State]) -> Partition:
    """Group the indices with equal states."""
    blocks: dict[State, list[int]] = {}
    for index, state in enumerate(states):
        blocks.setdefault(state, []).append(index)
    return tuple(sorted(tuple(block) for block in blocks.values()))


def refines(fine: Partition, coarse: Partition) -> bool:
    """Say whether every block of fine lies in a block of coarse."""
    return all(any(set(b) <= set(c) for c in coarse) for b in fine)


def survivors(maps: Sequence[Map], n: int) -> Counter[tuple[int, ...]]:
    """Count residues modulo 2^n with no two maps agreeing, by sorted counts."""
    found: Counter[tuple[int, ...]] = Counter()
    for u in range(2**n):
        final = run(maps, u, n)[-1]
        if len(set(final)) == len(maps):
            found[tuple(sorted(count for _, count in final))] += 1
    return found


def check_lifts(chk: Checker) -> None:
    """Check that the partition through date 8 depends on u modulo 2^8 only."""
    ok = True
    for u in range(2**8):
        base = [partition(states) for states in run(FAMILY, u, 8)]
        for h in (1, -1, 12345):
            lifted = run(FAMILY, u + 2**8 * h, 8)
            ok = ok and [partition(states) for states in lifted] == base
    chk.check('partitions through date 8 are functions of u modulo 2^8', ok)


def check_partitions(
    chk: Checker, histories: list[list[tuple[State, ...]]], n: int
) -> None:
    """Check coarsening and the monotone count of a fixed partition."""
    coarsens = True
    finer = True
    both: Counter[tuple[int, Partition]] = Counter()
    for history in histories:
        row = [partition(states) for states in history]
        coarsens = coarsens and all(refines(row[i], row[i + 1]) for i in range(n))
        for date, now in enumerate(row):
            if now == row[n]:
                both[(date, now)] += 1
            else:
                finer = finer and len(now) > len(row[n]) and refines(now, row[n])
    chk.check('partitions coarsen at every step', coarsens)
    chk.check('a different earlier partition has more blocks', finer)
    finals = {q for date, q in both if date == n and len(q) >= 3}
    chk.check(
        'partitions into 3, 4 and 5 blocks occur', {3, 4, 5} == set(map(len, finals))
    )
    chk.check(
        'the count of u with partition Q at t and at n does not decrease in t',
        all(both[(t, q)] <= both[(t + 1, q)] for q in finals for t in range(n)),
    )


def check_restart(
    chk: Checker, histories: list[list[tuple[State, ...]]], n: int, t: int
) -> None:
    """Compare the restarted families at date t with the original family."""
    affine = True
    survive = True
    reduced_ok = True
    bounded = True
    used = 0
    for r in range(2**t):
        at_t = histories[r][t]
        # the sites at date t are 3^P V + c with c the site from r itself
        for v in range(1, 4):
            moved = histories[r + 2**t * v][t] if r + 2**t * v < 2**n else None
            if moved is not None:
                affine = affine and all(
                    y == 3**p * v + c and q == p
                    for (c, p), (y, q) in zip(at_t, moved, strict=True)
                )
        blocks = partition(at_t)
        if len(blocks) < 3:
            continue
        used += 1
        firsts = [block[0] for block in blocks]
        direct: Counter[tuple[int, ...]] = Counter()
        for v in range(2 ** (n - t)):
            final = histories[r + 2**t * v][n]
            chosen = [final[i] for i in firsts]
            if len(set(chosen)) == len(chosen):
                direct[tuple(sorted(count for _, count in chosen))] += 1
        family = [(at_t[i][1], at_t[i][0]) for i in firsts]
        survive = survive and survivors(family, n - t) == direct
        least, base = min(family)
        reduced = [(p - least, c - 3 ** (p - least) * base) for p, c in family]
        shifted: Counter[tuple[int, ...]] = Counter()
        for counts, number in survivors(reduced, n - t).items():
            shifted[tuple(count + least for count in counts)] += number
        reduced_ok = reduced_ok and shifted == direct
        for g, intercept in reduced:
            square = Fraction(abs(intercept), 1 + 3**g)
            bounded = bounded and 2 + abs(intercept) <= 2 * 3**g * (1 + square)
    chk.check(f'the sites at date {t} are 3^P V + c', affine)
    chk.check(f'some residue modulo 2^{t} keeps at least three blocks', used > 0)
    chk.check(f'restarted families at date {t} have the same survivors', survive)
    chk.check(f'so do the families restarted from the least count at {t}', reduced_ok)
    chk.check(f'the intercept bound holds for the families at date {t}', bounded)


def check_triple(chk: Checker, n: int) -> None:
    """Check that the count for three single maps does not depend on t."""
    single: Partition = ((0,), (1,), (2,))
    totals = [0] * (n + 1)
    for u in range(2**n):
        history = run(TRIPLE, u, n)
        if partition(history[n]) == single:
            for t in range(n + 1):
                totals[t] += partition(history[t]) == single
    chk.check(
        'for three maps kept apart the count does not depend on t',
        totals[n] > 0 and len(set(totals)) == 1,
    )


def observe(runs: int, top: int, seed: int) -> None:
    """Print seeded estimates for the four starts u, u+1, u+2, u+3."""
    rng = random.Random(seed)
    dates = [2**k for k in range(6, top + 1, 2)]
    number = dict.fromkeys(dates, 0)
    product = dict.fromkeys(dates, 0)
    for _ in range(runs):
        # sites 3^p z + w for a fresh fair input z; equal states are merged
        states = {(0, b) for b in range(4)}
        date = 0
        for n in dates:
            while date < n and len(states) >= 3:
                bit = rng.getrandbits(1)
                following = set()
                for p, w in states:
                    x = w + 3**p if bit else w
                    following.add((p + 1, (3 * x + 1) // 2) if x % 2 else (p, x // 2))
                least, base = min(following)
                states = {
                    (p - least, w - 3 ** (p - least) * base) for p, w in following
                }
                date += 1
            if len(states) < 3:
                break
            if len(states) == 3:
                low, middle, high = sorted(p for p, _ in states)
                number[n] += 1
                product[n] += 8 * (middle - low) * (high - middle) * (high - low)
    c_3 = 1 / (4 * math.sqrt(math.pi))
    print(f'  starts u, u+1, u+2, u+3, three blocks, {runs} seeded runs (no check):')
    for n in dates:
        print(
            f'    date {n}: {number[n]} cases, scaled probability'
            f' {n**1.5 * number[n] / runs:.0f}, c_3 times mean product'
            f' {c_3 * product[n] / runs:.0f}'
        )


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check the partition law.').parse_args()
    chk = Checker()
    n = 9 if args.quick else 13
    check_lifts(chk)
    histories = [run(FAMILY, u, n) for u in range(2**n)]
    check_partitions(chk, histories, n)
    for t in (2, 4) if args.quick else (2, 5, 8):
        check_restart(chk, histories, n, t)
    check_triple(chk, n)
    observe(500 if args.quick else 20000, 10 if args.quick else 14, 20261224)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
