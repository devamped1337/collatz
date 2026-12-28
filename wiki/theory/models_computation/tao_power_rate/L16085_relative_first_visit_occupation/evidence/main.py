"""Check the strict cuts, the occupation convolution and the second sign.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16085_relative_first_visit_occupation/evidence/main.py
Allow a few seconds in either mode. Integer and rational arithmetic, no
external data. The finite paths do not test the limiting orders.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one positive shortcut step."""
    return (3 * x + 1 if x % 2 else x) // 2


def check_target(y: int, depth: int, check: Checker) -> tuple[int, int, int]:
    """Compare forward walks with strict inverse counts at each cut."""
    sites = Counter()
    odd = Counter()
    suffix = {}
    for x in range(1, (y << depth) + 1):
        path = [x]
        while path[-1] != y and len(path) <= depth:
            path.append(step(path[-1]))
        if path[-1] != y:
            continue
        t = len(path) - 1
        j = sum(a % 2 for a in path[:-1])
        if x % 2:
            odd[j, t - j] += Fraction(1, x)
        end = next((i for i, a in enumerate(path) if a in (1, 2)), t + 1)
        length = min(range(max(1, end)), key=lambda i: path[i] ** 16 << i)
        h = sum(a % 2 for a in path[:length])
        z = path[length]
        suffix[z] = (t - length, j - h)
        sites[z, length, h] += Fraction(1, x)

    inverse = Counter()
    predicted = Counter()
    for z, (a, b) in suffix.items():
        stack = [(z, 0, 0)]
        while stack:
            x, length, h = stack.pop()
            inverse[z, length, h] += Fraction(1, x)
            if z in (1, 2) or a + length == depth:
                continue
            stack.append((2 * x, length + 1, h))
            if x % 3 == 2:
                parent = (2 * x - 1) // 3
                if parent**16 > z**16 << (length + 1):
                    stack.append((parent, length + 1, h + 1))
        for length in range(depth - a + 1):
            for h in range(length + 1):
                weight = inverse[z, length, h] - Fraction(
                    inverse[z, length - 1, h] + inverse[z, length - 1, h - 1], 2
                )
                if not weight:
                    continue
                j, e = h + b, length + a - h - b
                predicted[j, e] += weight
                for s in range(1, depth - j - e + 1):
                    for k in range(1, s + 1):
                        predicted[j + k, e + s - k] += weight * Fraction(
                            comb(s - 1, k - 1), 1 << s
                        )
    check.check(f'strict cuts at {y}', sites == inverse)
    check.check(f'occupation atoms at {y}', predicted == odd)
    return len(suffix), sum(z % 3 == 0 for z in suffix), len(odd)


def main() -> int:
    """Test the finite paths and the entire survivor sum."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth = 6 if args.quick else 10
    targets = (1, 5, 7) if args.quick else (1, 5, 7, 11, 13, 17, 23)
    totals = [check_target(y, depth, check) for y in targets]
    counts = tuple(sum(row) for row in zip(*totals, strict=True))
    print('Depth, cuts, nonunit cuts and occupied count pairs', depth, counts)

    expected = (7, 2, 16) if args.quick else (17, 3, 140)
    check.check('cut and occupation coverage', counts == expected)

    survivors = [1]
    powers = [3 ** (16 * j) for j in range(121)]
    for t in range(1, 121):
        survivors = [
            (a + b) * (powers[j] < 1 << (15 * t))
            for j, (a, b) in enumerate(
                zip([0, *survivors], [*survivors, 0], strict=True)
            )
        ]
    signed = sum(((120 - 2 * j) ** 2 - 120) * a for j, a in enumerate(survivors))
    print('Signed survivor sum', signed)
    check.check('negative second sign', signed == -284390118848546491369273711176084476)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
