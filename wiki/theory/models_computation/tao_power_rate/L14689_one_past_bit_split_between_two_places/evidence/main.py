"""Check the entropy identity at the real place and the 3-adic approach.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/evidence/main.py
Allow one minute. With --quick the depths are smaller and the run takes a few
seconds.

Real place. Let U be uniform on [0, 1] and let Y_n be the image of U under n
branches chosen by fair bits, the last applied chosen by b_1. The law of Y_n has
a step density whose breakpoints are multiples of 2^(-n). With h_n its
differential entropy, the change of variables on the proof page gives
I(b_1; Y_n) = 1 - (log_2 3)/2 + h_n - h_(n-1). The breakpoints, the heights and
the total mass are integers and are exact. The logarithms are floating point,
with margins far above rounding.

3-adic place. Let V be the ternary value of the fair past. The law p_k of V
modulo 3^k satisfies p_k(v) = p_k(2v)/2 + p_(k-1)((2v-1)/3)/2, the last term only
for v = 2 modulo 3. The program solves this along the cycle of doubling on the
units. In fractions it checks that p_k is a positive probability on the units,
that p_k projects to p_(k-1), and that p_k agrees with a count over all words of
a fixed length up to the exact probability that the word has fewer than k ones.
In floating point it checks the identity on file in L15046, that the entropy of
b_1 given V modulo 3^k is 1 - (H_k - H_(k-1))/2 with H_k the entropy of p_k. The
values decrease with k and stay above 1 - (log_2 3)/2.

Last, a seeded sample of real values gives a binned estimate of the entropy of
b_1 given the real value, beside (log_2 3)/2. No check reads it.
"""

from __future__ import annotations

import random
from collections.abc import Sequence
from fractions import Fraction
from itertools import pairwise, product
from math import fsum, log2

from tools import Checker, evidence_parser

THETA = log2(3)


def exact_laws(k_max: int) -> list[dict[int, Fraction]]:
    """Return the exact laws of V modulo 3^k for 0 <= k <= k_max."""
    half = Fraction(1, 2)
    laws = [{0: Fraction(1)}]
    for k in range(1, k_max + 1):
        q, previous = 3**k, laws[-1]
        cycle = [1]
        while (v := 2 * cycle[-1] % q) != 1:
            cycle.append(v)
        source = [
            half * previous.get((2 * v - 1) // 3 % (q // 3), Fraction(0))
            if v % 3 == 2
            else Fraction(0)
            for v in cycle
        ]
        # p(v) is the sum over j of 2^(-j) source(2^j v), a geometric sum of periods
        value = Fraction(0)
        for s in reversed(source):
            value = s + half * value
        value /= 1 - half ** len(cycle)
        law = {}
        for v, s in zip(reversed(cycle), reversed(source)):
            value = s + half * value
            law[v] = value
        laws.append(law)
    return laws


def check_exact(chk: Checker, k_max: int, length: int) -> None:
    """Check the exact laws against their defining properties and a count."""
    laws = exact_laws(k_max)
    good, projects = True, True
    for k in range(1, k_max + 1):
        q, law = 3**k, laws[k]
        good &= len(law) == 2 * 3 ** (k - 1) and all(p > 0 for p in law.values())
        good &= sum(law.values()) == 1
        half = Fraction(1, 2)
        for v, p in law.items():
            first = laws[k - 1].get((2 * v - 1) // 3 % (q // 3), 0) if v % 3 == 2 else 0
            good &= p == half * law[2 * v % q] + half * first
        if k > 1:
            image: dict[int, Fraction] = {}
            for v, p in law.items():
                image[v % (q // 3)] = image.get(v % (q // 3), Fraction(0)) + p
            projects &= image == laws[k - 1]
    chk.check(f'exact stationary laws on the units through depth {k_max}', good)
    chk.check('each law projects to the law one digit shallower', projects)
    k = min(3, k_max)
    q, counts, short = 3**k, dict.fromkeys(laws[k], 0), 0
    inverse = pow(2, -1, q)
    for w in product((0, 1), repeat=length):
        if sum(w) < k:
            short += 1
            continue
        value = 0
        for e in reversed(w):
            value = (3 * value + 1 if e else value) * inverse % q
        counts[value] += 1
    total = 2**length
    chk.check(
        f'all words of length {length} give the law at depth {k} up to their short mass',
        all(Fraction(c, total) <= laws[k][v] for v, c in counts.items())
        and sum(counts.values()) + short == total,
    )


def entropy(masses: Sequence[float]) -> float:
    """Return the entropy in bits of positive masses with sum one."""
    return -fsum(p * log2(p) for p in masses if p > 0)


def check_entropy(chk: Checker, k_max: int) -> None:
    """Check the entropy identity and print the excess over its limit."""
    previous = [1.0]
    depth_entropy, last, identity, falls, above = 0.0, 1.0, True, True, True
    print(f'  limit 1 - (log_2 3)/2 = {1 - THETA / 2:.6f}')
    for k in range(1, k_max + 1):
        q = 3**k
        cycle = [1]
        while (v := 2 * cycle[-1] % q) != 1:
            cycle.append(v)
        source = [
            0.5 * previous[(2 * v - 1) // 3 % (q // 3)] if v % 3 == 2 else 0.0
            for v in cycle
        ]
        value = 0.0
        for s in reversed(source):
            value = s + 0.5 * value
        value /= 1 - 0.5 ** len(cycle)
        law, given = [0.0] * q, []
        for v, s in zip(reversed(cycle), reversed(source)):
            even = 0.5 * value
            value = s + even
            law[v] = value
            given.append(
                -(even * log2(even / value) + (s * log2(s / value) if s > 0 else 0.0))
            )
        conditional, whole = fsum(given), entropy(law)
        identity &= abs(conditional - 1 + (whole - depth_entropy) / 2) < 1e-9
        falls &= conditional < last - 1e-4
        above &= conditional > 1 - THETA / 2 + 1e-3
        print(
            f'    k={k:2d}  H(b_1 | V mod 3^k) = {conditional:.6f}'
            f'  k log_2 3 - H_k = {k * THETA - whole:.6f}'
        )
        previous, depth_entropy, last = law, whole, conditional
    chk.check(
        f'conditional entropy is 1 - (H_k - H_(k-1))/2 through depth {k_max}', identity
    )
    chk.check('it decreases with the depth', falls)
    chk.check('it stays above 1 - (log_2 3)/2', above)


def check_real(chk: Checker, n_max: int) -> None:
    """Check the entropy identity for the step densities of Y_n."""
    images, previous, mass, identity = [(0, 1)], 0.0, True, True
    print(f'  limit 1 - (log_2 3)/2 = {1 - THETA / 2:.6f}')
    for n in range(1, n_max + 1):
        # an image [x, x + 3^k] in units of 2^(-n) has the density 3^(-k) per word
        lower = images
        upper = [(3 * x + 2 ** (n - 1), 3 * width) for x, width in images]
        steps: dict[int, list[int]] = {}
        for e, group in enumerate((lower, upper)):
            for x, width in group:
                height = 3**n // width
                steps.setdefault(x, [0, 0])[e] += height
                steps.setdefault(x + width, [0, 0])[e] -= height
        points, height = sorted(steps), [0, 0]
        whole, information, entropy_terms = 0, [], []
        for left, right in pairwise(points):
            height = [h + s for h, s in zip(height, steps[left])]
            total, width = sum(height), right - left
            whole += total * width
            if total:
                share = width * total / 6**n
                entropy_terms.append(-share * log2(total / 3**n))
                information.extend(
                    width * h / 6**n * log2(2 * h / total) for h in height if h
                )
        mass &= whole == 6**n
        entropy_n, shared = fsum(entropy_terms), fsum(information)
        identity &= abs(shared - 1 + THETA / 2 - entropy_n + previous) < 1e-9
        if n % 2 == 0:
            print(f'    n={n:2d}  I(b_1 ; Y_n) = {shared:.6f}  h_n = {entropy_n:.6f}')
        images, previous = lower + upper, entropy_n
    chk.check(f'the step densities have mass one through length {n_max}', mass)
    chk.check(
        f'I(b_1; Y_n) is 1 - (log_2 3)/2 + h_n - h_(n-1) through length {n_max}',
        identity,
    )


def observe(runs: int, bins: int) -> None:
    """Print a seeded estimate at the real place; nothing is checked."""
    rng = random.Random(3)
    sample = []
    for _ in range(runs):
        word, x, e = rng.getrandbits(300), 0.0, 0
        for i in range(300):
            e = word >> i & 1
            x = 1.5 * x + 0.5 if e else 0.5 * x
        sample.append((x, e))
    sample.sort()
    size = runs // bins
    total = 0.0
    for i in range(bins):
        p = sum(e for _, e in sample[i * size : (i + 1) * size]) / size
        total += entropy([p, 1 - p]) / bins
    print(
        f'  observation from {runs} seeded real values in {bins} equal bins (no check):'
    )
    print(f'    H(b_1 | bin of Y) = {total:.4f}  beside (log_2 3)/2 = {THETA / 2:.4f}')


def main() -> int:
    """Run the exact and floating point checks, then print the observation."""
    args = evidence_parser(__doc__ or 'Check the entropy split.').parse_args()
    chk = Checker()
    check_real(chk, 10 if args.quick else 16)
    check_exact(chk, 4 if args.quick else 6, 10 if args.quick else 16)
    check_entropy(chk, 8 if args.quick else 13)
    observe(20000 if args.quick else 400000, 50 if args.quick else 400)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
