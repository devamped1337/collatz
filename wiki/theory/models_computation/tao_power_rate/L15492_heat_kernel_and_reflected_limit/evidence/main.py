"""Check the return and crossing identities on reflected finite walks.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence/main.py
The full run takes a few seconds or less using tools and FLINT rationals.
Use --quick for one rate and fewer dates. No limiting law is tested.
"""

from itertools import pairwise

from flint import fmpq as Q
from flint import fmpq_mat

from tools import Checker, evidence_parser

SIZE = 64
SITES = range(1, SIZE + 1)


def transition(cut):
    """List incident moves from the current site, including both parents."""
    matrix = fmpq_mat(SIZE, SIZE)
    for y in SITES:
        target = (3 * y + 1) // 2 if y % 2 else y // 2
        if target <= SIZE and y != cut:
            matrix[y - 1, target - 1] += Q(1, 8)
        if 2 * y <= SIZE and 2 * y != cut:
            matrix[y - 1, 2 * y - 1] += Q(1, 16)
        if y % 3 == 2:
            x = (2 * y - 1) // 3
            if x != cut:
                matrix[y - 1, x - 1] += Q(y, 8 * x)
        matrix[y - 1, y - 1] = 1 - sum(matrix[y - 1, x - 1] for x in SITES)
    return matrix


def column(values):
    return fmpq_mat([[v] for v in values])


def returns(matrix, steps, check, label):
    """Compare first returns with unconstrained transition powers."""
    row = column(int(y == 1) for y in SITES).transpose()
    alive = fmpq_mat(row)
    diagonal = [Q(1)]
    first = [Q(0)]
    for j in range(1, steps + 1):
        row = row * matrix
        alive = alive * matrix
        first.append(alive[0, 0])
        alive[0, 0] = 0
        diagonal.append(row[0, 0])
        if diagonal[j] != sum(first[i] * diagonal[j - i] for i in range(1, j + 1)):
            check.check(f'{label} renewal at {j}', False)
            return
    check.check(
        f'{label} first returns through {steps}',
        first[1] == matrix[0, 0]
        and sum(first) + sum(alive[0, i - 1] for i in SITES) == 1,
    )
    check.check(
        f'{label} decreasing diagonal',
        all(a >= b for a, b in pairwise(diagonal)),
    )


def crossing(delta, rate, check, label):
    """Solve the discounted count equation from the terminal probabilities."""
    interior = range(5, 32)
    system = fmpq_mat(delta)
    for y in SITES:
        if y not in interior:
            for x in SITES:
                system[y - 1, x - 1] = int(x == y)
    h = system.solve(column(int(y <= 4) for y in SITES))
    charge = delta * h
    up = column(charge[y - 1, 0] if y <= 4 else 0 for y in SITES)
    down = column(-charge[y - 1, 0] if y >= 32 else 0 for y in SITES)
    check.check(
        f'{label} boundary charges',
        all(charge[y - 1, 0] == 0 for y in interior)
        and all(0 <= v[y - 1, 0] <= 1 for v in (up, down) for y in SITES)
        and sum(charge[y - 1, 0] / y for y in SITES) == 0,
    )
    killed = fmpq_mat(delta)
    for y in SITES:
        killed[y - 1, y - 1] += rate
    green = killed.solve(column(int(y == 1) for y in SITES))
    u = green * (1 / green[0, 0])
    capacity = 1 / green[0, 0]
    for name, q in [('up', up), ('down', down)]:
        count = (killed * (1 / (1 + rate))).solve(q)[0, 0]
        total = sum(q[y - 1, 0] * u[y - 1, 0] / y for y in SITES)
        check.check(
            f'{label} {name} at {rate}',
            count == (1 + rate) * total / capacity and count > 0,
        )

    def energy(f, g):
        diff = delta * g
        return sum(f[y - 1, 0] * diff[y - 1, 0] / y for y in SITES)

    for k in range(1, 5):
        power = column(u[y - 1, 0] ** k for y in SITES)
        test = column(u[y - 1, 0] ** (2 * k - 1) for y in SITES)
        check.check(
            f'{label} power {k} at {rate}',
            (2 * k - 1) * energy(power, power) <= k**2 * energy(u, test),
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    identity = fmpq_mat(SIZE, SIZE)
    for y in SITES:
        identity[y - 1, y - 1] = 1
    for cut in (None, 5):
        label = 'intact' if cut is None else 'cut'
        matrix = transition(cut)
        check.check(
            f'{label} holds and balance',
            all(matrix[y - 1, y - 1] >= Q(9, 16) for y in SITES)
            and all(
                x * matrix[y - 1, x - 1] == y * matrix[x - 1, y - 1]
                for x in SITES
                for y in SITES
            ),
        )
        returns(matrix, 8 if args.quick else 48, check, label)
        for rate in [Q(1, 128)] if args.quick else [Q(1, 128), Q(3, 32)]:
            crossing(identity - matrix, rate, check, label)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
