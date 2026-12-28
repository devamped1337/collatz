"""Compare optimal equal-weight approximation with an exact maximum.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/evidence/main.py
Run from the repository root. The full checks take seconds, with
no external input. Quick mode shortens the exhaustive loops.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F

from tools import Checker, evidence_parser


def compositions(total, width):
    """All ordered weak compositions, including zero weights."""
    if width == 1:
        yield (total,)
        return
    for head in range(total + 1):
        for rest in compositions(total - head, width - 1):
            yield (head, *rest)


def rounding(checker: Checker, quick: bool) -> None:
    """Find the optimum directly and by the variational formula."""
    largest = 7 if quick else 12
    valid, all_ties, rounding_ok, instances = True, True, True, 0
    for length in (2, 3, 4):
        choices = {m: list(compositions(m, length)) for m in range(1, largest)}
        for n, weights in choices.items():
            for row in weights:
                for m in range(1, largest):
                    instances += 1
                    # All errors here are in units of 1/(n*m).
                    exact = min(
                        sum(
                            max(m * p - n * q, 0) for p, q in zip(row, emp, strict=True)
                        )
                        for emp in choices[m]
                    )
                    frac = [(m * p) % n for p in row]
                    missing = sum(frac) // n
                    order = sorted(range(length), key=lambda i: -frac[i])
                    attained = [m * p // n for p in row]
                    for i in order[:missing]:
                        attained[i] += 1
                    full = sum(
                        abs(m * p - n * q) for p, q in zip(row, attained, strict=True)
                    )
                    rounding_ok &= sum(attained) == m and full == 2 * exact
                    maxima = [
                        sum(min((n - t) * r, t * (n - r)) for r in frac)
                        for t in range(n + 1)
                    ]
                    valid &= max(maxima) == n * exact
                    cut = frac[order[missing - 1]] if missing else n
                    all_ties &= maxima[cut] == max(maxima)
    checker.check(
        f'Brute force against the variational formula on {instances} cases', valid
    )
    checker.check('Rounding the largest remainders attains the optimum', rounding_ok)
    checker.check(
        'The final selected fraction is a maximizing cut, including ties', all_ties
    )


def orbit(x, deadline):
    """List the finite path explicitly. No stopping rule beyond the deadline."""
    path = [x]
    for _ in range(deadline):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        path.append(x)
    return path


def clock_kernels(checker: Checker):
    # A possible odd count j is equivalent to one power 3^j in a scaled window.
    dyadic = phases = threefold = True
    for t in range(-40, 41):
        z = F(2) ** t
        for r in (F(1, 2), F(23, 32), F(999, 1000)):
            powers = [z * r * F(3) ** (-j) for j in range(-36, 37)]
            dyadic &= sum(1 < x <= 2 for x in powers) <= 1
            threefold &= sum(1 < x <= 3 for x in powers) == 1
            phases &= sum(1 < x <= 9 for x in powers) == 2
    checker.check(
        'The time and site leave at most one count across a dyadic window', dyadic
    )
    checker.check(
        'Exactly one index at ratio three, including endpoint phases', threefold
    )
    checker.check('Exactly two indices at ratio nine', phases)
    checker.check(
        'Triangle mean and two high-resolution constants',
        F(1, 2) * (1 - F(1, 2)) / 2 == F(1, 8)
        and F(1, 3) * F(1, 8) == F(1, 24)
        and F(4, 3) * F(1, 24) == F(1, 18),
    )


def periods(checker: Checker, quick: bool) -> None:
    """Check finite periodicity and the triangle inequality exactly."""
    from math import gcd

    period, triangle, minimal, cnt = True, True, True, 0
    for n in range(1, 8 if quick else 14):
        for row in compositions(n, 3):
            cnt += 1
            least = n // gcd(*row)
            vals = []
            for m in range(3 * n + 1):
                residues = [(m * weight) % n for weight in row]
                best = max(
                    sum(min((n - t) * r, t * (n - r)) for r in residues)
                    for t in range(n + 1)
                )
                vals.append(best)
                r0 = min(m % least, (-m) % least)
                period &= best == vals[r0]
                minimal &= (best == 0) == (m % least == 0)
            triangle &= all(
                vals[i + j] <= vals[i] + vals[j] for i in range(n) for j in range(n)
            )
    checker.check(f'Nearest residue identity on {cnt} laws', period)
    checker.check('The reduced denominator gives the least period', minimal)
    checker.check('Triangle inequality for every pair of residues', triangle)
    singletons = True
    for y in (2, 7, 22, 61, 89, 201):
        first = Counter()
        for start in range(1, 10 * y + 1):
            for site in orbit(start, 66):
                if site <= y:
                    first[site] += 1
                    break
        singletons &= all(first[k] == 1 for k in range(1, y // 2 + 1))
    checker.check('The lower half consists of singletons', singletons)


def even_classes(checker: Checker, quick: bool):
    """The even modulus comparison from first principles."""
    exact, support, mass = True, True, True
    for e in range(3, 10 if quick else 15):
        cutoff = 2**e
        laws = (Counter(), Counter())
        for label in (0, 1):
            for m in range(3 if not label else 1, cutoff + 1, 3):
                site = m * cutoff
                while site > cutoff:
                    site = (3 * site + 1) // 2 if site % 2 else site // 2
                laws[label][site] += 1
        units = range(cutoff // 2 + 1, cutoff + 1)
        exact &= set(laws[0]) == {i for i in units if i % 3 == 0}
        support &= {i for i in units if i % 3 == 1} <= set(laws[1])
        mass &= all(
            (e + 1) * sum(laws[0].values()) <= cutoff**2 * n for n in laws[0].values()
        )
    checker.check('Class zero reaches exactly the upper multiples of three', exact)
    checker.check('Class Y reaches all upper sites one modulo three', support)
    checker.check('Each class-zero atom covers its ordinary mass', mass)


def lists(checker: Checker, quick: bool) -> None:
    """Independent order statistics and the threshold for the top l."""
    top = critical = full = True
    endpoint_count = 0
    for a, b in [(0, 1), (1, 2), (1, 3), (1, 4), (1, 9), (2, 13), (5, 140)]:
        for j in range(1, 6 if quick else 11):
            for r in (F(1, 3), F(3, 8), F(1, 2), F(13, 19), F(37, 50), F(1)):
                # All translates above b can be ignored. Terms below the
                # last retained point cannot affect the j largest terms.
                phase = b * r
                candidates = [phase * F(3) ** k for k in range(-j - 2, 3)]
                terms = [x for x in candidates if a < x <= b]
                winners = sorted(terms, reverse=True)[:j]
                lower = max(F(a), F(b, 3**j))
                retained = [x for x in candidates if lower < x <= b]
                top &= winners == sorted(retained, reverse=True)
                endpoint_count += int(lower in candidates)
                full &= (a * 3**j < b) or len(winners) == len(terms)
            # Integrate over t in (b/3,b] with dt/t. Each copy has
            # unnormalized weight t/3**k and requires t>a*3**k.
            integral = sum(
                F(max(b - max(F(b, 3), a * 3**k), 0), 3**k) for k in range(j)
            )
            critical &= integral == b - max(F(a), F(b, 3**j))
    checker.check(
        'Largest masses match the clipped window, including boundary points',
        top and endpoint_count > 0,
    )
    checker.check('A list of length j captures all terms at ratios through 3**j', full)
    checker.check('Exact phase integral of the optimal list mass', critical)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    rounding(checker, args.quick)
    periods(checker, args.quick)
    even_classes(checker, args.quick)
    clock_kernels(checker)
    lists(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
