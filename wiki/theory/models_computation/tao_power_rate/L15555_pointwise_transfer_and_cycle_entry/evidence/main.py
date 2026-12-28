"""Check the height shift, crossing sites, and cancellation of the sources.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/evidence/main.py
The repository tools are required. Both modes use exact arithmetic and
take a few seconds or less. They do not test an escape or infinite sums
over all starting sites.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def contracts(y):
    """Compare the two sides after squaring the multiplier at s=3/2."""
    cube = (2 * y + 1) ** 3
    diff = (4 * y + 1) ** 3 - 4 * cube
    return diff > 0 and diff**2 > 12 * cube**2


def check_sites(check, limit):
    sites = range(1, limit + 1)
    check.check(
        'branch identity at the shifted height',
        all(8 * step(x) + 2 == (1 + 2 * (x % 2)) * (4 * x + 2) for x in sites),
    )
    check.check('first contracting site', all(contracts(y) == (y >= 11) for y in sites))
    reached = []
    for x in range(1, 11):
        y = x
        for _ in range(16):
            if y == 1:
                break
            y = step(y)
        if y == 1:
            reached.append(x)
    check.check('all starts through ten reach one', len(reached) == 10)
    matches = 0
    for level in sites:
        images = {step(x) for x in range(1, level) if step(x) >= level}
        by_class = {
            y for y in range(level, 2 * level) if y % 3 == 2 and 2 * y - 1 < 3 * level
        }
        matches += images == by_class
    check.check('exact crossing sets by level', matches == limit)


def forward(x, q, odd):
    """Sum the whole forward ray, adding its laps at one and two."""
    row = {}
    y = x
    mass = Fraction(1)
    while y not in (1, 2):
        if y in row or len(row) >= 256:
            raise ArithmeticError(f'expected a short path from {x} to the known cycle')
        row[y] = mass
        mass *= odd if y % 2 else q
        y = step(y)
    row[y] = mass / (1 - q * odd)
    row[step(y)] = row[y] * (odd if y % 2 else q)
    return row


def chain(x, y, q):
    ratio, remainder = divmod(y, x)
    if remainder or ratio < 2 or ratio & (ratio - 1):
        return 0
    return q ** (1 - ratio.bit_length())


def check_sources(check, limit):
    # q=1/3 corresponds to 3^(s-1)=2. No irrational powers are needed.
    q = Fraction(1, 3)
    odd = 3 * (1 - q)
    matches = 0
    for x in range(1, limit + 1):
        if x % 3 == 0:
            continue
        row = forward(x, q, odd)
        # Include sites off the path, and inverse steps beyond the tested chain.
        targets = set(range(1, 25)) | set(row) | {x << j for j in range(1, 9)}
        for y in targets:
            h = row.get(y, 0) - q * row.get(2 * y, 0)
            d = chain(x, y, q) - q * chain(x, 2 * y, q)
            if y % 3 == 2:
                z = (2 * y - 1) // 3
                h -= odd * row.get(z, 0)
                d -= odd * chain(x, z, q)
            if h != int(x == y) or h + d != 0:
                check.check('source balance', False, f'{x=}, {y=}, {h=}, {d=}')
                return
        matches += 1
    check.check(
        'opposite sources for every sampled unit', matches == limit - limit // 3
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 36 if args.quick else 384
    check_sites(check, limit)
    check_sources(check, limit)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
