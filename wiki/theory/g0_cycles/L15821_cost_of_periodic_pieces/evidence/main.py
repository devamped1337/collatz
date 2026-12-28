"""Finite tests of periodic comparisons with unit edit costs.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15821_cost_of_periodic_pieces/evidence/main.py
Uses the standard library and shared tools. No input files.
All five alignment columns through four columns in quick mode and
five in full mode are tested for all periods through three bits.
Also tests the two-piece examples. No asymptotic claim is verified here.
"""

from itertools import product
from math import isqrt

from tools import Checker, evidence_parser


def align(period, columns):
    # Return the word, the actual date at each reference position or
    # None, and the lists of inserted dates at each reference cut.
    dates = []
    between = [[]]
    word = []
    for entry in columns:
        if entry in '01':
            between[-1].append(len(word))
            word.append(int(entry))
        else:
            if entry == '-':
                dates.append(None)
            else:
                bit = period[len(dates) % len(period)]
                dates.append(len(word))
                word.append(bit ^ int(entry == 's'))
            between.append([])
    return word, dates, between


def projection(p, word, dates, between, cost):
    left, right = [], []
    edits = matches = 0
    for j in range(len(dates) - p):
        if j:
            left.extend(between[j])
            right.extend(between[j + p])
            edits += len(between[j]) + len(between[j + p])
        a, b = dates[j], dates[j + p]
        if a is not None:
            left.append(a)
        if b is not None:
            right.append(b)
        if a is None and b is None:
            continue
        if a is not None and b is not None:
            if a >= b:
                return False
            if word[a] == word[b]:
                matches += 1
                continue
        edits += 1
    for actual in (left, right):
        if actual and actual != list(range(actual[0], actual[-1] + 1)):
            return False
    return edits <= 2 * cost and matches >= len(word) - p - 3 * cost


def trial(period, columns):
    word, dates, between = align(period, columns)
    cost = sum(entry != 'm' for entry in columns)
    p = len(period)
    weight = sum(period)
    centered = [0]
    for bit in word:
        centered.append(centered[-1] + bit * p - weight)
    if 4 * (max(centered) - min(centered)) > p * p + 4 * p * cost:
        return False
    return projection(p, word, dates, between, cost)


def all_in_phase(p, length):
    return all(
        trial(period, columns)
        for period in product((0, 1), repeat=p)
        for columns in product('ms-01', repeat=length)
    )


def paired_pieces():
    # A change of density with two arbitrary phases and no edits.
    words = [period for p in range(1, 4) for period in product((0, 1), repeat=p)]
    for left, right in product(words, repeat=2):
        a, b = len(left), len(right)
        n = 13
        bits = (left * 7)[:7] + (right * 6)[:6]
        k = sum(bits)
        actual = [0]
        drift = [0]
        for i, bit in enumerate(bits):
            block = left if i < 7 else right
            actual.append(actual[-1] + (n * bit - k) * a * b)
            drift.append(drift[-1] + n * sum(block) * (a * b // len(block)) - k * a * b)
        bound = max(drift) - min(drift)
        cost = (a + b) * n * a * b
        if 4 * (max(actual) - min(actual) - bound) > cost:
            return False
        if sum(left) * b == sum(right) * a and 4 * bound > cost:
            return False
    return True


def two_exact(n, b):
    m = n - b
    x = 2**m - 1
    path = [x]
    for _ in range(n):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        path.append(x)
    if any(path[i] != 3**i * 2 ** (m - i) - 1 for i in range(m + 1)):
        return False
    word = [x % 2 for x in path[:-1]]
    comparison = [1] * m + word[m:]
    return (
        word == comparison
        and len(path) == len(set(path))
        and min(path) >= 2 ** (n - 2 * b - 1)
        and max(path) < 2 ** (m + n)
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for p in range(1, 4):
        for length in range(1, 5 if args.quick else 6):
            checker.check(
                f'projections and discrepancy at p={p}, columns={length}',
                all_in_phase(p, length),
            )
    checker.check('two densities', paired_pieces())
    for n in (32, 67, 121, 256):
        checker.check(
            f'sharp examples at length {n}',
            all(two_exact(n, b) for b in (1, n.bit_length(), isqrt(n))),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
