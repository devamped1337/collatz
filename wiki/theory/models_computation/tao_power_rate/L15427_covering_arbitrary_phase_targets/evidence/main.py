"""Check the target description and the reverse walk equation exactly.

Run from the repository root with uv run --no-sync python and this file.
Use rational intervals and integer walks, the standard library and tools.
The full run takes a few seconds. The quick run uses fewer points and
shorter walks. Neither run checks a limit or a probability estimate.
"""

from fractions import Fraction
from math import ceil, floor

from tools import Checker, evidence_parser


def describe(x, powers, targets, rho, eps):
    """Encode x in [0,rho] and check the marks consumed by each step."""
    beta = powers[1]
    n = len(targets)
    left, right = Fraction(0), rho
    marks = set()
    for i, target in enumerate(targets):
        value = powers[i] * x - target
        if abs(value - round(value)) >= eps:
            marks.add(i)

    code, predictors = [], []
    j = 0
    while j < n:
        # Intersect closed target windows, whose integer lift is unique here.
        y, upper = left, right
        m = j
        while m < n:
            scale, target = powers[m], targets[m]
            lo = ceil(scale * y - target - eps)
            hi = floor(scale * upper - target + eps)
            if lo > hi:
                break
            if lo != hi:
                raise ValueError('ambiguous lift')
            y = max(y, (lo + target - eps) / scale)
            upper = min(upper, (lo + target + eps) / scale)
            m += 1

        t = next((i for i in range(j, m) if powers[i] * abs(x - y) >= rho), m)
        radius = beta * rho / powers[t]
        if t == n:
            left, right = y - radius, y + radius
            break
        if t < m:
            if t not in marks:
                raise ValueError('separation without a mark')
            predictors.append((t, m, y))
        elif marks.isdisjoint(range(j, m + 1)):
            raise ValueError('failed prediction without a mark')

        left = max(left, y - radius)
        right = min(right, y + radius)
        pieces = max(1, ceil((right - left) * powers[t + 1] / rho))
        width = (right - left) / pieces
        chosen = next(k for k in range(pieces) if x <= left + (k + 1) * width)
        left += chosen * width
        right = left + width
        code.append((m - t, chosen))
        j = t + 1

    if (
        len(code) > len(marks)
        or not left <= x <= right
        or (right - left) * powers[n] > 1
    ):
        raise ValueError('incorrect terminal interval or mark count')

    overlaps = 0
    for t, m, y in predictors:
        for other, end, point in predictors:
            if t < other < m and (other - t) % 2 == 0:
                gap = powers[t] * abs(y - point)
                if not rho * (1 - 1 / beta) <= gap <= 2 * beta * rho:
                    raise ValueError('predictor distance outside the amplitude range')
                for i in range(other, min(m, end)):
                    diff = powers[i] * (y - point)
                    if abs(diff - round(diff)) > 2 * eps:
                        raise ValueError('inconsistent predictors on their overlap')
                overlaps += 1
    return tuple(code), (left, right), overlaps


def sample(beta, size):
    n = 18
    rho = 1 / (10 * beta)
    eps = rho / 32
    powers = [beta**i for i in range(n + 1)]
    overlaps = 0
    for targets in [
        [value * Fraction(163, 5120) for value in powers[:-1]],
        [value * rho / 3 + (-1) ** i * eps for i, value in enumerate(powers[:-1])],
        [Fraction((i * i) % 7, 7) for i in range(n)],
    ]:
        intervals = {}
        for k in range(size + 1):
            code, interval, count = describe(rho * k / size, powers, targets, rho, eps)
            if intervals.setdefault(code, interval) != interval:
                return False
            overlaps += count
    print(f'Base {beta}, {3 * (size + 1)} points, {overlaps} overlapping pairs')
    expected = (1, 2) if size == 12 else (43, 1)
    return overlaps == expected[0 if beta == 2 else 1]


def walks(depth):
    """Keep one witness per endpoint at each length and check all reverse dates."""
    current = {1: ((1,), ())}
    reached = {1}
    for n in range(1, depth + 1):
        following = {}
        for x, (states, shifts) in current.items():
            for shift in range(-2, 3):
                z, remainder = divmod(3 * x + shift, 2)
                if z > 0 and not remainder:
                    following[z] = ((*states, z), (*shifts, shift))
        for z, (states, shifts) in following.items():
            for j in range(n + 4):
                start = states[n - j] if j <= n else 0
                value = 3**j * start
                for i, shift in enumerate((2, *shifts), -1):
                    power = i - n + j
                    if power >= 0:
                        value += shift * 2**power * 3 ** (j - power - 1)
                if value != 2**j * z:
                    return False
        current = following
        reached.update(current)
    print(f'Walks through length {depth}, {len(reached)} endpoints')
    expected = 17 if depth == 5 else 139
    return (
        len(reached) == expected and set(range(1, 3**depth // 2**depth + 1)) <= reached
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for beta in [Fraction(2), Fraction(3, 2)]:
        check.check(f'descriptions for {beta}', sample(beta, 12 if args.quick else 90))
    check.check('integer walks', walks(5 if args.quick else 10))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
