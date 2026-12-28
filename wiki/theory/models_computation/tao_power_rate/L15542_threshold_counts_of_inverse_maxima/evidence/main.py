"""Check inverse maxima, strict thresholds, and deletion of periodic sites.

From the repository root use uv run --no-sync python and this file.
Use only integers and fractions, the standard library and tools.
The full run checks depths through six in a few seconds, --quick through four.
These checks test finite steps of the proof. They give no instance of escape,
no extra cycle and no test of eventual stabilization.
"""

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def units(stop):
    return (y for y in range(1, stop, 2) if y % 3)


def step(x):
    q = 3 * x + 1
    return q // (q & -q)


@cache
def offset(n, residue):
    if not n:
        return Fraction(0)
    return max(
        (1 + 3 * offset(n - 1, (q // 3) % 3**n)) / (1 << g)
        for g in range(1, n + 4)
        if (q := residue << g) % 9 in (4, 7)
    )


def gain(n, y):
    return y / (y - offset(n, y % 3 ** (n + 1)))


def sources(n, y):
    """Enumerate actual integer paths, allowing one extra gap at each edge."""
    if not n:
        yield y
        return
    for g in range(1, n + 5):
        x, remainder = divmod((y << g) - 1, 3)
        if not remainder and x % 3:
            yield from sources(n - 1, x)


def direct(n, y):
    best = Fraction(0)
    for x in sources(n, y):
        value = Fraction(1)
        for _ in range(n):
            value *= Fraction(3 * x + 1, 3 * x)
            x = step(x)
        if x != y:
            raise ValueError('incorrect terminal on enumerated path')
        best = max(best, value)
    return best


def period_sites(n):
    """Check every possible site using the affine bound for a return at n."""
    q = 1 << (3**n).bit_length()
    bound = (Fraction(3, 2) ** n - 1) * q / (q - 3**n)
    for y in units(1 + int(bound)):
        x = y
        for _ in range(n):
            x = step(x)
        if x == y:
            yield y


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 4 if args.quick else 6
    expected = {
        Fraction(16, 15): [0, 1, 3, 4, 4, 4],
        Fraction(17, 16): [0, 1, 4, 4, 4, 4],
        Fraction(22, 21): [0, 3, 4, 4, 4, 4],
        Fraction(23, 22): [1, 4, 4, 4, 4, 4],
        Fraction(65, 64): [5, 11, 13, 17, 21, 26],
        Fraction(4, 3): [0, 0, 0, 0, 0, 0],
    }
    counts = {r: [] for r in expected}
    previous = {r: set() for r in expected}
    periodic = set()
    for n in range(1, depth + 1):
        # The lowest threshold in the table has 1/(1-exp(-t)) = 65.
        bound = 65 * (Fraction(3, 2) ** n - 1)
        row = {y: direct(n, y) for y in units(1 + int(bound))}
        check.check(
            f'depth {n} recovers all gains through the height bound',
            all(value == gain(n, y) for y, value in row.items()),
        )
        periodic.update(period_sites(n))
        check.check(f'depth {n} detects only the known cycle', periodic == {1})
        check.check(f'depth {n} allows repeated visits', row[1] == Fraction(4, 3) ** n)
        for r in expected:
            active = {y for y, value in row.items() if value > r} - periodic
            counts[r].append(len(active))
            if n >= 2:
                crossings = {
                    y
                    for y in units(6 * 3**n)
                    if y not in periodic and gain(n - 1, y) <= r < gain(n, y)
                }
                check.check(
                    f'depth {n} and threshold {r} count the new sites in the list',
                    crossings == {y for y in active - previous[r] if y < 6 * 3**n},
                )
                if bound < 6 * 3**n:
                    check.check(
                        f'depth {n} covers every new site at {r}',
                        crossings == active - previous[r],
                    )
            previous[r] = active
    for r, sizes in counts.items():
        check.check(f'active counts at {r}', sizes == expected[r][:depth], str(sizes))
    check.check('endpoint equality at eleven', gain(1, 11) == Fraction(22, 21))
    check.check(
        'unit restriction excludes the predecessor three',
        step(3) == 5 and gain(1, 5) == Fraction(40, 39),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
