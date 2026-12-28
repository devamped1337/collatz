"""Check cancellation identities and the common-residue comparison.

At the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16126_simultaneous_cancellation_on_neighboring_paths/evidence/main.py
Use exact integers and fractions with the repository evidence tools.
Allow a few seconds. Quick mode reduces starts and word lengths.
No tests of asymptotic probabilities, constants, or the Subspace Theorem.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, lcm

from tools import Checker, evidence_parser


def path(x: int, steps: int, edit: bool) -> list[int]:
    """Compute shortcut sites, including both endpoints."""
    values = [x]
    for _ in range(steps):
        if x % 2:
            x = 3 * x + (35 if edit and x == 1201 else 1)
        x //= 2
        values.append(x)
    return values


def data(sites: list[int], edit: bool) -> tuple[int, int, int, int]:
    """Compute odd count, determinant, ordinary carry, and correction."""
    odd = [i for i, y in enumerate(sites[:-1]) if y % 2]
    terms = [(3**j << i, sites[i]) for j, i in enumerate(reversed(odd))]
    det = abs((1 << (len(sites) - 1)) - 3 ** len(odd))
    carry = sum(v for v, _ in terms)
    extra = sum(34 * v for v, y in terms if edit and y == 1201)
    return len(odd), det, carry, extra


def check_blocks(check: Checker, limit: int, length: int) -> None:
    """Check both carry formulas on ordinary and modified paths."""
    count = 0
    for edit in (False, True):
        for x in (*range(1, limit + 1), 1201, 2402, 4804):
            sites = path(x, length, edit)
            for t, u in combinations(range(length + 1), 2):
                k, det, carry, extra = data(sites[t : u + 1], edit)
                scale = 1 << (u - t)
                delta = scale * (sites[t] - sites[u])
                check.check(
                    'affine', scale * sites[u] == 3**k * sites[t] + carry + extra
                )
                check.check('ordinary', gcd(det, carry) == gcd(det, delta + extra))
                check.check('actual', gcd(det, carry + extra) == gcd(det, delta))
                count += 1
    check.check('blocks', count == 2 * (limit + 3) * comb(length + 1, 2))
    lap = path(1201, 65, True)
    k, det, carry, extra = data(lap, True)
    check.check('lap', lap[-1] == 1201 and len(set(lap[:-1])) == 65 and k == 41)
    check.check('full cancellation', carry + extra == 1201 * det)
    check.check('ordinary coprimality', gcd(det, carry) == 1)
    print('Blocks:', count)


def check_repetitions(check: Checker, length: int) -> None:
    """Test the common geometric factor and its lower bound."""
    for n in range(1, length + 1):
        for word in product((0, 1), repeat=n):
            for r in (2, 3):
                _, det, carry, _ = data([*(word * r), 0], False)
                step = 3 ** sum(word)
                factor = sum(step ** (r - 1 - i) << (n * i) for i in range(r))
                check.check('power', gcd(det, carry) % factor == 0)
                check.check('lower bound', factor**2 >= 1 << (r * n))


def primes(n: int) -> list[int]:
    """List distinct prime divisors by trial division."""
    factors = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def check_residues(check: Checker, limit: int) -> None:
    """Enumerate common residues and compare direct joint coprimality to root counts."""
    same = distinct = modified = powers = total = 0
    for x in (*range(1, limit + 1), 1201, 2401, 2402, 4803, 4804):
        for t, length in product(range(3), (5, 6)):
            tests = []
            for a in (0, 1):
                sites = path(x + a, t + length, True)
                j, _, prefix, change = data(sites[: t + 1], True)
                k, det, carry, extra = data(sites[t:], True)
                if change or not k:
                    break
                # Read the ordinary carry on the edited word as a congruence on x.
                slope = 3**j << length
                shift = (prefix << length) + (extra << t) - (sites[-1] << (length + t))
                root = (-a - shift * pow(slope, -1, det)) % det
                check.check('actual input', gcd(det, x - root) == gcd(det, carry))
                tests.append((det, root, slope, a * slope + shift, extra))
            if len(tests) < 2:
                continue
            (d, u, r, b, first), (e, v, s, c, second) = tests
            q = lcm(d, e)
            predicted = q
            for p in primes(q):
                roots = {z % p for m, z in ((d, u), (e, v)) if m % p == 0}
                if gcd(d, e) % p == 0:
                    same += len(roots) == 1
                    distinct += len(roots) == 2
                powers += q % (p * p) == 0
                predicted = predicted // p * (p - len(roots))
            actual = sum(gcd(d, r * i + b) == gcd(e, s * i + c) == 1 for i in range(q))
            check.check('shared residue', actual == predicted)
            modified += bool(first or second)
            total += 1
    counts = (total, same, distinct, modified, powers)
    expected = (118, 7, 33, 22, 15) if limit == 16 else (394, 18, 101, 22, 60)
    check.check('coverage of roots and powers', counts == expected)
    print(
        'Pairs, equal roots, distinct roots, modified, prime powers:',
        total,
        same,
        distinct,
        modified,
        powers,
    )


def check_truncation(check: Checker) -> None:
    """Test truncating the subset expansion against a nonadditive predicate."""
    for h in range(8):
        hits = tuple(range(1, h + 1))

        def test(values: tuple[int, ...]) -> int:
            return 1 if sum(values) % 5 < 2 else -1

        expansion = 0
        for r in range(1, h + 2):
            for subset in combinations(hits, r - 1):
                expansion += sum(
                    (-1) ** (len(subset) - j) * test(part)
                    for j in range(len(subset) + 1)
                    for part in combinations(subset, j)
                )
            check.check(
                'truncation error', abs(test(hits) - expansion) <= 2 * 3**r * comb(h, r)
            )
    check.check('slope', 3**22 < 2**35)
    check.check(
        'exponential tail',
        Fraction(1, 5) / 20 - Fraction(1, 5) ** 2 / 8 == Fraction(1, 200),
    )


def main() -> int:
    """Run the finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check_blocks(check, 16 if args.quick else 128, 10 if args.quick else 20)
    check_repetitions(check, 4 if args.quick else 7)
    check_residues(check, 16 if args.quick else 64)
    check_truncation(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
