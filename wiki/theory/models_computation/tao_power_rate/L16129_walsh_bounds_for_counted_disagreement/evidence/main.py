"""Check the Walsh refresh identity for neighboring length bits.

Use uv run --no-sync python with this file from the repository root.
Full and --quick use 9 and 6 bits respectively and take a few seconds
or less. Integer arithmetic with tools.Checker. This checks the support,
noise projection, and mask shift, not the asymptotic estimates.
"""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def records(y: int, steps: int) -> tuple[int, int]:
    """Return the shortcut site and count."""
    count = 0
    for _ in range(steps):
        odd = y % 2
        y = (3**odd * y + odd) // 2
        count += odd
    return y, count


def lengths(y: int, end: int) -> list[int]:
    """Read the length bits through the given number of updates."""
    bits = []
    for _ in range(end):
        z = 3 * y + (y & -y)
        bits.append(2 + y.bit_length() - z.bit_length())
        y = z
    return bits


def transform(values: list[int]) -> list[int]:
    """Return the unnormalized Walsh sums."""
    sums = values.copy()
    step = 1
    while step < len(sums):
        for base in range(0, len(sums), 2 * step):
            for i in range(base, base + step):
                a, b = sums[i], sums[i + step]
                sums[i], sums[i + step] = a + b, a - b
        step *= 2
    return sums


def projections(values: list[int], start: int, width: int) -> list[tuple[int, int]]:
    """Compute the refresh product by flips and by masks."""
    # Refresh with p=1/20 flips each bit independently with probability 1/40.
    # Denominator for both calculations is len(values)^2 * 40^width.
    size = len(values)
    terms = []
    for flip in range(1 << width):
        shift = flip << start
        weight = 39 ** (width - flip.bit_count())
        terms.append(weight * sum(y * values[i ^ shift] for i, y in enumerate(values)))

    spectral = [0] * (1 << width)
    for mask, value in enumerate(transform(values)):
        spectral[(mask >> start) % (1 << width)] += value**2

    answers = []
    for pattern in range(1 << width):
        direct = size * sum(
            value * (-1) ** ((flip & pattern).bit_count())
            for flip, value in enumerate(terms)
        )
        weighted = 0
        for low, mass in enumerate(spectral):
            degree = (low ^ pattern).bit_count()
            weighted += mass * 38**degree * 40 ** (width - degree)
        answers.append((direct, weighted))
    return answers


def main() -> int:
    """Check every block and pattern in one octave."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 6 if args.quick else 9
    size = 2**n
    r = n - 1
    sites = range(size, 2 * size + 1)
    states = [records(x, r) for x in sites]
    live = [int(a != b) for a, b in pairwise(states)]
    bits = [lengths(x, 2 * r + 1) for x in sites]
    tests = [live]
    for i in range(r, 2 * r + 1):
        tests.append([a[i] - b[i] for a, b in pairwise(bits)])
    check.check(
        'support after the observation, including the final carry',
        0 < sum(live) < size
        and any(any(test) for test in tests[1:])
        and all(abs(z) <= b for test in tests[1:] for z, b in zip(test, live)),
    )

    errors = []
    count = 0
    for j, test in enumerate(tests):
        previous = size * sum(z**2 for z in test)
        for width in range(1, r + 1):
            for start in range(r + 1 - width):
                pairs = projections(test, start, width)
                for pattern, (direct, weighted) in enumerate(pairs):
                    count += 1
                    if direct != weighted or weighted < 0:
                        errors.append((j, start, width, pattern))
                if start == 0:
                    if pairs[0][0] > 40 * previous:
                        errors.append(('monotonicity', j, width))
                    previous = pairs[0][0]
    expected = (r + 2) * (2 ** (r + 2) - 2 * r - 4)
    check.check('every block and mask', count == expected, str(count))
    check.check('refresh by flips and by spectral weights', not errors, str(errors[:1]))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
