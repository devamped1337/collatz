"""Check finite record pairs, state splicing, and prescribed visits.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence/main.py
Allow a few seconds. Python integers and tools.Checker suffice. Quick mode
uses three binary stages in place of four. No infinite claim is checked.
"""

from __future__ import annotations

from itertools import combinations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def digits(x: int, base: int) -> list[int]:
    """Read a canonical numeral, low digit first."""
    result = []
    while x:
        x, digit = divmod(x, base)
        result.append(digit)
    return result


def state(x: list[int], y: list[int], initial: int = 0) -> int:
    """Keep two bits, resetting the second one during padding."""
    a, b = divmod(initial, 2)
    for i, digit in enumerate(y):
        if i < len(x):
            a ^= (x[i] * digit) % 2
            b ^= digit % 2
        else:
            a ^= digit % 2
            b = digit % 2
    return 2 * a + b


def padded(y: list[int]) -> list[int]:
    """Evaluate the padded transformation on all four states."""
    return [state([], y, q) for q in range(4)]


def check_chain(check: Checker, stages: int) -> None:
    """Invert the word C, an odd run, C and a longer odd run."""
    p = 11
    pairs = []
    # Extra odd steps, final odd steps, residue lift, and preimage first bit.
    data = [(3, 33, 3, 0), (2, 167, 7, 1), (38, 932, 1, 0), (191, 5231, 5, 0)]
    for extra, final, lift, bit in data[:stages]:
        length = p.bit_length()
        v, odd = p, 0
        for _ in range(length):
            odd += v % 2
            v = step(v)
        # After C the value at p + 2^length k is v + 3^odd k.
        mod = 1 << final
        tail = p + (((-1 - v) * pow(3**odd, -1, mod) % mod) << length)
        mod <<= length
        middle = (((tail + 1) * pow(3**extra, -1, mod) % mod) << extra) - 1
        mod <<= extra
        k = (middle - v) * pow(3**odd, -1, mod) % mod + lift * mod
        x = p + (k << length)
        orbit = [x]
        for _ in range(length + extra):
            orbit.append(step(orbit[-1]))
        y = orbit[-1]
        check.check(
            'strict record and minimum', max(orbit[:-1]) < y and min(orbit[1:]) > x
        )
        check.check('endpoint residues', x % 12 == y % 12 == 11)
        z = y
        minimum = step(y)
        for _ in range(y.bit_length()):
            z = step(z)
            minimum = min(minimum, z)
        check.check('extra delay', minimum > y)
        first, second = digits(x, 2), digits(y, 2)
        check.check('prefix', first[:length] == second[:length] == digits(p, 2))
        check.check('transformation', padded(first[length:]) == padded(second[length:]))
        check.check('rank two', len(set(padded(second[len(first) :]))) == 2)
        check.check('preimage', state(first, second) == state([], second, 2 * bit))
        pairs.append((first, second, bit))
        p = y
    for (first, _, bit), (later, target, other) in combinations(pairs, 2):
        equal = state(first, later) == state(later, target)
        check.check('cross comparison and control', equal == (bit == other))


def check_trits(check: Checker) -> None:
    """Exhibit a mixed-base pair with a long expanding trit witness."""
    k = 2**40 + 58
    x = 3**502 * k - 1
    orbit = [x]
    for _ in range(8):
        orbit.append(step(orbit[-1]))
    y = orbit[-1]
    check.check('mixed record', y > max(orbit[:-1]) and x % 12 == y % 12 == 5)
    for base in (2, 3):
        first, second = digits(x, base), digits(y, base)
        check.check('both bases', padded(first) == padded(second))
        check.check('new suffix', len(set(padded(second[len(first) :]))) == 2)
    end = (6 * k << 500) - 1
    start = end
    steps = 0
    for _ in range(22):
        e = next(i for i in range(1, 7) if (start << i) % 9 == 4)
        start = ((start << e) - 1) // 3
        steps += e
    path = [start]
    for _ in range(steps + 501 + 8):
        path.append(step(path[-1]))
    check.check('trit path', path[steps] == end and path[-9:] == orbit)
    odds = 0
    expands = True
    for size, site in enumerate(reversed(path[:-1]), start=1):
        odds += site % 2
        expands &= 3**odds > 1 << size
    check.check('all suffix slopes', expands)
    check.check('trit precision', odds == len(digits(y, 3)) == 530)


def check_targets(check: Checker) -> None:
    """Lift a final target back through a fixed parity word."""
    for w in (1, 5, 11):
        e = next(i for i in range(1, 7) if (w << i) % 9 == 4)
        word = '1111111' + '0' * (e - 1)
        offset = 0
        for j, digit in enumerate(word):
            if digit == '1':
                offset = 3 * offset + (1 << j)
        power = 3 ** word.count('1')
        a = next(
            i
            for i in range(40, 40 + 2 * power, 2)
            if (w << (i + len(word))) % power == offset % power
        )
        z = ((w << (a + len(word))) - offset) // power
        actual = ''
        for _ in word:
            actual += str(z % 2)
            z = step(z)
        check.check('target prefix', actual == word and z == w << a)
        for _ in range(a):
            z = step(z)
        check.check('target visit', z == w)


def main() -> int:
    """Run the finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    stages = 3 if args.quick else 4
    check_chain(check, stages)
    check_trits(check)
    check_targets(check)
    print('Binary stages, mixed pair, and targets', stages, 1, 3)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
