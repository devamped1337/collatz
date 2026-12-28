"""Check strip and ground conductances on the first 64 labels.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence/main.py
The full run takes a few seconds or less using tools and FLINT rationals.
Use --quick for one strip and one ground rate. No limit is tested.
"""

from flint import fmpq as Q
from flint import fmpq_mat

from tools import Checker, evidence_parser

SIZE = 64
TOP = 32
CAPACITIES = {
    4: Q(541289130577, 92020974863040),
    8: Q(3835391669, 302116617600),
    12: Q(744528709381, 47195579249280),
}


def arrows():
    for x in range(1, SIZE + 1):
        y = (3 * x + 1) // 2 if x % 2 else x // 2
        if y <= SIZE:
            yield x - 1, y - 1, Q(1, 8 * x)


def energy(f, g):
    return sum(c * (f[i, 0] - f[j, 0]) * (g[i, 0] - g[j, 0]) for i, j, c in arrows())


def laplacian():
    matrix = fmpq_mat(SIZE, SIZE)
    for i, j, c in arrows():
        matrix[i, i] += c
        matrix[j, j] += c
        matrix[i, j] -= c
        matrix[j, i] -= c
    return matrix


def potential(matrix, lower, upper):
    """Fix one up to lower, zero from upper, and solve on the interior."""
    system = fmpq_mat(matrix)
    rhs = fmpq_mat(SIZE, 1)
    for i in range(SIZE):
        if i < lower or i >= upper - 1:
            for j in range(SIZE):
                system[i, j] = int(i == j)
            rhs[i, 0] = int(i < lower)
    return system.solve(rhs)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    matrix = laplacian()
    check.check('parallel arrows at one', matrix[0, 1] == -Q(3, 16))
    # The upper terminal includes every doubled label from below TOP.
    check.check('inward crossing', matrix[29, 59] == -Q(1, 480))
    for lower, expected in CAPACITIES.items():
        if args.quick and lower != 4:
            continue
        h = potential(matrix, lower, TOP)
        charge = matrix * h
        source = sum(charge[i, 0] for i in range(lower))
        sink = -sum(charge[i, 0] for i in range(TOP - 1, SIZE))
        check.check(
            f'strip {lower} to {TOP}',
            source == sink == energy(h, h) == expected,
        )
        check.check(
            f'zero interior current above {lower}',
            all(charge[i, 0] == 0 for i in range(lower, TOP - 1)),
        )
    for rate in [Q(1, 128), Q(3, 32)]:
        if args.quick and rate != Q(1, 128):
            continue
        killed = fmpq_mat(matrix)
        for i in range(SIZE):
            killed[i, i] += rate / (i + 1)
        u = potential(killed, 1, SIZE + 1)
        current = killed * u
        shunts = rate * sum(u[i, 0] / (i + 1) for i in range(SIZE))
        leak = rate * sum(u[i, 0] ** 2 / (i + 1) for i in range(SIZE))
        check.check(
            f'grounded currents at {rate}',
            current[0, 0] == shunts == energy(u, u) + leak
            and all(current[i, 0] == 0 for i in range(1, SIZE)),
        )
        test = potential(matrix, 4, TOP)
        check.check(
            f'mixed energy at {rate}',
            (test.transpose() * current)[0, 0] == shunts,
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
