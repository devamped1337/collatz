"""Check the two finite weights and recovery of short rational paths.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence/main.py
Use integers and fractions on words through length 12 and loops through 5.
Quick mode reduces the lengths to 7 and 3. Both modes take a few seconds or
less. These checks do not test the energy bounds or exclude a missed start.
"""

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def affine(bits):
    """Return a, b for the forward affine map x -> (a*x + b)/2^n."""
    a, b = 1, 0
    for i, bit in enumerate(bits):
        if bit:
            a *= 3
            b = 3 * b + 2**i
    return a, b


def check_grid(check, n):
    """Compare forward starts with inverse words. Use r=3/5 and I=(1,8)."""
    size = 2**n
    starts = set()
    tested = short = inside = 0
    for bits in product((0, 1), repeat=n):
        offset = j = 0
        for i, bit in enumerate(bits, 1):
            if bit:
                offset += 3**j * 2 ** (n - i)
                j += 1
        modulus = 3**j
        y = 1 + (offset * pow(size, -1, modulus) - 1) % modulus
        x, rem = divmod(size * y - offset, modulus)
        check.check(f'positive lift {bits}', not rem and 1 <= x <= size)
        starts.add(x)
        z = x
        correction = Q(1)
        forward = []
        for _ in range(n):
            forward.append(z % 2)
            if z % 2:
                correction *= Q(3 * z, 3 * z + 1)
                z = (3 * z + 1) // 2
            else:
                z //= 2
        check.check(
            f'word and endpoint {bits}', tuple(reversed(forward)) == bits and z == y
        )
        weight = Q(5, 2) ** n * Q(9**j, 10**n) / y**2
        check.check(f'weight at {x}, {n}', weight == (correction / x) ** 2)
        # Positive quantities. Fifth powers remove every fractional exponent.
        scale = Q(3 ** (3 * n), size**5)
        ratio = Q(3) ** (5 * sum(forward) - 3 * n)
        left = (y - Q(offset, size)) ** 5 / scale
        right = x**5 * ratio
        check.check(f'interval at {x}, {n}', left == right)
        check.check(
            f'scaled weight at {x}, {n}', weight**5 / scale**2 == ratio**2 / z**10
        )
        if y % 27 not in (1, 2):
            tested += 1
            short += j < 3
            inside += 1 < left < 8**5
    check.check(f'complete grid {n}', starts == set(range(1, size + 1)))
    return size, tested, short, inside


def check_loops(check, bound):
    """Lift short rational cycles to positive starts in two moduli."""
    k = 3 * bound + 5
    modulus = 3**k
    length = 2 * bound + 1
    period = modulus * 2**length
    loops = pairs = prefixes = 0
    for l in range(1, bound + 1):
        for bits in product((0, 1), repeat=l):
            if not any(bits):
                continue
            loops += 1
            a, b = affine(bits)
            v = Q(b, 2**l - a)
            x = 1 + (v.numerator * pow(v.denominator, -1, period) - 1) % period
            sites, values = [x], [v]
            for _ in range(length):
                bit = x % 2
                x = (3**bit * x + bit) // 2
                v = (3 ** (v.numerator % 2) * v + v.numerator % 2) / 2
                sites.append(x)
                values.append(v)
            check.check(f'cycle {bits}', values[0] == values[l])
            for i in range(bound + 2):
                seen = 0
                for r in range(i, i + bound):
                    for s in range(r + 1, i + bound + 1):
                        if (sites[r] - sites[s]) % modulus:
                            continue
                        seen += 1
                        prefixes += r > i
                        c, d = affine(z % 2 for z in sites[r:s])
                        u, f = affine(z % 2 for z in sites[i:r])
                        loop = Q(d, 2 ** (s - r) - c)
                        recovered = (2 ** (r - i) * loop - f) / u
                        check.check(
                            f'recovery {bits}, {i}, {r}, {s}',
                            c > 1
                            and recovered == values[i]
                            and recovered.numerator % 2 == sites[i] % 2
                            and max(abs(recovered.numerator), recovered.denominator)
                            <= 2 * 3**bound,
                        )
                check.check(f'repeat {bits}, {i}', seen > 0)
                pairs += seen
    return loops, pairs, prefixes


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, bound = (7, 3) if args.quick else (12, 5)
    rows = [check_grid(check, n) for n in range(depth + 1)]
    grid = tuple(map(sum, zip(*rows)))
    loops = check_loops(check, bound)
    print('Words, tested at three trits, short counts, inside interval', grid)
    print('Loops, recovered pairs, nonempty prefixes', loops)
    expected = (
        (255, 179, 31, 23, 11, 140, 55)
        if args.quick
        else (8191, 7132, 170, 213, 57, 1197, 630)
    )
    check.check('complete grid and loop coverage', grid + loops == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
