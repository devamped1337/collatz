"""Check shifted records and signed reflection on all short words.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15639_parity_at_shifted_record_sites/evidence/main.py
Use all lengths 1 to 13 and starts through 2048 with allowances 0 to 24.
Quick mode uses 9, 128 and 12. Both runs take seconds with exact integer
arithmetic and repository tools. No limiting distribution is tested.
"""

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def terminal(x):
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
    return x


def ways(t, h):
    if abs(h) > t or (t + h) % 2:
        return 0
    return comb(t, (t + h) // 2)


def bridges(check, t):
    total = Counter()
    signed = Counter()
    for word in range(1 << t):
        first = 1 - 2 * (word & 1)
        h = low = 0
        for i in range(t):
            h += 1 - 2 * ((word >> i) & 1)
            low = min(low, h)
        for level in range(1 - low, t + 2):
            total[level, h] += 1
            signed[level, h] += first
    for (level, h), count in total.items():
        a = ways(t, h)
        b = ways(t, h + 2 * level)
        sign = signed[level, h]
        check.check(f'unsigned at {t}, {level}, {h}', count == a - b)
        check.check(
            f'signed at {t}, {level}, {h}', sign * t == h * a + (h + 2 * level) * b
        )
        check.check(
            f'conditional bound at {t}, {level}, {h}',
            0 <= level * (sign * t - h * count) <= (t + 1) * count,
        )
    return len(total)


def records(check, x, depth):
    direct = [terminal(x << j) for j in range(depth + 1)]
    y = x
    d = 0
    seen = []
    for _ in range(256):
        if y == 1:
            break
        if y % 2 and d == len(seen):
            seen.append(y)
        d += 2 * (y % 2) - 1
        y = (3 * y + 1 if y % 2 else y) // 2
    check.check(f'entry at {x}', y == 1)
    calculated = seen[: depth + 1]
    for j in range(len(calculated), depth + 1):
        calculated.append(1 << (j - d))
    check.check(f'first crossings and powers at {x}', calculated == direct)
    return len(seen[: depth + 1])


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    length, bound, depth = (9, 128, 12) if args.quick else (13, 2048, 24)
    classes = sum(bridges(check, t) for t in range(1, length + 1))
    hits = sum(records(check, x, depth) for x in range(1, bound + 1))
    check.check('both outputs represented', 0 < hits < bound * (depth + 1))
    print(
        'Bridge classes, terminal tests, crossings', classes, bound * (depth + 1), hits
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
