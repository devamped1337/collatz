"""Check the selected visits, repetition argument, and increasing returns.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence/main.py
Allow a few seconds. This uses exact Python integers and the shared checker.
The ranges are finite. No enumeration of possible ranks is attempted.
"""

from __future__ import annotations

from bisect import bisect_left

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """One shortcut departure."""
    return (3 * x + 1 if x % 2 else x) // 2


def word_and_class(n: int) -> tuple[list[int], int]:
    """Choose slopes greedily and lift one bit of the starting residue at a time."""
    bits = []
    residue = current = 0
    power = 1
    for s in range(n):
        bit = int(power < 1 << s)
        bits.append(bit)
        if current % 2 != bit:
            residue += 1 << s
            current += power
        current = step(current)
        if bit:
            power *= 3
    return bits, residue


def check_class(length: int, n: int, exhaustive: bool, check: Checker) -> list[int]:
    """Compare the predicted class with forward iteration on an entire interval."""
    bits, residue = word_and_class(n)
    low, high = 3 << (length - 1), 7 << (length - 2)
    selected = [j for j in range(n - 1) if bits[j : j + 2] == [1, 0]]
    exponent, power = 0, 1
    while power < 1 << (n - 1):
        power *= 3
        exponent += 1
    check.check('selected count', len(selected) == n - 1 - exponent)
    predicted = list(range(low + residue, high, 1 << n))
    check.check('class size', len(predicted) == 1 << (length - n - 2))
    if exhaustive:
        direct = []
        for start in range(low, high):
            x = start
            for bit in bits:
                if x % 2 != bit:
                    break
                x = step(x)
            else:
                direct.append(start)
        check.check('all representatives', direct == predicted)
    repeated = 0
    values = []
    for start in predicted:
        path = [start]
        power = 1
        offset = 0
        for j, bit in enumerate(bits):
            check.check('parity', path[-1] % 2 == bit)
            if bit:
                power *= 3
                offset = 3 * offset + (1 << j)
            path.append(step(path[-1]))
            check.check('affine iterate', path[-1] << (j + 1) == power * start + offset)
            check.check('offset', 0 <= offset <= (3 * (j + 1)) << j)
        check.check('no halt', min(path) > 2)
        values = [path[j] for j in selected]
        check.check(
            'length and depth',
            all(x.bit_length() == length + 1 and x % 4 == 1 for x in values),
        )
        repeated += len(set(path)) != n + 1
    check.check('bound on starts with repetitions', repeated <= n)
    return values


def check_increases(length: int, check: Checker) -> tuple[int, int]:
    """Find increasing visits and compare two explicit finite labels."""
    values = check_class(length, length - 2, False, check)
    tails = []
    minimum = {}
    pairs = 0
    for x in values:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
        label = (x % 3, x.bit_count() % 2)
        if label in minimum and minimum[label] < x:
            pairs += 1
        minimum[label] = min(x, minimum.get(label, x))
    check.check('increasing and repeated labels', len(tails) > 6 and pairs > 0)
    return len(tails), pairs


def main() -> int:
    """Exhaust small intervals and lift selected long words."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    cap = 12 if args.quick else 15
    print('All lengths from 10 through', cap)
    for length in range(10, cap + 1):
        for n in range(4, length - 1):
            check_class(length, n, True, check)

    # Use both eventually repeating and still distinct finite segments.
    counts = [0, 0]
    for start in range(1, 129):
        path = [start]
        for _ in range(16):
            path.append(step(path[-1]))
        repeat = len(set(path)) != len(path)
        counts[repeat] += 1
        check.check('repetition at final date', repeat == (path[-1] in path[:-1]))
    check.check('both return cases', min(counts) > 0)

    expected = {256: (14, 86), 512: (26, 176), 1024: (34, 362), 2048: (45, 740)}
    for length, target in expected.items():
        if args.quick and length > 512:
            break
        summary = check_increases(length, check)
        check.check(f'long word {length}', summary == target)
        print(
            'Length exponent, longest increasing subsequence, returning labels',
            length,
            *summary,
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
