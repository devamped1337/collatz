"""Test L14607 on the small members of its three families.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/evidence/main.py
It takes about five seconds; --quick uses smaller parameters and takes
under a second. Integer arithmetic only.

A positive exponent word w with K letters, total A and D = 2^A - 3^K > 0 is
the word of an ordinary positive cycle exactly when D divides
C(w) = sum_(i<K) 3^(K-1-i) 2^(S_i), S_i the sum of the first i letters:
C(w)/D is the root label, and the later labels are integers when it is.
The program builds each word from its definition and checks that D does
not divide C(w):

- (a) the single-loop words UV of L11669, for u + v + w <= 60 (12 with
  --quick);
- (b) the three-block words W of L11673, for coprime s, p > 0 with
  s + p <= 70 (20 with --quick), every cut 0 < c < s and D > 0;
- (c) the antiperiod words UV of L11668 with s loops (0, 0, 4) and p loops
  (0, 0, 8) in the rotation order of L11674, for coprime s, p > 0 with
  s + p <= 40 (10 with --quick) and H = 2^R - 3^t > 0, with the rotation
  index j running over 0, ..., s+p-1 and over 1, ..., s+p.

For the three-block words with s + p <= 26 (14 with --quick) it also
checks that a word has no rising block, a segment of h shortcut steps with
J odd steps and 3^J > 3 * 2^h, exactly when c <= 3p, s - c <= 3p and
s <= 5p: the members that the paper's lemma on rising blocks on cycles
already excludes.

It also checks the counts (t, R) of each half against the formulas in the
statements, the floor comparisons 2^24 > 330750, 12276 >= 1636,
12276 >= 2 * 200 and 12276 >= 2 * 818, and the slope comparison
(3 * 330750 + 1)^5 < 2^8 * 330750^5 of clause (c).

These are finite cases. Every larger member rests on the written proof,
L11669, L11673, L11674, L13628 and L14600.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser


def carry(word: list[int]) -> int:
    """Return sum_i 3^(K-1-i) 2^(S_i) for an exponent word."""
    k = len(word)
    total, prefix = 0, 0
    for i, e in enumerate(word):
        total += 3 ** (k - 1 - i) << prefix
        prefix += e
    return total


def ordinary(word: list[int]) -> bool:
    """Decide whether a positive word with D > 0 is an ordinary cycle word."""
    d = (1 << sum(word)) - 3 ** len(word)
    return d > 0 and carry(word) % d == 0


def halves(loops: list[tuple[int, int, int]]) -> tuple[list[int], list[int]]:
    """Return the halves U and V of the antiperiod word of L11668."""
    u_half, v_half = [1, 1, 3], [5, 1, 1]
    for u, v, w in loops:
        u_half += [2] * (u + 1) + [5] + [1] * v + [4] + [1] * (w + 3) + [2, 1]
        v_half += [2] * u + [3] + [1] * (v + 2) + [2, 5] + [1] * w + [3, 1, 1]
    return [*u_half, 2, 1, 3], [*v_half, 1, 1, 2]


def check_single_loop(chk: Checker, bound: int) -> None:
    """Clause (a): the single-loop family of L11669."""
    tested = hits = bad_counts = 0
    for total in range(bound + 1):
        for u in range(total + 1):
            for v in range(total - u + 1):
                w = total - u - v
                first, second = halves([(u, v, w)])
                t, r = u + v + w + 14, 2 * u + v + w + 28
                if (len(first), sum(first), len(second), sum(second)) != (t, r, t, r):
                    bad_counts += 1
                if (1 << r) <= 3**t:
                    continue
                tested += 1
                hits += ordinary(first + second)
    chk.check(f'(a) half counts of L11669 for u + v + w <= {bound}', bad_counts == 0)
    chk.check(
        f'(a) {tested} single-loop words with H > 0, none ordinary',
        tested > 0 and hits == 0,
    )


def check_intervals(chk: Checker, bound: int) -> None:
    """Clause (b): the three-block family of L11673."""
    tested = hits = 0
    for n in range(2, bound + 1):
        for s in range(1, n):
            p = n - s
            if gcd(s, p) != 1:
                continue
            for c in range(1, s):
                word: list[int] = []
                for j in range(n):
                    v = j * p % n
                    word += [1, 2] if v < c else [2, 1] if v < s else [2, 3]
                if (1 << (3 * s + 5 * p)) <= 3 ** (2 * s + 2 * p):
                    continue
                tested += 1
                hits += ordinary(word)
    chk.check(
        f'(b) {tested} three-block words with s + p <= {bound}, none ordinary',
        tested > 0 and hits == 0,
    )


def has_rising_block(word: list[int]) -> bool:
    """Decide whether the cyclic shortcut parity word of an exponent word has a rising block."""
    bits: list[int] = []
    for e in word:
        bits += [1] + [0] * (e - 1)
    n = len(bits)
    for start in range(n):
        ones = 0
        for h in range(1, n):
            ones += bits[(start + h - 1) % n]
            if 3**ones > 3 << h:
                return True
    return False


def check_rising(chk: Checker, bound: int) -> None:
    """Clause (b): the members without a rising block are c <= 3p, s - c <= 3p, s <= 5p."""
    tested = without = mismatches = 0
    for n in range(2, bound + 1):
        for s in range(1, n):
            p = n - s
            if gcd(s, p) != 1 or (1 << (3 * s + 5 * p)) <= 3 ** (2 * s + 2 * p):
                continue
            for c in range(1, s):
                word: list[int] = []
                for j in range(n):
                    v = j * p % n
                    word += [1, 2] if v < c else [2, 1] if v < s else [2, 3]
                tested += 1
                rising = has_rising_block(word)
                without += not rising
                mismatches += rising == (c <= 3 * p and s - c <= 3 * p and s <= 5 * p)
    chk.check(
        f'(b) {tested} words with s + p <= {bound}: {without} without a rising block, '
        'exactly those with c <= 3p, s - c <= 3p, s <= 5p',
        tested > without > 0 and mismatches == 0,
    )


def check_antiperiod(chk: Checker, bound: int) -> None:
    """Clause (c): the two-type rotation family of L11674."""
    tested = hits = bad_counts = 0
    for n in range(2, bound + 1):
        for s in range(1, n):
            p = n - s
            if gcd(s, p) != 1:
                continue
            t, r = 6 + 12 * s + 16 * p, 11 + 21 * s + 25 * p
            if (1 << r) <= 3**t:
                continue
            for start in (0, 1):
                loops = [
                    (0, 0, 4) if j * p % n < s else (0, 0, 8)
                    for j in range(start, start + n)
                ]
                first, second = halves(loops)
                if (len(first), sum(first), len(second), sum(second)) != (t, r, t, r):
                    bad_counts += 1
                tested += 1
                hits += ordinary(first + second)
    chk.check(f'(c) half counts of L11674 for s + p <= {bound}', bad_counts == 0)
    chk.check(
        f'(c) {tested} antiperiod words with H > 0, none ordinary',
        tested > 0 and hits == 0,
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check L14607.').parse_args()
    chk = Checker()
    chk.check('2^24 > 330750', 2**24 > 330750)
    chk.check(
        'slope: (3 * 330750 + 1)^5 < 2^8 * 330750^5',
        (3 * 330750 + 1) ** 5 < 2**8 * 330750**5,
    )
    chk.check('12276 >= 1636', 12276 >= 1636)
    chk.check('12276 >= 2 * 200 and 12276 >= 2 * 818', 12276 >= 400 and 12276 >= 1636)
    chk.check('control: the word (2) of the trivial cycle is ordinary', ordinary([2]))
    check_single_loop(chk, 12 if args.quick else 60)
    check_intervals(chk, 20 if args.quick else 70)
    check_rising(chk, 14 if args.quick else 26)
    check_antiperiod(chk, 10 if args.quick else 40)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
