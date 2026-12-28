"""Test the cut, ladder decomposition, and exact binary meetings.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. Quick mode ends at length eight
instead of twelve. No limiting density or tail estimate is tested.
"""

from collections import defaultdict
from itertools import product

from tools import Checker, evidence_parser


def positive(word):
    """Compare the count to length / sqrt(2) exactly."""
    return 2 * sum(word) ** 2 > len(word) ** 2


def maximum(word, start):
    cut = start
    for j in range(start + 1, len(word) + 1):
        if positive(word[cut:j]):
            cut = j
    return cut


def parsing(word):
    """Check the cut and compare the two ways to find the ladder words."""
    cut = maximum(word, 0)
    if not all(positive(word[j:cut]) for j in range(cut)):
        return False
    tail = word[cut:]
    if any(positive(tail[:j]) for j in range(1, len(tail) + 1)):
        return False
    left = []
    while tail:
        j = maximum(tail, 1)
        left.append(tail[:j])
        tail = tail[j:]
    tail = word[cut:]
    while tail:
        j = next(i for i in range(len(tail) - 1, -1, -1) if not positive(tail[i:]))
        if not left or left.pop() != tail[j:]:
            return False
        tail = tail[:j]
    return not left


def shortcut(start, length):
    parity = []
    for _ in range(length):
        bit = start % 2
        parity.append(bit)
        start = (3 * start + 1) // 2 if bit else start // 2
    return tuple(reversed(parity)), start


def meeting(w, v, a, b, modulus):
    """Test the predicted displacement and both terminal states."""
    gap = len(v) - len(w)
    shift, rem = divmod((a << gap) - b, modulus)
    start = -a * pow(modulus, -1, 2 ** len(w)) % (2 ** len(w))
    left, s = shortcut(start, len(w))
    right, t = shortcut((start << gap) + shift, len(v))
    return rem == 0 and left == w and right == v and s == t


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    length = 8 if args.quick else 12
    records = defaultdict(list)
    pairs = 0
    for n in range(1, length + 1):
        for v in product((0, 1), repeat=n):
            if not parsing(v):
                check.check('cut and parsing', False, str(v))
                return check.finish()
            if maximum(v, 0) < n:
                continue
            ones = [j for j, bit in enumerate(v, start=1) if bit]
            b = sum(3**i << (n - j) for i, j in enumerate(ones))
            modulus = 3 ** len(ones)
            if b >= 12 * modulus:
                check.check('record numerator', False, str(v))
                return check.finish()
            key = (modulus, b * pow(2, -n, modulus) % modulus)
            for w, a in records[key]:
                if w[0] == v[0]:
                    continue
                if not meeting(w, v, a, b, modulus):
                    check.check('exact meeting', False, str((w, v)))
                    return check.finish()
                pairs += 1
            records[key].append((v, b))
    total = sum(map(len, records.values()))
    check.check(
        'records after parsing', total == (33 if args.quick else 216), str(total)
    )
    check.check(
        'meetings at different first bits',
        pairs == (2 if args.quick else 6),
        str(pairs),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
