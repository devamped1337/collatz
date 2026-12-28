"""Enumerate common count blocks and rational translations with exact masses.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15455_sampling_many_starts/evidence/main.py
The full run uses integer and rational arithmetic through 14 bits. Add
--quick for words through ten bits. Both take about one second or less
using the standard library and the repository evidence helpers.
These finite identities do not test the limiting independence claims.
"""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def path(x, steps, denominator=1):
    """Represent a site of odd denominator by its numerator."""
    word = 0
    for j in range(steps):
        if x % 2:
            word += 1 << j
            x = 3 * x + denominator
        x //= 2
    return word, x


def outcome(rows, n):
    """Use a common lift of the rows when comparing equal counts."""
    words = []
    states = []
    for start, exponent in rows:
        word, site = path(start, n)
        count = exponent + word.bit_count()
        words.append(word)
        states.append((site, count))
    return tuple(words), tuple(states.index(state) for state in states)


def block(parameters, n, selection):
    """Each displacement has denominator five. Partition the fraction exactly."""
    low = min(d for d, _ in parameters)
    size = 5 * 3 ** (max(d for d, _ in parameters) - low)
    histogram = Counter()
    lift_agreement = True
    for fraction in range(size):
        offsets = [
            (3 ** (d - low) * fraction + shift * (size // 5)) // size
            for d, shift in parameters
        ]
        for y in range(1 << n):
            rows = [
                (3 ** (parameters[i][0] - low) * y + offsets[i], parameters[i][0])
                for i in selection
            ]
            result = outcome(rows, n)
            shifted = [(x + (3 ** (d - low) << n), d) for x, d in rows]
            lift_agreement &= outcome(shifted, n) == result
            histogram[result] += 1
    return {key: Fraction(value, size << n) for key, value in histogram.items()}, lift_agreement


def translations(n):
    """Check failure reversal under a rational shift before the full date."""
    deadline = n - 2
    denominator = 27
    numerator = 3 * 4**2 + 4**3
    period = 1 << n
    shift = numerator * pow(denominator, -1, period) % period
    successes = 0
    for x in range(period):
        y = (x + shift) % period
        a, u = path(x, deadline)
        b, v = path(denominator * x + numerator, deadline, denominator)
        c, r = path(y, deadline)
        d, s = path(denominator * y - numerator, deadline, denominator)
        forward = a.bit_count() == b.bit_count() and denominator * u == v
        backward = c.bit_count() == d.bit_count() and denominator * r == s
        if forward != backward:
            return -1
        if forward:
            if path(x, n)[0].bit_count() != path(y, n)[0].bit_count():
                return -1
            successes += 1
    return successes


def main():
    """Check exact masses and agreement identities on complete periods."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 4 if args.quick else 7
    print('Common block length', n, 'and translation length', 10 if args.quick else 14)
    rows = [(0, 0), (2, 13), (1, 4), (1, 8)]
    choice = [1, 2, 3]
    law, lifts = block(rows, n, choice)
    reduced = [rows[i] for i in choice]
    marginal, reduced_lifts = block(reduced, n, range(3))
    shifted = [(d, shift + 2 * 3**d) for d, shift in reduced]
    translated, translated_lifts = block(shifted, n, range(3))
    check.check('restarting a sublist at its own minimum', law == marginal)
    check.check('common translation', translated == law)
    check.check('changing the lift of the fair word', lifts and reduced_lifts and translated_lifts)
    splits = Counter()
    for (_, partition), mass in law.items():
        splits[partition] += mass
    print('Partition masses', dict(splits))
    numerators = [83, 73, 79, 5, 0] if args.quick else [247, 275, 340, 86, 12]
    denominator = 240 if args.quick else 960
    cases = [(0, 1, 2), (0, 0, 2), (0, 1, 1), (0, 0, 0), (0, 1, 0)]
    check.check(
        'counted partition masses',
        [splits[case] * denominator for case in cases] == numerators,
    )
    count = translations(10 if args.quick else 14)
    print('Successful translations', count)
    check.check('rational reversal and equal counts', count == (40 if args.quick else 1628))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
