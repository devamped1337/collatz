"""Check the strict duration convolution and the positive expansion at one root.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence/main.py
Use --quick for shorter durations and fewer roots. Integer comparisons
and exact rational weights test finite identities only. The limiting
estimates and the behavior of escaping starts are not tested.
"""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def forward(z, h):
    """List starts reaching z strictly at time h, allowing initial halvings."""
    rows = defaultdict(list)
    target = z**128
    for x in range(1, (z << h) + 1):
        y = x
        sites = []
        for _ in range(h):
            sites.append(y)
            y = step(y)
        if y == z and all(v**128 > target << (h - t) for t, v in enumerate(sites)):
            rows[sum(v % 2 for v in sites)].append(x)
    return rows


def inverse(z, depth):
    """Read only complete odd gaps. Keep the mass at each count and duration."""
    mass = defaultdict(Q)

    def visit(y, k, u):
        mass[k, u] += Q(3**k, 1 << u)
        for g in range(1, depth - u + 1):
            v, remainder = divmod((y << g) - 1, 3)
            if not remainder and v**128 > z**128 << (u + g):
                visit(v, k + 1, u + g)

    visit(z, 0, 0)
    return mass


def defects(z, depth):
    """Subtract the independent last gap before allowing initial halvings."""
    mass = inverse(z, depth)
    errors = {}
    for u in range(depth + 1):
        for k in range(u + 1):
            diff = mass[k, u]
            if k:
                diff -= sum(mass[k - 1, u - g] / (1 << g) for g in range(1, u + 1))
            if diff:
                errors[k, u] = diff
    return errors


def pulse(x, n, phase):
    """Cross a threshold with multiplier phase, using direct height increments."""
    height = Q(x)
    scale = Q(1)
    for _ in range(n + 1):
        lo = height
        if x % 2:
            scale /= 3
            height += scale
        x = step(x)
        scale *= 2
    b = phase
    while b / 2 >= lo:
        b /= 2
    while b < lo:
        b *= 2
    return 1 / b if b < height else Q(0)


def test_root(check, z, depth):
    errors = defects(z, depth)
    for h in range(depth + 1):
        starts = forward(z, h)
        row = []
        for j in range(h + 1):
            predicted = sum(
                diff * Q(comb(h - u, j - k), 1 << (h - u))
                for (k, u), diff in errors.items()
                if 0 <= j - k <= h - u
            )
            actual = Q(len(starts[j]) * 3**j, 1 << h)
            check.check(f'duration row at {z}, {h}, {j}', predicted == actual)
            row.append(predicted)

        # At age zero test both ends of every occupied count interval exactly.
        phases = {Q(1), Q(3, 2), Q(9, 8)}
        for j, values in starts.items():
            if values:
                phases.add(Q(z, 3**j))
                phases.add(Q(3 * z + 1, 3 ** (j + 1)))
        for r in (0, 1, 4):
            for phase in sorted(phases):
                direct = sum(
                    pulse(x, h + r, phase) for values in starts.values() for x in values
                )
                shifted = sum(
                    weight * pulse(z, r, phase * 3**j)
                    for j, weight in enumerate(row)
                    if weight
                )
                check.check(
                    f'positive sum at {z}, {h}, {r}, {phase}', shifted == direct
                )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last = (6, 7) if args.quick else (10, 13)
    for z in range(1, last + 1, 2):
        test_root(check, z, depth)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
