"""Check derivative weights, translations and residue neighborhoods.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15568_coefficient_heights_at_separated_sites/evidence/main.py
All tests use integers. Full mode includes the multivariable
quadratic and nonsquarefree chains. Quick mode uses smaller lists.
Both take a few seconds or less and do not prove the asymptotic
estimates.
"""

from collections import Counter
from itertools import product
from math import comb, lcm, prod

from tools import Checker, evidence_parser


def powers(s, d):
    return sorted(
        (v for v in product(range(d + 1), repeat=s) if sum(v) <= d),
        key=lambda a: (sum(a), a),
    )


def matrix(indices, z):
    """Columns are coefficients, rows are Hasse derivatives."""
    return [
        [
            prod(
                comb(b, a) * t ** (b - a) if b >= a else 0
                for a, b, t in zip(alpha, beta, z, strict=True)
            )
            for beta in indices
        ]
        for alpha in indices
    ]


def apply(rows, vals):
    return tuple(sum(v * x for v, x in zip(row, vals, strict=True)) for row in rows)


def ideals(s, d, mods):
    inds = powers(s, d)
    b = len(inds)
    delta = prod(mods[sum(a)] for a in inds)
    preds = []
    count = 0
    for alpha in inds:
        preds.append(
            sum(
                1 << j
                for j, beta in enumerate(inds)
                if all(x <= y for x, y in zip(beta, alpha, strict=True))
            )
        )
    for mask in range(1 << b):
        chosen = [i for i in range(b) if mask >> i & 1]
        if any(preds[i] & mask != preds[i] for i in chosen):
            continue
        count += 1
        if prod(mods[sum(inds[i])] for i in chosen) ** b < delta ** len(chosen):
            return False, count
    return True, count


def shifts(s, mods):
    d = len(mods) - 1
    inds = powers(s, d)
    periods = [mods[i] // mods[i + 1] for i in range(d)]
    period = lcm(*periods)
    weights = [mods[sum(a)] for a in inds]
    cases = 0
    for v in product((-2, 0, 1), repeat=s):
        u = tuple(-i for i in v)
        a = matrix(inds, v)
        inv = matrix(inds, u)
        shift = matrix(inds, tuple(period * i for i in v))
        for j, w in enumerate(weights):
            unit = tuple(int(i == j) for i in range(len(inds)))
            if apply(a, apply(inv, unit)) != unit:
                return False, cases
            if any(row[j] * w % m for row, m in zip(shift, weights, strict=True)):
                return False, cases
            cases += 1
    return True, cases


def rows_test(quick):
    cases = [(1, (24, 12, 3, 1)), (2, (4, 2, 1)), (2, (60, 12, 4, 1))]
    if not quick:
        cases.extend([(3, (18, 3, 1)), (2, (108, 54, 9, 3, 1))])
    counts = [0, 0]
    for s, mods in cases:
        for i, (ok, n) in enumerate((ideals(s, len(mods) - 1, mods), shifts(s, mods))):
            if not ok:
                return False, counts
            counts[i] += n
    return True, counts


def outputs(quick):
    mods = (4, 2, 1)
    inds = powers(2, 2)
    weights = [mods[sum(a)] for a in inds]
    cells = prod(weights)
    for z in [(0, 0), (1, 3)] if quick else [(0, 0), (1, 3), (2, -1), (31, 29)]:
        mat = matrix(inds, z)
        tab = Counter()
        for coeffs in product(range(4), repeat=len(inds)):
            target = tuple(
                y % m for y, m in zip(apply(mat, coeffs), weights, strict=True)
            )
            tab[target] += 1
        if len(tab) != cells or set(tab.values()) != {4 ** len(inds) // cells}:
            return False
    return True


def neighborhood(limit):
    found = False
    # Degree three, so 3! clears the Newton denominators.
    inds = powers(1, 3)
    cases = 0
    for mod in range(2, limit + 1):
        for z in range(mod):
            mat = matrix(inds, (z,))
            for coeffs in product(range(-2, 3), repeat=4):
                f = apply(mat, coeffs)
                jet = [t * mod**i for i, t in enumerate(f)]
                in_kernel = all(t % mod**3 == 0 for t in jet)
                on_class = all(
                    sum(c * (z + mod * v) ** i for i, c in enumerate(coeffs)) % mod**3
                    == 0
                    for v in range(4)
                )
                if in_kernel and not on_class:
                    return False, cases
                if on_class and not in_kernel:
                    found = True
                    if any((6 * t) % mod**3 for t in jet):
                        return False, cases
                cases += 1
    return found, cases


def exact_counts():
    jets = set()
    values = set()
    for a, b, c, d in product(range(8), repeat=4):
        jets.add((a % 8, b % 4, c % 2))
        values.add(tuple((a + b * x + c * x**2 + d * x**3) % 8 for x in (0, 2, 4, 6)))
    return (
        len(jets) == 64
        and len(values) == 32
        and all(x * (x - 2) % 8 == 0 for x in (0, 2, 4, 6))
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    c = Checker()
    ok, (i, t) = rows_test(args.quick)
    c.check(f'Weight inequalities on {i} lower ideals and {t} translation tests', ok)
    c.check('All coefficient outputs for two quadratic variables', outputs(args.quick))
    ok, n = neighborhood(3 if args.quick else 7)
    c.check(f'Factorial bound and strict inclusion on {n} polynomial tests', ok)
    c.check(
        'Exactly 32 functions and 64 derivative outputs modulo eight', exact_counts()
    )
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
