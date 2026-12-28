"""Check first dips, positive cuts, and mixed pairs by integer arithmetic.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence/main.py
The repository tools are required. Both modes take a few seconds or less.
The quick run shortens each enumeration. Neither mode checks a limit.
"""

from itertools import combinations, product
from math import comb

from tools import Checker, evidence_parser


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def data(word):
    power, carry, dip = 1, 0, None
    for i, bit in enumerate(word):
        if bit:
            power *= 3
            carry = 3 * carry + (1 << i)
        if dip is None and power < 2 << i:
            dip = i + 1
    return power, carry, dip


def first_dips(limit):
    count = appended = 0
    for k in range(1, limit + 1):
        for word in product((0, 1), repeat=k):
            power, carry, dip = data(word)
            if dip == k and power > 1:
                delta = (1 << k) - power
                x = carry
                for i, bit in enumerate(word):
                    require(x % 2 == bit and (not i or x > carry), (word, i, x))
                    x = (3 * x + delta) // 2 if bit else x // 2
                require(x == carry and 0 < delta < power, (word, x))
                count += 1
            if dip is not None:
                continue
            for t in (1, 2, 5):
                # Append t ones and enough zeros for the first dip.
                n = (power * 3**t).bit_length()
                complete = word + (1,) * t + (0,) * (n - k - t)
                final, value, first = data(complete)
                require(first == n and final == power * 3**t, complete)
                require(value == 3**t * carry + ((3**t - 2**t) << k), complete)
                delta = (1 << n) - final
                require((power * value + delta * carry) % (1 << k) == 0, complete)
                appended += 1
    return count, appended


def cuts(limit):
    words = rotations = 0
    for n in range(1, limit + 1):
        for bits in product((0, 1), repeat=n):
            power = 3 ** sum(bits)
            if power >= 1 << n:
                continue
            # Encode 2^S_i at the common denominator 3^weight.
            heights = [power]
            for bit in bits:
                heights.append(2 * heights[-1] // (3**bit))
            base = min(heights)
            seen = set()
            for j in range(n + 1 - power.bit_length()):
                cut = max(i for i, value in enumerate(heights) if value <= base << j)
                require(cut < n and cut not in seen, (bits, cut))
                seen.add(cut)
                value = 1
                for i, bit in enumerate(bits[cut:] + bits[:cut], 1):
                    value *= 3**bit
                    require(value < 1 << i, (bits, cut, i))
            words += 1
            rotations += len(seen)
    return words, rotations


def pair_groups(k, t, zeros):
    """Recover each group's carries from independently allowed switches."""
    n = (3 ** (k + t)).bit_length() - k - zeros
    groups = {}
    for positions in combinations(range(n), t):
        bits = tuple(int(i in positions) for i in range(n))
        word = (1,) * k + bits + (0,) * zeros
        if any(
            3 ** (k + sum(bits[:i])) <= 1 << (k + i + zeros - 1) for i in range(n + 1)
        ):
            continue
        _, carry, dip = data(word)
        require(dip == len(word), word)
        key = tuple(sum(bits[i : i + 2]) for i in range(0, n, 2))
        groups.setdefault(key, set()).add(carry)

    forced = free = 0
    for totals, actual in groups.items():
        canonical = []
        switches = []
        for j, total in enumerate(totals):
            i = k + 2 * j
            before = k + sum(totals[:j])
            if total == 1 and 2 * j + 1 < n:
                if 3**before > 1 << (i + zeros):
                    switches.append((1 << i) * 3 ** sum(totals[j + 1 :]))
                    free += 1
                else:
                    forced += 1
            canonical.extend((1,) * total + (0,) * (2 - total))
        word = (1,) * k + tuple(canonical[:n]) + (0,) * zeros
        expected = {data(word)[1]}
        for step in switches:
            expected |= {value + step for value in expected}
        require(
            actual == expected and len(actual) == 1 << len(switches), (word, totals)
        )
    return comb(n, t), len(groups), forced, free


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    dips = first_dips(9 if args.quick else 12)
    turns = cuts(7 if args.quick else 10)
    rows = [(3, 4, 1), (6, 4, 2)]
    if not args.quick:
        rows.extend([(3, 7, 1), (6, 6, 2), (8, 6, 3)])
    pairs = [pair_groups(*row) for row in rows]
    expected = [(70, 9, 6, 10), (70, 13, 1, 21)]
    if not args.quick:
        expected.extend([(792, 55, 10, 125), (924, 68, 46, 116), (924, 68, 33, 129)])
    check.check(
        'first dips and appended words',
        dips == ((14, 267) if args.quick else (56, 1521)),
        str(dips),
    )
    check.check(
        'words and rotations',
        turns == ((186, 485) if args.quick else (1635, 5397)),
        str(turns),
    )
    check.check('pair totals and allowed switch sets', pairs == expected, str(pairs))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
