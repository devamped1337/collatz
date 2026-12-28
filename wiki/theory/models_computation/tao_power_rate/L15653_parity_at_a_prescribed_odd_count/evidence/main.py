"""Check the two signed fair kernels and their full-period shortcut interpretation.

Run from the root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/evidence/main.py
Integer arithmetic, a few seconds or less. No limiting or incomplete-period test.
"""

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def choose(q, r):
    return comb(q, r) if 0 <= r <= q else 0


def difference(q, up, d):
    return sum(
        (-1) ** (d - j) * comb(d, j) * 2**j * choose(q - j, up - j)
        for j in range(d + 1)
    )


def sample(q, up, d):
    return sum(
        (-1) ** (d - j) * choose(up, j) * choose(q - up, d - j) for j in range(d + 1)
    )


def kernels(limit, degree, check):
    differences = killed = 0
    for q in range(1, limit + 1):
        for up in range(q + 1):
            k = 2 * up - q
            for d in range(min(degree, q) + 1):
                check.check(
                    f'sampling at {q}, {up}, {d}',
                    comb(q, d) * difference(q, up, d) == comb(q, up) * sample(q, up, d),
                )
                differences += 1
            if k >= 0 and q >= 2:
                b0 = comb(q, up) - choose(q, up + 1)
                b2 = 4 * (choose(q - 2, up - 2) - choose(q - 2, up + 1))
                check.check(
                    f'reflection at {q}, {k}',
                    q * (q - 1) * (b2 - 3 * b0) == b0 * (k * k + 2 * k - 3 * q),
                )
                killed += 1
    return differences, killed


def shortcut(limit, check):
    starts = 0
    for q in range(2, limit + 1):
        signs = Counter()
        second = Counter()
        ballot = Counter()
        for x in range(1, 2**q + 1):
            y = x
            k = low = 0
            for _ in range(q):
                if y % 2:
                    k -= 1
                    y = (3 * y + 1) // 2
                else:
                    k += 1
                    y //= 2
                low = min(low, k)
            signs[k] += (-1) ** x
            second[k] += 1 - 4 * (x % 4 == 2)
            if low == 0:
                ballot[k] += 4 * (x % 4 == 0) - 3
            starts += 1
        for up in range(q + 1):
            k = 2 * up - q
            check.check(f'parity at {q}, {k}', signs[k] == difference(q, up, 1))
            check.check(f'degree two at {q}, {k}', second[k] == difference(q, up, 2))
            b0 = comb(q, up) - choose(q, up + 1) if k >= 0 else 0
            check.check(
                f'ballot at {q}, {k}',
                q * (q - 1) * ballot[k] == b0 * (k * k + 2 * k - 3 * q),
            )
    return starts


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, degree, depth = (20, 4, 9) if args.quick else (100, 8, 15)
    differences, killed = kernels(limit, degree, check)
    starts = shortcut(depth, check)
    print(
        'Unrestricted kernels, reflected kernels, full-period starts',
        differences,
        killed,
        starts,
    )
    check.check('complete periods', starts == 2 ** (depth + 1) - 4)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
