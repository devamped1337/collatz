"""Check finite return weights and the character matrix identities.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/evidence/main.py
Use integer arithmetic and exact fractions. Powers of i are kept
as exponents modulo four. Quick mode uses shorter words and
smaller sets of shifts. Both runs take a few seconds or less.
No asymptotic or analytic conclusion follows from these checks.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def predecessors(q):
    out = [2 * q]
    if q % 3 == 2:
        out.append((2 * q - 1) // 3)
    return out


def reverse_counts(bound, depth):
    tested = 0
    for q in range(-bound, bound + 1):
        parents = [q]
        for h in range(1, depth + 1):
            parents = [x for y in parents for x in predecessors(y)]
            if len(parents) != len(set(parents)) or len(parents) > 2 ** (h % 2) * 3 ** (
                h // 2
            ):
                return False, tested
            for x in parents:
                y = x
                for _ in range(h):
                    y = step(y)
                if y != q:
                    return False, tested
            tested += 1
    return True, tested


def word_test(depth, shifts):
    count = 0
    for h in range(depth + 1):
        for word in product((0, 1), repeat=h):
            slope = 1
            carry = 0
            for j, e in enumerate(word):
                carry = 3**e * carry + (e << j)
                slope *= 3**e
            for r in shifts:
                q = r
                matches = True
                for e in word:
                    matches &= q % 2 == e
                    q = step(q)
                image, rem = divmod(slope * r + carry, 1 << h)
                if matches != (rem == 0) or (matches and image != q):
                    return False, count
                count += 1
    return True, count


def returns(roots, depth):
    edges = {}
    for r in roots:
        q = r
        odd = 0
        for h in range(1, depth + 1):
            odd += q % 2
            q = step(q)
            if q in roots:
                edges[r] = (q, h, odd)
                break
    return edges


def test_system(roots, depth):
    edges = returns(roots, depth)
    masses = Counter()
    squares = Counter()
    for q, h, _ in edges.values():
        masses[q] += Q(1, 2**h)
        squares[q] += Q(1, 4**h)
    if any(masses[q] > 1 or squares[q] > Q(1, 2) for q in roots):
        return False
    for r in roots:
        visits = {}
        q = r
        odd = 0
        for h in range(1, depth + 1):
            odd += q % 2
            q = step(q)
            if q in roots:
                visits[h] = (q, (2 * odd - h) % 4)
        # Compose first returns with chi(2)=i and chi(3)=-1.
        got = {}
        q = r
        t = 0
        phase = 0
        while q in edges:
            q, h, odd = edges[q]
            t += h
            if t > depth:
                break
            phase = (phase + 2 * odd - h) % 4
            got[t] = (q, phase)
        if got != visits:
            return False
    return True


def main_term(roots, depth):
    weights = Counter()
    for q, h, _ in returns(roots, depth).values():
        weights[q] += Q(1, 4**h)
    ans = Q(1)
    for q in roots:
        ans *= 1 - weights[q]
    return ans


def large_classes(start, roots, length, lag):
    # A class is indexed by the formal root at time zero.
    x = start
    slope = 1
    carry = 0
    data = {}
    words = []
    for i in range(length):
        for r in roots:
            key = Q((r << i) - carry, slope)
            data.setdefault(key, []).append((i, r))
        e = x % 2
        words.append(e)
        carry = 3**e * carry + (e << i)
        slope *= 3**e
        x = step(x)
    counts = Counter()
    short = Counter()
    for hits in data.values():
        if hits[-1][0] - hits[0][0] <= 2 * lag:
            continue
        for i, r in hits:
            counts[r] += 1
            short[r] += sum(abs(j - i) <= 2 * lag for j, _ in hits)
            if hits[-1][0] - i >= lag:
                t = r
                for b in words[i : i + lag]:
                    if t % 2 != b:
                        return False
                    t = step(t)
            else:
                t = r
                for b in reversed(words[i - lag : i]):
                    options = [y for y in predecessors(t) if y % 2 == b]
                    if len(options) != 1:
                        return False
                    t = options[0]
    return bool(counts) and all(short[r] <= (4 * lag + 1) * counts[r] for r in roots)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    bound, depth = (7, 6) if args.quick else (24, 10)
    shifts = range(-bound, bound + 1)
    ok, count = word_test(depth, shifts)
    checker.check(
        f'Word conditions for {count} signed shifts and branches',
        ok and count == len(shifts) * ((1 << (depth + 1)) - 1),
    )
    ok, count = reverse_counts(bound, depth)
    checker.check(
        f'Backward branching for {count} targets and depths',
        ok and count == len(shifts) * depth,
    )
    subsets = 0
    ok = True
    base = list(range(-3, 4 if args.quick else 8))
    for k in range(1, len(base) + 1):
        for roots in combinations(base, k):
            ok &= test_system(set(roots), 2 * depth)
            subsets += 1
    checker.check(
        f'Return composition and weights on {subsets} systems',
        ok and subsets == (1 << len(base)) - 1,
    )
    checked = 0
    ok = True
    for r in range(3, 31 if args.quick else 201):
        y = r
        h = 0
        while y != 1 and h < 512:
            y = step(y)
            h += 1
        if y != 1:
            ok = False
            break
        ratio = main_term({1, r}, h + 2) / (
            main_term({1}, h + 2) * main_term({r}, h + 2)
        )
        ok &= ratio == 1 - Q(16, 15 * 4**h)
        checked += 1
    checker.check(f'Two-shift formula at {checked} positive shifts', ok and checked > 0)
    checker.check(
        'Disjoint cycles through one and minus one',
        main_term({-1, 1}, 10) == Q(3, 4) * Q(15, 16),
    )
    checker.check(
        'Discarded classes on long odd and even runs',
        all(
            large_classes(x, shifts, 22, 3)
            for x in ((1 << 24) - 1, 1 << 24, 3 + (1 << 16))
        ),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
