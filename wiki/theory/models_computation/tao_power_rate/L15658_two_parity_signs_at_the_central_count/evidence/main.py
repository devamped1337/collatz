"""Check two parity signs at the central count with integer and rational arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15658_two_parity_signs_at_the_central_count/evidence/main.py
Use --quick for smaller ranges. Both modes use the repository tools and take
a few seconds or less. Check the residue formula, the cut, the signed kernel,
and alternation on progressions. These finite identities do not test limits.
"""

from collections import defaultdict
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def forward(x, length):
    path = [x]
    for _ in range(length):
        x = (3 * x + 1 if x % 2 else x) // 2
        path.append(x)
    return path


def strict_paths(z, length):
    """Build all strict inverses, preserving the exact tilted comparison."""
    if length == 0:
        yield (z,)
        return
    for rest in strict_paths(z, length - 1):
        y = rest[0]
        candidates = [2 * y]
        if y % 3 == 2:
            candidates.append((2 * y - 1) // 3)
        for x in candidates:
            if x**128 > z**128 << length:
                yield (x, *rest)


def central_words(check, depth):
    """Compare forward starts with the subset and suffix formulas."""
    words = 0
    for h in range(2, depth + 1, 2):
        modulus = 2**h
        m = h // 2
        inverse = pow(3, -m, modulus)
        count = 0
        for x in range(1, modulus + 1):
            path = forward(x, h)
            bits = [i for i, y in enumerate(path[:-1]) if y % 2]
            if len(bits) != m:
                continue
            count += 1
            b = sum(2**i * 3**(m - a) for a, i in enumerate(bits, 1))
            u = (-inverse * b) % modulus
            v, rem = divmod(3**m * u + b, modulus)
            check.check(f'residue at {h}, {x}', (u, v, rem) == (x, path[-1], 0))
            lift = forward(x + modulus, h)
            check.check(
                f'alternating lift at {h}, {x}',
                lift[-1] == v + 3**m
                and all((a - b) % 2 == 0 for a, b in zip(lift[:-1], path[:-1])),
            )
            last = bits[-1]
            values = [y**128 << i for i, y in enumerate(path[: last + 1])]
            n = values.index(min(values))
            cuts = [
                i
                for i in bits
                if all(w > values[i] for w in values[:i])
                and all(w >= values[i] for w in values[i:])
            ]
            check.check(f'unique cut at {h}, {x}', cuts == [n])
            z = path[n]
            correction = Fraction(1)
            prefix = [i for i in bits if i < n]
            for a, i in enumerate(reversed(prefix)):
                correction -= Fraction(3**a, z * 2**(n - i))
            l = m - len(prefix)
            scale = Fraction(z * 3**l, 2**(h - n))
            product = Fraction(v)
            for i in bits[len(prefix) :]:
                product *= Fraction(3 * path[i], 3 * path[i] + 1)
            check.check(
                f'prefix and suffix scales at {h}, {x}',
                correction * scale == Fraction(x * 3**m, modulus)
                and product == scale,
            )
        check.check(f'central row size at {h}', count == comb(h, m))
        words += count
    return words


def kernel(n, j):
    if not 0 <= j <= n:
        return 0
    if n == 0:
        return -1
    return Fraction((n - 2 * j) * comb(n, j), n * 2**n)


def signed_rows(check, depth):
    """Form the errors from odd starts and compare to every strict start."""
    rows = marked = rejected = 0
    for z in range(1, 26, 2):
        for k in (0, 1):
            odd = defaultdict(Fraction)
            direct = defaultdict(Fraction)
            for n in range(depth + 1):
                for path in strict_paths(z, n):
                    bits = [i for i, y in enumerate(path[:-1]) if y % 2]
                    j = len(bits)
                    if j < 2 * k:
                        continue
                    # For k=1 the mark is D_1 > 1 - 1/(4z).
                    if k and n - bits[-1] <= 2:
                        rejected += 1
                        continue
                    mass = Fraction(z, path[0])
                    if path[0] % 2:
                        odd[n, j] += mass
                        direct[n, j] -= mass
                    else:
                        direct[n, j] += mass
            errors = defaultdict(Fraction)
            for (h, a), mass in odd.items():
                errors[h, a] += mass
                for t in range(1, depth - h + 1):
                    errors[h + t, a + 1] -= mass / 2**t
            for n in range(2 * k, depth + 1):
                for j in range(2 * k, n + 1):
                    predicted = sum(
                        weight * kernel(n - h, j - a)
                        for (h, a), weight in errors.items()
                    )
                    check.check(
                        f'signed duration row at {z}, {n}, {j}, {k}',
                        predicted == direct[n, j],
                    )
                    rows += 1
                    marked += k and direct[n, j] != 0
    check.check('mark admits and excludes strict paths', marked > 0 and rejected > 0)
    return rows, marked, rejected


def progressions(check, d):
    """Group strict and forward words without specifying the terminal parity."""
    groups = defaultdict(list)
    for z in range(2**d + 1, 2 ** (d + 1), 2):
        for r in range(1, d // 4 + 1):
            suffix = forward(z, r)
            right = tuple(y % 2 for y in suffix[:-1])
            t = max(i for i, bit in enumerate(right) if bit)
            if any(y**128 << i < z**128 for i, y in enumerate(suffix[: t + 1])):
                continue
            for h in range(d // 4 + 1):
                for path in strict_paths(z, h):
                    x = path[0]
                    if x % 2:
                        left = tuple(y % 2 for y in path[:-1])
                        groups[left, right].append((x, z, suffix[-1]))
    pairs = 0
    for (left, right), group in groups.items():
        for (x, z, y), (a, b, c) in zip(group, group[1:]):
            check.check(
                f'progression at {left}, {right}, {z}',
                a > x
                and b - z == 2 ** len(right) * 3 ** sum(left)
                and c - y == 3 ** (sum(left) + sum(right))
                and (-1) ** c == -((-1) ** y),
            )
            pairs += 1
    check.check('nonempty progression tests', pairs > 0)
    return pairs


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, shell = (8, 8) if args.quick else (14, 12)
    words = central_words(check, depth)
    rows = signed_rows(check, depth)
    pairs = progressions(check, shell)
    print('Central words', words)
    print('Rows, nonzero marked rows, exclusions', rows)
    print('Successive progression pairs', pairs)
    expected = (98, 949, 44, 16, 336) if args.quick else (4706, 2743, 243, 150, 9370)
    check.check('complete grid and controls', (words, *rows, pairs) == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
