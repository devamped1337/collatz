"""Check the cycle invariant, finite corrections, and common digit multipliers.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15852_finite_agreement_classes_on_a_power_ray/evidence/main.py
Use --quick for exponents through 12 and horizons 2, 7 and 11. Full
mode takes exponents through 40 and adds horizons 20, 41 and 53. Both
use integers, fractions, the standard library and tools in a few seconds
or less. No escaping orbit or asymptotic is tested.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def path(x: int, steps: int) -> list[int]:
    """Return all sites from time zero through the deadline."""
    sites = [x]
    for _ in range(steps):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    return sites


def cycle(n: int, last: int, y: int, check: Checker) -> int:
    """Compare first-visit invariants after a common number of steps."""
    classes = {}
    agreements = 0
    for j in range(last + 1):
        sites = path(n * 3**j, 1024)
        if not check.check(f'visit {n=} {j=} {y=}', y in sites):
            continue
        t = sites.index(y)
        check.check(f'distinct prefix {n=} {j=} {y=}', len(set(sites[:t])) == t)
        odd = [z for z in sites[:t] if z % 2]
        product = Fraction(1)
        for z in odd:
            product *= Fraction(3 * z + 1, 3 * z)
        r = len(odd)
        check.check(
            f'correction {n=} {j=} {y=}', (y << t) == 3 ** (j + r) * n * product,
        )
        invariant = 2 * (j + r) - t
        key = sites[-1], j + sum(z % 2 for z in sites[:-1])
        if key in classes:
            agreements += 1
            check.check(f'common class {n=} {j=} {y=}', classes[key] == invariant)
        classes[key] = invariant
    return agreements


def changes(x: int, h: int) -> int:
    """Count changes in the padded low h places."""
    bits = f'{x % (1 << h):0{h}b}'
    return sum(a != b for a, b in zip(bits, bits[1:]))


def digits(n: int, first: int, h: int, bound: int, check: Checker) -> int:
    """Use one multiplier for all exponents with at most bound odd steps."""
    multiplier = n * 3 ** (first + bound)
    tested = 0
    for l in range(h):
        sites = path(n * 3 ** (first + l), h)
        times = [t for t, x in enumerate(sites[:-1]) if x % 2]
        r = len(times)
        if r > bound:
            continue
        tested += 1
        terms = [2**t * 3 ** (bound - i) for i, t in enumerate(times, start=1)]
        carry = sum(terms)
        power = 3**l * multiplier
        check.check(
            f'common multiplier {n=} {first=} {h=} {bound=} {l=}',
            carry % 2 == 1
            and power + carry == (sites[-1] << h) * 3 ** (bound - r)
            and carry.bit_count() <= sum(z.bit_count() for z in terms) <= bound**2
            and abs(changes(power, h) - changes(carry, h)) == 1
            and changes(power, h) <= 2 * carry.bit_count() + 1,
        )
    return tested


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last = 12 if args.quick else 40
    horizons = (2, 7, 11) if args.quick else (2, 7, 11, 20, 41, 53)
    print('Cycle exponents through', last, 'and digit horizons', horizons)
    agreements = sum(cycle(n, last, y, check) for n in (1, 2, 5) for y in (1, 2))
    tested = sum(
        digits(n, first, h, bound, check)
        for n in (1, 7, 31)
        for first in (0, 19)
        for h in horizons
        for bound in (1, h // 2 + 1, h + 2)
    )
    print('Repeated classes', agreements, 'and digit tests', tested)
    expected = (18, 203) if args.quick else (136, 1312)
    check.check('class comparisons and digit tests', (agreements, tested) == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
