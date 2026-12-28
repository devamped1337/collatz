"""Check the two-step recurrence, cancellation and numerical margins.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/evidence/main.py
Expect seconds with tools, standard integers and exact fractions. Full mode
uses 113 targets through depth 52, --quick uses ten through depth twelve.
The comparisons use L14166 and do not test the asymptotic estimate.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def walk(x, depth):
    """Follow exactly depth odd returns, including any repeated visits."""
    h = 0
    for _ in range(depth):
        x = 3 * x + 1
        gap = (x & -x).bit_length() - 1
        x >>= gap
        h += gap
    return x, h


def winners(y, depth):
    """Compare the least direct parent with each possible shorter winner."""
    row = [(y, 0)]
    for i in range(1, depth + 1):
        z, h = row[-1]
        for gap in range(1, 5):
            x, rem = divmod((z << gap) - 1, 3)
            if not rem and x % 3:
                break
        else:
            raise ValueError(f'no unit parent of {z}')
        t = h + gap
        for v in range(1, min(h - i, z.bit_length()) + 1):
            u, rem = divmod(z, 3 << v)
            if 0 < rem < 1 << v and gcd(u, 6) == 1:
                if u << t < x << (h - v) and walk(u, i) == (y, h - v):
                    x, t = u, h - v
        row.append((x, t))
    return row


def compare(check, y, depth):
    row = winners(y, depth)
    edges = list(zip(row[:-1], row[1:], strict=True))
    changes = [t - h for (_, h), (_, t) in edges]
    beta = [
        Fraction(2) ** d * x - 3 * z
        for ((x, _), (z, _)), d in zip(edges, changes, strict=True)
    ]
    check.check(f'changes at {y}', max(changes) <= 4 and all(0 < b <= 1 for b in beta))
    c = [11 if z % 3 == 1 else 7 for z, _ in row]
    pairs = cycles = 0
    for a in range(depth - 1):
        start, initial = row[a]
        weights = []
        errors = []
        for j in range((depth - a) // 2 + 1):
            z, h = row[a + 2 * j]
            t = 5 * j + 6 - (h - initial)
            w = (23 * z - c[a + 2 * j]) << t
            weights.append(w)
            check.check(
                f'size at {y}, {a}, {j}',
                12 * start << (j + 6) <= w and w * 9**j <= 23 * start * 64 * 32**j,
            )
            if not j:
                continue
            pairs += 1
            i = a + 2 * j - 2
            previous = 5 * (j - 1) + 6 - (row[i][1] - initial)
            error = 9 * w - 32 * weights[-2]
            errors.append(error)
            offset = Fraction(2) ** changes[i + 1] * beta[i] + 3 * beta[i + 1]
            expected = 32 * 2**previous * c[i] - 2**t * (23 * offset + 9 * c[i + 2])
            check.check(f'error at {y}, {a}, {j}', error == expected)
            if changes[i : i + 2] in ([2, 3], [3, 2]) and c[i] == c[i + 2]:
                check.check(f'cancellation at {y}, {a}, {j}', error == 0)
                cycles += 1
        u = Fraction(9, 32)
        total = 32 * weights[0] + sum(b * u**j for j, b in enumerate(errors))
        expected = 32 * weights[-1] * u ** len(errors)
        check.check(f'telescoping at {y}, {a}', total == expected)
    return pairs, cycles, sum(d < 0 for d in changes)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth = 12 if args.quick else 52
    targets = {y for y in range(5, 30 if args.quick else 252) if gcd(y, 6) == 1}
    targets.add(1969)
    if not args.quick:
        for k in range(4, 31):
            modulus = 3 ** (k + 1)
            for c in (7, 11):
                y = c * pow(23, -1, modulus) % modulus
                targets.add(y if y % 2 else y + modulus)
    counts = [compare(check, y, depth) for y in sorted(targets)]
    pairs, cycles, drops = map(sum, zip(*counts, strict=True))
    expected = (10, 360) if args.quick else (113, 76388)
    check.check('target and pair counts', (len(targets), pairs) == expected)
    check.check('duration decreases', drops > 0)
    check.check('alternating pairs', cycles > 0 if args.quick else cycles == 8577)
    check.check('equality witness', winners(1969, 8)[8] == (20139013, 26))
    check.check('power comparisons', 9**25 > 2**79 and 32**5 > 2**9 * 9**5)
    check.check('divisibility margin', 41 * (7 * 16 - 1) > 100 * (9 * 4 + 2))
    check.check(
        'first interval bound',
        100 * (3 * 64 // 4 - 1) * (15 * 64 // 4 - 43) >= 7 * 64**2 * 32,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
