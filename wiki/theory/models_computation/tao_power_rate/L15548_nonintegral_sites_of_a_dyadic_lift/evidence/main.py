"""Compare formal shortcut sites with the triples at bounded relative height.

Run from the repository root with uv run --no-sync python and this file.
Both modes take seconds or less and use exact integers and fractions. Add
--quick for a lower height. The height unit is formal. No finite value of
the infinite series or instance of the convergence hypothesis is assumed.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def from_ray(c, p):
    """Reverse individual shortcut steps until the dyadic denominator clears."""
    sites = {}
    for n in range(1, 7 * p // 2 + 1):
        # The real value and relative height share denominator q.
        q = 1 << n
        states = [(-1, 0, c * 3**n - q, 3**n)]
        while q > 1:
            previous = []
            for b, e, a, d in states:
                if d <= 3**p * q:
                    key = (b, e, Fraction(a, q))
                    height = Fraction(d, q)
                    if sites.setdefault(key, height) != height:
                        raise ValueError('padding changed relative height')
                previous.append((2 * b, e + 1, a, d))
                u = a - q // 2
                if u % 3 == 0:
                    if (2 * b - 1) % 3 or d % 3:
                        raise ValueError('an inverse step lost the integer numerators')
                    previous.append(((2 * b - 1) // 3, 0, u // 3, d // 3))
            states = previous
            q //= 2
    return sites


def by_triples(c, p):
    """Reverse the reflected map from one, omitting its fixed loop."""
    sites = {}
    stack = [(1, 0)]
    while stack:
        v, t = stack.pop()
        if t + 1 < p:
            stack.append((2 * v, t + 1))
        if v != 1 and (2 * v + 1) % 3 == 0:
            stack.append(((2 * v + 1) // 3, t))
        if v % 2 == 0:
            continue
        k = 1
        h = 3**t * Fraction(3, 2)
        while h <= 3**p:
            for e in range(k):
                height = (1 << e) * h
                if height <= 3**p:
                    value = (1 << e) * (c * h - v)
                    key = (-(v << e), e, value)
                    if key in sites or value.denominator != 1 << (k - e):
                        raise ValueError('repeated site or incorrect denominator')
                    sites[key] = height
            k += 1
            h *= Fraction(3, 2)
    return sites


def cycle(laps, check):
    """Lift the path from one through extra laps to the even target two."""
    b, u, h = Fraction(-1), Fraction(2), Fraction(1)
    vertices = set()
    for j in range(laps + 1):
        g = 1 if j == 0 else 2
        b = ((1 << g) * b - 1) / 3
        u = ((1 << g) * u - 1) / 3
        h *= Fraction(1 << g, 3)
        vertices.add((b, u))
        check.check(
            f'ratio after {j} laps', u == 1 and u / h == 2 * Fraction(3, 4) ** (j + 1)
        )
    check.check('distinct vertices over one', len(vertices) == laps + 1)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    p = 6 if args.quick else 9
    counts = []
    for c in (3, 5, 7, 9, 21):
        sites = from_ray(c, p)
        check.check(f'C={c}, exact sites and heights', sites == by_triples(c, p))
        check.check(
            f'C={c}, positive values with the required scale',
            all(0 < u == c * h + b for (b, _, u), h in sites.items()),
        )
        far = sum(Fraction(1, 16) < u % 1 < Fraction(15, 16) for _, _, u in sites)
        counts.append((len(sites), far))
    expected = (
        [(88, 71), (88, 82), (88, 84), (88, 75), (88, 80)]
        if args.quick
        else [(306, 270), (306, 291), (306, 280), (306, 279), (306, 287)]
    )
    check.check(
        'all nonintegral and far from integers', counts == expected, str(counts)
    )
    cycle(p, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
