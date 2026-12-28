"""Exact tests of interval labels, gap counts and common offsets.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15824_cycle_multiplicities_near_predicted_lines/evidence/main.py
Uses shared tools and the standard library only. No input files.
No logarithm is rounded in floating point. Quick mode takes interval
lengths through eight and full mode through twenty. The lattice points
and test weights are not assumed to correspond to integer cycles.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd

from tools import Checker, evidence_parser


@lru_cache(maxsize=4096)
def floor_log(b):
    # Exact floor of b log_2 3, including negative b by irrationality.
    if b < 0:
        return -1 - floor_log(-b)
    return (3**b).bit_length() - 1


def positive(a, b):
    # Sign test for a + b log_2 3 with integral coefficients.
    return a + floor_log(b) >= 0 if b else a > 0


def small(r, length, scale):
    return floor_log(r * scale) - length * scale in (-1, 0)


def admissible(h):
    for k in range(1, 2 * h + 1):
        p = (floor_log(2 * k) + 1) // 2
        if gcd(k, p) == 1 and small(k, p, 2 * h):
            yield k, p


def nearer(r, length, j, k, p):
    # Test |length - r theta| < j |k theta - p|/8.
    s = j if positive(-p, k) else -j
    return positive(-s * p - 8 * length, s * k + 8 * r) and positive(
        -s * p + 8 * length, s * k - 8 * r
    )


def check_line(h, start, k, p):
    twice_center = 2 * start + h
    label = (floor_log(k * twice_center) - p * twice_center + 1) // 2
    off, on = [], []
    for r in range(max(1, start), start + h + 1):
        for length in range(r, 2 * r + 1):
            if k * length - p * r == label:
                if start == 0 and (r % k or length % p):
                    return False
                on.append((r, length))
            else:
                if small(r, length, 4 * k):
                    return False
                off.append((r, length))
    if k * (len(on) - 1) > h:
        return False
    for j in range(2, len(on) + 1):
        if sum(nearer(r, length, j, k, p) for r, length in on) >= j:
            return False
    for scale in (1, 2, 4, 8, 16, 32, 64):
        if scale * sum(small(r, length, scale) for r, length in off) > 24 * h:
            return False
    return True


def lines(h):
    choices = list(admissible(h))
    return bool(choices) and all(
        check_line(h, start, k, p)
        for k, p in choices
        for start in (0, 1, h, 2 * h + 1, 61)
    )


def exceptions():
    # Overlap the intervals deliberately and assign varied positive
    # multiplicities to the pairs in the union of failures.
    failures = set()
    total = 0
    for start, h in ((0, 7), (6, 4), (9, 10), (16, 3)):
        total += h
        k, p = next(admissible(h))
        c = 2 * start + h
        label = (floor_log(k * c) - p * c + 1) // 2
        for r in range(max(1, start), start + h + 1):
            for length in range(r, 2 * r + 1):
                if k * length - p * r != label:
                    failures.add((r, length))

    def weight(r, length):
        return 1 + (r * length + 2 * r) % 19

    values = sorted((weight(*pair) for pair in failures), reverse=True)
    for j in range(1, len(values) + 1):
        # Use 1/ceil(48 L/j), at most the proof threshold.
        scale = (48 * total + j - 1) // j
        deleted = [weight(r, n) for r, n in failures if small(r, n, scale)]
        if len(deleted) >= j or sum(deleted) > sum(values[: j - 1]):
            return False
    return True


def lower(k, p):
    if not (gcd(k, p) == 1 and positive(-p, k) and small(k, p, k)):
        return False
    if not 3**971 < 2**1539:
        return False
    count = 0
    for r in range(1, 16 * k + 101):
        length = floor_log(r) + 1
        # The upper bound 1539/971 avoids most very large powers.
        if 4 * k * (971 * length - 1539 * r) >= 971:
            continue
        if not small(r, length, 4 * k):
            continue
        count += 1
        v = k * length - p * r
        if 4 * r <= 3 * k or not 0 < 3 * v * k < 4 * r:
            return False
        for t in range(1, k // 4 + 1):
            residue = (r * t * p) % length
            if not 0 < 3 * t * v < r or min(residue, length - residue) != t * v:
                return False
    return count > 0


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for h in range(1, 9 if args.quick else 21):
        checker.check(f'all directions at interval length {h}', lines(h))
    checker.check('overlaps and multiplicity deletion', exceptions())
    # For the fixed point -1 in [9/10,19/10] the predicted label
    # at H=k=1, p=2 is -1. The line through the origin differs.
    checker.check(
        'translated interval',
        positive(-13, 14) and positive(23, -14) and 1 - 2 == -1 and not small(1, 1, 4),
    )
    for k, p in ((2, 3), (7, 11), (12, 19), (53, 84)):
        checker.check(f'lower approximant at {k}', lower(k, p))
    s, w = F('0.073074'), F('4.12')
    u = F(91, 20)
    checker.check('elementary pair count', u * s / (1 + (1 + u) * s) < F('0.236551'))
    checker.check('elementary total', u * s == F('0.3324867'))
    checker.check('elementary progression', 1 / (2 * u + 2) == F(10, 111))
    checker.check('off the line', s / (1 + s) < F('0.068098'))
    checker.check('occupied pairs', w * s / (1 + (1 + w) * s) < F('0.219094'))
    checker.check('all tiled cycles', w * s == F('0.30106488'))
    b = 1 / (2 * w + 2)
    checker.check('common progression', (1 - b) / (2 * w + 1) == b == F(25, 256))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
