"""Check translations of signed targets and shape strips for L15883.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/evidence/main.py
Use --quick for K=32 only. Full mode also checks K=16,64. Python integers,
a few seconds or less. Enclose the exponential points by integer powers.
This tests finite strip transfers and multiplicities, not any moment estimate.
"""

from itertools import product

from tools import Checker, evidence_parser


SCALE = 1 << 48


def lower(k, j):
    """Return the floor of SCALE times 2^(j/k), by integer bisection."""
    left, right = SCALE, 2 * SCALE
    target = (SCALE**k) << j
    while right - left > 1:
        mid = (left + right) // 2
        if mid**k <= target:
            left = mid
        else:
            right = mid
    return left


def check_arc(check, k):
    m, width = k**3, k // 4
    ranks = range(width + 1)
    x = [lower(k, j) for j in range(k)]
    labels = [m * x[j] // SCALE + (-1) ** j * (k - 1) for j in ranks]
    for j, y in enumerate(labels):
        check.check(
            f'error on label {k}, {j}',
            (y - k) * SCALE <= m * x[j] and m * (x[j] + 1) <= (y + k) * SCALE,
        )

    count = shapes = 0
    for signs in product((-1, 1), repeat=3):
        s, t, u = signs
        target = s * labels[0] + t * labels[width] + u * labels[width // 2] + k // 2
        check.check(f'target scale {k}, {signs}', m <= 2 * abs(target) <= 8 * m)
        images = set()
        selected = 0
        for a, b, c in product(ranks, repeat=3):
            if abs(s * labels[a] + t * labels[b] + u * labels[c] - target) > k:
                continue
            selected += 1
            for h in range(width):
                i, j, l = a + h, b + h, c + h
                images.add((i, j, l, h))
                error = m * (s * x[i] + t * x[j] + u * x[l]) - target * x[h]
                check.check(
                    f'target strip {k}, {signs}, {a}, {b}, {c}, {h}',
                    abs(error) + 3 * m + abs(target) <= 9 * k * SCALE,
                )
        check.check(f'target images {k}, {signs}', len(images) == selected * width > 0)
        count += selected

    # Retain distinct offset triples, possibly realized at several starting ranks.
    offsets = set()
    for base in ranks:
        for a, b, c in product(range(width - base + 1), repeat=3):
            gap = labels[base] - labels[base + a] - labels[base + b] + labels[base + c]
            if abs(gap) <= k:
                offsets.add((a, b, c))
    images = set()
    for a, b, c in sorted(offsets):
        if len({0, a, b, c}) == 4:
            shapes += 1
        for h in range(width):
            images.add((h, h + a, h + b, h + c))
            error = x[h] - x[h + a] - x[h + b] + x[h + c]
            check.check(
                f'shape strip {k}, {a}, {b}, {c}, {h}',
                m * (abs(error) + 4) <= 11 * k * SCALE,
            )
    check.check(f'shape images {k}', len(images) == len(offsets) * width > 0)
    return count, len(offsets), shapes


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    expected = {16: (32, 9, 0), 32: (32, 20, 2), 64: (37, 40, 6)}
    for k in (32,) if args.quick else expected:
        actual = check_arc(check, k)
        check.check(
            f'signed triples, shapes, and proper shapes at {k}', actual == expected[k]
        )
        print('K, signed triples, shapes, four distinct ranks', k, *actual)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
