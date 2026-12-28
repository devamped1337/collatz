"""Check integer classes and weighted first crossings for inverse gaps.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15554_interval_moments_of_inverse_weights/evidence/main.py
The repository tools are required. Both modes take a few seconds or less.
Use exact integers and rational weights. No limiting assertion is tested.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def inverse(y, e):
    x, rem = divmod((y << e) - 1, 3)
    if not rem and x % 3:
        return x
    return None


def admissible(y, word):
    for e in word:
        y = inverse(y, e)
        if y is None:
            return False
    return True


def classes(word):
    """Predict the target residues from the composite affine map."""
    power = 1
    offset = 0
    for e in word:
        offset = (offset << e) + power
        power *= 3
    modulus = 3 * power
    factor = pow(2, -sum(word), modulus)
    return {(offset + a * power) * factor % modulus for a in (1, 2)}


def check_classes(check, depth):
    for j in range(1, depth + 1):
        period = range(1, 3 ** (j + 1) + 1)
        matches = 0
        for word in product(range(1, 5), repeat=j):
            sites = {y for y in period if admissible(y, word)}
            if len(sites) == 2 and sites == classes(word):
                matches += 1
        check.check(f'two correct classes at depth {j}', matches == 4**j, str(matches))


def moment(y, prefix, depth):
    """Use squared fair weights, with free gaps truncated to four."""
    if not depth:
        return 1
    result = 0
    for e in prefix[:1] or range(1, 5):
        x = inverse(y, e)
        if x is not None:
            result += Fraction(9, 4**e) * moment(x, prefix[1:], depth - 1)
    return result


def check_moments(check, depth):
    for residue, prefix in [(2, (1, 2)), (5, (3, 2))]:
        for j in range(2, depth + 1):
            # The two target classes meet the factor ten once each.
            sites = range(residue, 10 * 3 ** (j + 1) + 1, 90)
            total = sum(moment(y, prefix, j) for y in sites)
            fixed = Fraction(3 ** len(prefix), 2 ** sum(prefix))
            free = 3 * (1 - Fraction(1, 4**4))
            expected = 2 * fixed**2 * free ** (j - 2)
            check.check(f'moment at {residue} mod 90, depth {j}', total == expected)


def first_counts(depth, cap):
    """Count formal first crossings of two by depth and duration."""
    result = Counter()
    pending = Counter({0: 1})
    for j in range(1, depth + 1):
        next_counts = Counter()
        for h in range(j, cap + 1):
            ways = sum(n for k, n in pending.items() if k < h)
            if 3**j >= 2 << h:
                result[j, h] += ways
            else:
                next_counts[h] += ways
        pending = next_counts
    return result


def check_stops(check, depth):
    # At any stop 2^(H+1) <= 3^j <= 3^depth, so H never exceeds cap.
    cap = (3**depth).bit_length() - 2
    counts = first_counts(depth, cap)
    observed = Counter()
    largest = 0
    for y in range(1, 3 ** (depth + 1) + 1):
        stack = [(y, 0, 0)]
        stops = 0
        while stack:
            z, j, h = stack.pop()
            if 3**j >= 2 << h:
                observed[j, h] += 1
                stops += 1
            elif j < depth:
                # Even with all later gaps one the final product must reach two.
                for e in range(1, cap - h - (depth - j - 1) + 1):
                    x = inverse(z, e)
                    if x is not None:
                        stack.append((x, j + 1, h + e))
        largest = max(largest, stops)
    expected = Counter(
        {(j, h): 2 * 3 ** (depth - j) * n for (j, h), n in counts.items()}
    )
    check.check('first crossings including all lifts', observed == expected)
    totals = sum(counts.values()), sum(observed.values()), largest
    check.check(
        'complete coverage with overlaps',
        totals == ((10, 212, 2) if depth == 6 else (153, 6490, 3)),
        str(totals),
    )
    mass = sum(n * Fraction(3**j, 2**h) for (j, h), n in observed.items())
    # Under the squared tilt a word has probability 3^j / 4^h.
    tilted = sum(
        n * Fraction(3**j, 4**h) / Fraction(3**j, 2**h) for (j, h), n in counts.items()
    )
    check.check('stopped mass under the tilted law', mass == 2 * 3**depth * tilted)
    print('Stopped words, total incidences, largest multiplicity', *totals)


def retained_stops(depth, u, v):
    """Use M=2, r=2 and J=1 in the restriction on all prefixes."""
    stack = [((), Fraction(1), 0)]
    while stack:
        word, weight, offset = stack.pop()
        j = len(word)
        # V_j is the integer offset divided by 3^j.
        if weight * offset > 2 * v * 3**j:
            continue
        if weight >= 2:
            yield word
            continue
        if j < depth:
            e = 1
            factor = weight * v
            while factor * v ** (depth - j - 1) >= 2:
                stack.append(((*word, e), factor, (offset << e) + 3**j))
                e += 1
                factor *= u


def check_count(check, depth, u, v, sites):
    # Compare counting pairs by compatible prefixes with actual multiplicities.
    period = 3 ** (depth + 1)
    integral = Counter()
    units = Counter()
    words = list(retained_stops(depth, u, v))
    prefixes = Counter()
    pairs = 0
    for word in sorted(words, key=len):
        m = 3 ** len(word)
        a = min(classes(word))
        lifts = period // m
        pairs += lifts
        for i in range(1, len(word) + 1):
            pairs += 2 * lifts * prefixes[i, a % 3**i]
        prefixes[len(word), a % m] += 1
        for y in range(a % m, period, m):
            integral[y] += 1
            if admissible(y, word):
                units[y] += 1
    check.check(
        f'two-thirds with unit condition, u={u}',
        3 * sum(units.values()) == 2 * sum(integral.values()),
    )
    check.check(f'paired words, u={u}', pairs == sum(n * n for n in integral.values()))
    check.check(f'distinct sites after all prefix tests, u={u}', len(units) == sites)
    print(
        f'u={u}, retained words, distinct sites, unit hits, integral pairs',
        len(words),
        len(units),
        sum(units.values()),
        pairs,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 3 if args.quick else 5
    check_classes(check, depth)
    check_moments(check, depth)
    limit = 6 if args.quick else 9
    check_stops(check, limit)
    check_count(
        check, limit, Fraction(1, 2), Fraction(3, 2), 202 if args.quick else 5770
    )
    check_count(
        check, limit, Fraction(13, 37), Fraction(60, 37), 208 if args.quick else 5730
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
