"""Test L14603 on every profile source with at most 29 odd rows.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence/main.py
It takes about ten seconds; --quick stops at 17 odd rows and takes about a
second. Integer arithmetic only.

For every K from 2 to 29 (17 with --quick) and every total A with
3^K < 2^A < 4^K and gcd(A, K) = 1, the program decides exactly whether
(A, K) is gap-free: no 0 < j < K and integer b with
0 < b ln 2 - j ln 3 < A ln 2 - K ln 3. For j fixed the least positive
value has b = bitlength(3^j), and it is below the value at (A, K) exactly
when 2^b 3^K < 2^A 3^j.

For each gap-free pair it lists every subset I of {1, ..., K-1} with at
most three interval components, the empty set included, forms
B_t = floor(At/K) - 1_I(At mod K) and B_K = A, keeps the profiles whose
exponents B_(t+1) - B_t are all positive, and checks that
D = 2^A - 3^K does not divide C = sum_t 3^(K-1-t) 2^(B_t). The root label
of the closed source is C/D, and every label is an integer exactly when it
is, so this is the statement that the source is not ordinary. The single
intervals at A = ceil(K log_2 3) are counted separately as the profiles of
L2972.

For the step of the proof that puts the minimum at the root, the program
checks at every gap-free pair that 2^floor(At/K) < 3^t for 0 < t < K, and
at the gap-free pairs with K <= 17 it follows the rational labels of every
positive profile and checks that the root label C/D is the strict least.

A control checks that the test detects an ordinary source: the counts
(A, K) = (2, 1) with I empty give the trivial cycle, C = D = 1.

These are finite cases of clauses (a) and (b). Every larger K rests on the
written proof, L2921, L2972 and L2979.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser


def gap_free(a: int, k: int) -> bool:
    """Decide exactly whether the positive counts (a, k) are gap-free."""
    for j in range(1, k):
        b = (3**j).bit_length()
        if (1 << b) * 3**k < (1 << a) * 3**j:
            return False
    return True


def interval_sets(k: int) -> list[list[tuple[int, int]]]:
    """List the subsets of {1, ..., k-1} with at most three components."""
    points = list(range(1, k))
    ends = [(p, q) for p in points for q in points if p <= q]
    sets: list[list[tuple[int, int]]] = [[]]
    for size in (1, 2, 3):
        for chosen in combinations(ends, size):
            if all(chosen[i][1] + 1 < chosen[i + 1][0] for i in range(size - 1)):
                sets.append(list(chosen))
    return sets


def scan(a: int, k: int) -> tuple[int, int, int, int]:
    """Return counts of profiles, positive ones, ordinary ones, single intervals."""
    d = (1 << a) - 3**k
    floors = [a * t // k for t in range(k + 1)]
    residues = [a * t % k for t in range(k + 1)]
    weight = {
        residues[t]: 3 ** (k - 1 - t) * 2 ** (floors[t] - 1) % d for t in range(1, k)
    }
    base = sum(3 ** (k - 1 - t) * 2 ** floors[t] for t in range(k)) % d
    prefix = [0] * (k + 1)
    for r in range(1, k):
        prefix[r + 1] = (prefix[r] + weight[r]) % d
    # a base exponent one turns nonpositive exactly when it enters I from outside
    risky = [
        (residues[t], residues[t + 1] if t + 1 < k else None)
        for t in range(k)
        if floors[t + 1] - floors[t] == 1
    ]
    total = positive = ordinary = single = 0
    for chosen in interval_sets(k):
        total += 1
        members = set()
        for p, q in chosen:
            members.update(range(p, q + 1))
        if any(nxt in members and cur not in members for cur, nxt in risky):
            continue
        positive += 1
        single += len(chosen) == 1
        removed = sum(prefix[q + 1] - prefix[p] for p, q in chosen)
        if (base - removed) % d == 0:
            ordinary += 1
    return total, positive, ordinary, single


def exponents_positive(a: int, k: int, members: set[int]) -> bool:
    """Recompute the profile exponents directly from the definition."""
    profile = [a * t // k - (a * t % k in members) for t in range(k)] + [a]
    return all(profile[t + 1] > profile[t] for t in range(k))


def root_is_least(a: int, k: int, members: set[int]) -> bool:
    """Check that the root label of the source is its strict least label."""
    profile = [a * t // k - (a * t % k in members) for t in range(k)] + [a]
    exponents = [profile[t + 1] - profile[t] for t in range(k)]
    d = (1 << a) - 3**k
    label = Fraction(sum(3 ** (k - 1 - t) << profile[t] for t in range(k)), d)
    root = label
    for t in range(1, k):
        label = (3 * label + 1) / (1 << exponents[t - 1])
        if not label > root:
            return False
    return (3 * label + 1) / (1 << exponents[-1]) == root


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check L14603.').parse_args()
    chk = Checker()
    kmax = 17 if args.quick else 29
    chk.check('control: (A, K) = (2, 1) with I empty is ordinary', scan(2, 1)[2] == 1)
    pairs = [
        (a, k)
        for k in range(2, kmax + 1)
        for a in range((3**k).bit_length(), 2 * k)
        if gcd(a, k) == 1 and gap_free(a, k)
    ]
    expected = [(5, 3), (8, 5), (27, 17), (46, 29)]
    chk.check(
        f'gap-free pairs with K <= {kmax}: {pairs}',
        pairs == [p for p in expected if p[1] <= kmax],
    )
    for a, k in pairs:
        ceiling = (3**k).bit_length()
        total, positive, ordinary, single = scan(a, k)
        chk.check(
            f'(A, K) = ({a}, {k}): {positive} positive profiles of {total} sets,'
            f' {single} single intervals, none ordinary',
            positive > 0 and ordinary == 0 and a == ceiling,
        )
    # the root is the strict minimum: first the bound used in the proof
    chk.check(
        'gap-free pairs: 2^floor(At/K) < 3^t for 0 < t < K',
        all(1 << (a * t // k) < 3**t for a, k in pairs for t in range(1, k)),
    )
    # then the rational labels of every positive profile with K <= 17
    least, followed = True, 0
    for a, k in pairs:
        if k > 17:
            continue
        for chosen in interval_sets(k):
            members = set()
            for p, q in chosen:
                members.update(range(p, q + 1))
            if exponents_positive(a, k, members):
                followed += 1
                least = least and root_is_least(a, k, members)
    chk.check(
        f'the root label is the strict least at {followed} positive profiles',
        followed > 0 and least,
    )
    # spot check of the positivity shortcut against the definition
    agree = True
    for a, k in pairs[:3]:
        for chosen in interval_sets(k)[:400]:
            members = set()
            for p, q in chosen:
                members.update(range(p, q + 1))
            floors = [a * t // k for t in range(k + 1)]
            residues = [a * t % k for t in range(k + 1)]
            risky = [
                (residues[t], residues[t + 1] if t + 1 < k else None)
                for t in range(k)
                if floors[t + 1] - floors[t] == 1
            ]
            fast = not any(nxt in members and cur not in members for cur, nxt in risky)
            agree = agree and fast == exponents_positive(a, k, members)
    chk.check('the positivity shortcut agrees with the definition on a sample', agree)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
