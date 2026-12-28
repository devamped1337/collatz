"""Check exact-height constructions for L15868.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence/main.py
Test 18 odd units with 36 or 18 durations, then 10 or 3 binary
cutoffs with five heights apiece (full or --quick). Integer tests
use only the repository tools and take about a second or less.
No exponential rate, entropy estimate, or extra cycle is tested.
"""

from tools import Checker, evidence_parser


def orbit(x, steps):
    """Return the endpoint, odd count, excess, and maximum."""
    odd = peak = 0
    for i in range(steps):
        odd += x % 2
        peak = max(peak, 2 * odd - i - 1)
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, odd, 2 * odd - steps, peak


def adjust(z, duration, check):
    """Select the last two inverse gaps and check both forward returns."""
    choices = [i for i in range(1, 19) if (2**duration * z - 12 - 2**i) % 27 == 0]
    check.check(f'unique split for {z}, {duration}', len(choices) == 1)
    if not choices:
        return 0
    i = choices[0]
    source = (2**duration * z - 2**i - 3) // 9
    middle, first, _, _ = orbit(source, i)
    end, second, _, _ = orbit(middle, duration - i)
    check.check(
        f'two returns to {z}, {duration}',
        source > 0
        and source % 6 == 1
        and middle % 2 == 1
        and first == second == 1
        and end == z,
    )
    return source


def examples(bits, check):
    """At the least suffix date construct a path with precisely the given height."""
    limit = 2**bits
    date = 0
    while 4 ** (date + 1) <= limit**2 * 3 ** (date + 1):
        date += 1
    heights = 0
    first = bits - 12 + (date - bits) % 2
    for h in range(first, first + 10, 2):
        for s in range(date + 1):
            t = date - s
            j = (date - h) // 2 - (s + 1) // 2
            if j >= 0 and 2**t <= limit * 3**j:
                break
        label = f'cutoff {bits}, height {h}'
        check.check(f'visit date at {label}', j >= 3 and 0 < s < date)
        z = 1
        remaining = t - 2
        for _ in range(j - 2):
            for gap in range(4 if z == 1 else 1, 10):
                parent, remainder = divmod(2**gap * z - 1, 3)
                if remainder == 0 and parent % 3:
                    break
            else:
                check.check(f'unit predecessor at {label}', False)
                return
            z = parent
            remaining -= gap
        check.check(f'room at {label}', remaining >= 19 and remaining - 2 >= j - 2)
        x = 4 * adjust(z, remaining, check)
        site, odd, _, _ = orbit(x, t)
        end, _, excess, peak = orbit(x, date)
        check.check(
            f'visit and ballot at {label}',
            0 < x <= limit
            and site == 1
            and odd == j
            and end == 1 + s % 2
            and excess == -h
            and peak == 0,
        )
        heights += 1
    check.check(f'height grid at {bits}', heights == 5)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    periods, cutoffs = (1, 3) if args.quick else (2, 10)
    units = [z for z in range(1, 54, 2) if z % 3]
    check.check('unit classes', len({z % 27 for z in units}) == 18)
    for z in units:
        for duration in range(19, 19 + 18 * periods):
            adjust(z, duration, check)
    for bits in range(72, 72 + 3 * cutoffs, 3):
        examples(bits, check)
    print('Unit and duration pairs, cutoffs', 18 * periods * len(units), cutoffs)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
