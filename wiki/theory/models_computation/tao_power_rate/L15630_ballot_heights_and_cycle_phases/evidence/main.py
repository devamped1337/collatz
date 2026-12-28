"""Check the parity split, reflection, and nonpositive endpoints.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/evidence/main.py
Use integer arithmetic on full periods through 16 and critical prefixes
through 52, reduced to 10 and 32 with --quick. The full run also checks
the deficit at 90. Expect a few seconds or less. No limit is tested.
"""

from math import comb, isqrt

from tools import Checker, evidence_parser


def marks(x, steps):
    excess = maximum = 0
    for _ in range(steps):
        if x % 2:
            x = (3 * x + 1) // 2
            excess += 1
            maximum = max(maximum, excess)
        else:
            x //= 2
            excess -= 1
    return excess, maximum, x


def check_period(check, n):
    counts = [0] * (n + 1)
    for x in range(1, 2**n + 1):
        excess, maximum, site = marks(x, n)
        first, high, y = marks(x, n // 2)
        last, tail, end = marks(y, n - n // 2)
        check.check(
            f'split at {x}, {n}',
            (excess, maximum, site) == (first + last, max(high, first + tail), end),
        )
        if not maximum:
            counts[-excess] += 1
    for h, count in enumerate(counts):
        j = (n - h) // 2
        expected = comb(n, j) - (comb(n, j - 1) if j else 0)
        check.check(
            f'reflection at {n}, {h}', count == (0 if (n - h) % 2 else expected)
        )
    check.check(
        f'full score at {n}',
        sum((1 + h) * count for h, count in enumerate(counts)) == 2**n,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    period, prefix = (10, 32) if args.quick else (16, 52)
    for n in range(1, period + 1):
        check_period(check, n)
    counts = [0, 0, 0]
    for p in range(1, prefix + 1):
        # Largest integer below 2^(gamma (p+1)).
        cutoff = isqrt(4 ** (p + 1) // 3 ** (p + 1))
        for x in range(1, cutoff + 1):
            excess, maximum, site = marks(x, p)
            counts[0] += 1
            if excess <= 0:
                counts[1] += 1
                counts[2] += excess == 0 and maximum > 0
                check.check(f'nonpositive at {p}, {x}', site in (1, 2))
    expected = [835, 733, 52] if args.quick else [15236, 10189, 397]
    check.check('critical prefix grid', counts == expected)
    print('Maximum full period exponent and prefix date', period, prefix)
    print('Starts, nonpositive, zero after barrier crossing', counts)
    if not args.quick:
        cutoff = 2**90 // 3**45
        score = survivors = 0
        for x in range(1, cutoff + 1):
            excess, maximum, _ = marks(x, 90)
            if not maximum:
                score += 1 - excess
                survivors += 1
        print('At 90, cutoff, survivors, score', cutoff, survivors, score)
        check.check(
            'critical prefix at 90',
            (cutoff, survivors, score) == (419028, 36260, 418286),
        )
        check.check('including residue zero', cutoff + 1 - (score + 91) == 652)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
