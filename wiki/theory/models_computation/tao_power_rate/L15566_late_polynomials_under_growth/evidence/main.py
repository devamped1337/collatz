"""Check integral cuts, signed leading terms and surviving words.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15566_late_polynomials_under_growth/evidence/main.py
Integer and rational checks on small words. The quick run
uses shorter lengths. Both runs should take a few seconds or
less and neither bounds the exceptional fractions in the theorem.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def compose(poly, u, v):
    """Coefficient vector in ascending order after Z -> u Z + v."""
    return tuple(
        sum(
            (
                a * comb(i, j) * u**j * v ** (i - j)
                for i, a in enumerate(poly)
                if i >= j
            ),
            Q(0),
        )
        for j in range(len(poly))
    )


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def integral(a):
    return all(z.denominator == 1 for z in a)


def witness(word, seed):
    # Coefficients may depend on the suffix, here through one step.
    ps = [(Q(seed - i), Q((-1) ** i), Q(1 + e)) for i, e in enumerate((*word, 0))]
    q = ps[0]
    for i, e in enumerate(word):
        q_next = add(compose(q, Q(2, 3**e), Q(-e, 3**e)), ps[i + 1])
        if not integral(q_next):
            if e != 1 or not integral(q):
                return False, 0
            # Reassemble the test at this cut using the forward suffix.
            tail = ps[-1]
            for j in range(len(word) - 1, i, -1):
                t = word[j]
                tail = add(compose(tail, Q(3**t, 2), Q(t, 2)), ps[j])
            r = add(q, compose(tail, Q(3, 2), Q(1, 2)))
            return all(z.denominator % 3 for z in r) and any(
                z.numerator % 9 for z in r
            ), 1
        q = q_next
    return integral(q), 2


def cuts(n):
    cases = set()
    for word in product((0, 1), repeat=n):
        for seed in (-2, 1, 3):
            good, kind = witness(word, seed)
            if not good:
                return False
            cases.add(kind)
    return cases == {1, 2}


def signs(n):
    # Integer scaling by 2^(h * last) leaves an odd leading term.
    for word in product((0, 1), repeat=n):
        counts = [0]
        for e in word:
            counts.append(counts[-1] + e)
        for h in (1, 2, 3):
            for coeff in product((-1, 0, 1), repeat=n):
                last = max((i for i, c in enumerate(coeff) if c), default=-1)
                if last < 0:
                    continue
                lead = sum(
                    c * 3 ** (h * counts[i]) * 2 ** (h * (last - i))
                    for i, c in enumerate(coeff)
                    if c
                )
                if lead % 2 != 1:
                    return False
    return True


def orbit(x, t):
    sites = [x]
    for _ in range(t):
        a = sites[-1]
        sites.append((3 * a + 1) // 2 if a % 2 else a // 2)
    return sites


def transfer(n, extra):
    # Use p=2/3, so 2^(3d)=9/8 and all comparisons are integral.
    t = n + extra
    j = (2 * t + 2) // 3
    successes = 0
    covered = set()
    for x in range(2**n, 2 ** (n + 1)):
        sites = orbit(x, t)
        word = tuple(a % 2 for a in sites[:-1])
        covered.add(word)
        if sites[-1] ** 3 * 8**t >= x**3 * 9**t and 3 * sum(word) < 2 * t - 3:
            return False
        if sum(word[:n]) != j:
            continue
        if all(n * sum(word[:i]) >= j * i for i in range(1, n + 1)):
            successes += 1
            if any(sites[i] ** 3 * 8**i <= x**3 * 9**i for i in range(1, t + 1)):
                return False
        if not extra and all(n * sum(word[-i:]) >= j * i for i in range(1, n + 1)):
            if any(
                sites[-1] ** 3 * 8**i <= sites[n - i] ** 3 * 9**i
                for i in range(1, n + 1)
            ):
                return False
    return len(covered) == 2**n and n * successes >= comb(n, j)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check(
        'First failure of integrality and final integral case',
        cuts(4 if args.quick else 8),
    )
    check.check(
        'Nonzero leading terms for signed powers', signs(4 if args.quick else 7)
    )
    nmax = 9 if args.quick else 14
    check.check(
        'Prefix, suffix and terminal growth in full dyadic intervals',
        all(transfer(n, 0) for n in range(6, nmax + 1)),
    )
    check.check(
        'Prefix growth beyond the number of sampled bits',
        all(transfer(n, 1 + n // 9) for n in range(6, nmax + 1)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
