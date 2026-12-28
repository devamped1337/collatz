"""Compare exact modular weights to counts obtained by splitting off binary words.

From the repository root run
uv run --no-sync python \
wiki/theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/evidence/main.py
The only dependencies are the standard library and the repository tools.
Both modes use integers and fractions and take a few seconds or less.
The quick mode uses fewer moduli and shorter words. These samples verify
finite changes of variables, not any limiting frequency.
"""

from collections import Counter
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def weights(q):
    """Descend from the caps using the modular inequalities alone."""
    half = (q + 1) // 2
    vector = [Q(1, x or q) for x in range(q)]
    vector[1] = Q(1, q + 1)
    for _ in range(128):
        new = [
            min(
                vector[x], vector[x * half % q] / 2 + 2 * vector[(3 * x + 1) * half % q]
            )
            for x in range(q)
        ]
        if new == vector:
            return vector
        vector = new
    raise ArithmeticError(f'modular iteration did not stabilize at {q}')


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def expense(x, b):
    return Q(1, b + x - 1) if x % 2 else Q(4, b + 3 * x)


def continuation(x, b, costs):
    """Price every true step to one without clipping at any intermediate site."""
    path = []
    while x not in costs:
        if len(path) >= 256:
            raise ArithmeticError(f'hit check exhausted at {x}')
        path.append(x)
        x = step(x)
    total = costs[x]
    for x in reversed(path):
        total = expense(x, b) + (2 * total if x % 2 else total / 2)
        costs[x] = total
    return total


def projected(q, k, costs):
    """Sum contributions in the original class and its ternary image."""
    counts = Counter()
    b = q + 1
    step_size = 1 << k
    for a in range(1, step_size + 1):
        if a > 1 and a * continuation(a, b, costs) < 1:
            counts[a % step_size, a % 9] += 1
        y = a
        slope = 1
        factor = Q(1)
        terms = []
        for i in range(k):
            terms.append((y, slope << (k - i), factor))
            if y % 2:
                slope *= 3
                factor *= 2
            else:
                factor /= 2
            y = step(y)
        for first in range(1, 10):
            # Each of the nine classes advances by nine times the odd slope.
            last = y + slope * ((q - a) // step_size)
            for z in range(y + slope * first, last + 1, 9 * slope):
                m = (z - y) // slope
                d = a + step_size * m
                total = factor * continuation(z, b, costs)
                total += sum(c * expense(x + shift * m, b) for x, shift, c in terms)
                if d * total < 1:
                    counts[a % step_size, (a + step_size * first) % 9] += 1
    return counts


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    levels = (0, 2, 4) if args.quick else (0, 2, 4, 6)
    moduli = (81, 203, 205) if args.quick else (81, 203, 205, 729, 2047)
    totals = []
    previous = set()
    for q in moduli:
        vector = weights(q)
        costs = {1: Q(1, q + 1)}
        labels = range(2, q + 1)
        priced = [min(Q(1, d), continuation(d, q + 1, costs)) for d in labels]
        coordinates = [vector[d % q] for d in labels]
        check.check(f'all clipped coordinates at {q}', priced == coordinates)
        better = {d for d in labels if d * vector[d % q] < 1}
        check.check(f'monotonicity through {q}', previous <= better)
        previous = better
        totals.append(len(better))
        for k in levels:
            direct = Counter((d % (1 << k), d % 9) for d in better)
            counted = projected(q, k, costs)
            check.check(f'classes modulo 2^{k} and 9 at {q}', counted == direct)
        if q in (203, 205):
            winner = max(range(1, q + 1), key=lambda d: vector[d % q])
            check.check(f'leading label at {q}', winner == (3 if q == 203 else 7))
        if q == 81:
            check.check('complete first improved set', better == {2, 3, 4, 5, 8})
    print('Improved counts', totals)
    expected = [5, 11, 11] if args.quick else [5, 11, 11, 27, 71]
    check.check('total improved labels at every modulus', totals == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
