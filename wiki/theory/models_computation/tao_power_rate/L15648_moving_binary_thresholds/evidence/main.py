"""Check the rotation block estimate for increasing rational heights.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence/main.py
Both modes use rational phase multipliers. The finite supremum and
rotation tests do not check an asymptotic estimate.
"""

from fractions import Fraction as Q
from itertools import pairwise

from tools import Checker, evidence_parser


def normalize(u):
    while u < 1:
        u *= 2
    while u >= 2:
        u /= 2
    return u


def weight(lo, hi, phase):
    """Sum reciprocal boundaries in the interval [lo,hi)."""
    b = normalize(phase / lo) * lo
    total = Q(0)
    while b < hi:
        total += 1 / b
        b *= 2
    return total


def test_block(check, heights, q):
    lo, hi = heights[0], heights[-1]
    shifts = [normalize(Q(3**j)) for j in range(q)]
    # The sum for the whole interval decreases between boundary events.
    phases = {normalize(z / s) for z in (lo, hi) for s in shifts}
    phases.add(Q(1))
    maximum = Q(0)
    for phase in phases:
        row = [phase * s for s in shifts]
        whole = sum(weight(lo, hi, u) for u in row)
        parts = sum(weight(a, b, u) for a, b in pairwise(heights) for u in row)
        maximum = max(maximum, whole)
        check.check(f'sliding sum at {lo}, {hi}, {q}, {phase}', whole == parts)
    bound = 12 / lo + 3 * q * (1 / lo - 1 / hi)
    check.check(f'block bound at {lo}, {hi}, {q}', maximum <= bound)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    blocks = [(3, 2), (8, 5), (19, 12), (65, 41)]
    for p, q in blocks[:2] if args.quick else blocks:
        # The grid comparison uses abs(q log_2(3) - p) < 1/q.
        check.check(
            f'grid precision at {q}',
            2 ** (p * q - 1) < 3 ** (q * q) < 2 ** (p * q + 1),
        )
        for heights in (
            [Q(1), Q(1), Q(4, 3), Q(4, 3), Q(16, 9)],
            [Q(3), Q(5), Q(13), Q(48)],
            [Q(8), Q(8) + Q(1, q**2), Q(8) + Q(2, q**2)],
            [Q(11), Q(11)],
        ):
            test_block(check, heights, q)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
