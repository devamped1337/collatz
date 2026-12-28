"""Check the last odd record and the inverse words for first entry.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/evidence/main.py
Run from the repository root. No external inputs are needed.
Quick mode reduces the start and word ranges. The full run takes
seconds. All comparisons use exact arithmetic.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser


def orbit(x, deadline):
    """List the finite path explicitly. No stopping rule beyond the deadline."""
    path = [x]
    for _ in range(deadline):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        path.append(x)
    return path


def partition(checker: Checker, quick: bool):
    thresholds = (2, 7, 15, 32, 61, 97, 255)
    # The comparison of tilted heights uses their 128th powers.
    seen = Counter()
    tests = [True] * 5
    total = 0
    for start in range(1, 1 + (500 if quick else 4000)):
        path = orbit(start, 220 if quick else 380)
        scores = [(x**128) << i for i, x in enumerate(path)]
        for threshold in thresholds:
            total += 1
            at = next((i for i, x in enumerate(path) if x <= threshold), None)
            if at is None:
                seen['miss'] += 1
                continue
            odd = [i for i in range(at) if path[i] % 2]
            if not odd:
                tests[0] &= path[0] == 2**at * path[at]
                seen['halves'] += 1
                continue
            cut = min(odd, key=lambda i: scores[i])
            admissible = [
                i
                for i in odd
                if all(scores[k] > scores[i] for k in range(i))
                and all(scores[k] >= scores[i] for k in odd if k > i)
            ]
            tests[1] &= admissible == [cut]
            y = path[at]
            v = path[cut]
            weight = off = 0
            for t, x in enumerate(path[cut:at]):
                if x % 2:
                    weight += 1
                    off = 3 * off + 2**t
            steps = at - cut
            value = 2**steps * y - off
            tests[2] &= value == 3**weight * v and steps >= 2 and path[at - 1] == 2 * y
            tests[3] &= threshold < 2 * y <= 2 * threshold and v > threshold
            tests[4] &= weight >= 1 and off % 3 != 0 and y % 3 != 0
            seen['cut'] += 1
    checker.check(
        f'The finite paths split into pure halvings and odd records on {total} tests',
        tests[0] and seen['cut'] > 0 and seen['halves'] > 0 and not seen['miss'],
    )
    checker.check(
        'The strict arrival and weak suffix tests select the same unique odd time',
        tests[1],
    )
    checker.check('The reverse numerator recovers the selected starting site', tests[2])
    checker.check(
        'The last step is an entrance from above and lands in the upper half', tests[3]
    )
    checker.check('The terminal class is prime to three', tests[4])


def inverse(checker: Checker, quick: bool) -> None:
    tests = [True] * 6
    count = 0
    for d in range(2, 10 if quick else 13):
        for inner in product((0, 1), repeat=d - 2):
            word = (1, *inner, 0)
            tests[0] &= all(type(bit) is int for bit in word)
            j = off = 0
            tau = F(1)
            minimum = F(1)
            available = True
            for date, bit in enumerate(word):
                if bit and date:
                    # This is 2^(date/128) times the multiplier at date.
                    available &= 3 ** (128 * j) > 2 ** (127 * date)
                if bit:
                    j += 1
                    off = 3 * off + 2**date
                if date < d - 1:
                    minimum = min(minimum, F(3**j, 2 ** (date + 1)))
            tau = F(3**j, 2**d) / minimum
            tests[1] &= tau >= F(1, 2)
            if tau >= 1 or not available:
                continue
            count += 1
            modulus = 3**j
            residue = pow(2**d, -1, modulus) * off % modulus
            tests[0] &= j > 0 and residue % 3 > 0
            for m in (100000, 200001):
                target = residue + m * modulus
                v, r = divmod(2**d * target - off, modulus)
                path = orbit(v, d)
                tests[2] &= (
                    r == 0
                    and tuple(x % 2 for x in path[:-1]) == word
                    and path[-1] == target
                )
                tests[3] &= all(
                    2**i * x**128 >= v**128 for i, x in enumerate(path[:-1]) if x % 2
                )
                # Compare the actual threshold with its leading affine term.
                # For short words, every reverse offset is less than 2^d.
                bound = F(target, tau)
                tests[4] &= bound - 2**d <= min(path[:-1]) <= bound
                tests[5] &= (target + modulus) * 2**d - off == (v + 2**d) * modulus
    checker.check('Every admissible terminal class is a ternary unit', tests[0])
    checker.check('All thresholds are at least one half', tests[1])
    checker.check(
        f'The inverse word reproduces both lifts for {count} kept words',
        tests[2] and count > 3,
    )
    checker.check(
        'Every retained suffix has the tilted minimum at the first odd site', tests[3]
    )
    checker.check('The cutoff error is bounded by the reverse offset', tests[4])
    checker.check(
        'A full terminal period lifts the selected site by a binary period', tests[5]
    )
    valid = True
    for u in (1, 2, 4, 5, 7, 8):
        g = next(i for i in range(4, 10) if (2**i * u) % 9 == 4)
        p = (2**g * u - 1) // 3
        valid &= p % 3 == 1 and p % 2 == 1 and 2**g > 6
    checker.check('Six unit residues have one-odd witnesses with unit parents', valid)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    partition(checker, args.quick)
    inverse(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
