"""Check the ordinary site code, the last stopping prefix and ternary residues.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15461_entropy_of_ordinary_sites/evidence/main.py
Use integer arithmetic and all 14-bit inputs, or --quick for ten bits.
Only repository evidence helpers and the standard library are needed.
The checks take a few seconds or less and do not estimate an entropy limit.
"""

from collections import Counter, defaultdict

from tools import Checker, evidence_parser


def ordinary(x, steps):
    """Run the ordinary map directly."""
    for _ in range(steps):
        x = 3 * x + 1 if x % 2 else x // 2
    return x


def completed(x, steps):
    """Recover an ordinary site by complete shortcut steps and a possible odd step."""
    odds = []
    date = 0
    while steps:
        bit = x % 2
        if steps == 1 and bit:
            return 3 * x + 1, date, 1, odds
        steps -= 1 + bit
        if bit:
            odds.append(date)
            x = 3 * x + 1
        x //= 2
        date += 1
    return x, date, 0, odds


def ternary_residue(date, phase, odds, size):
    """Evaluate the reversed odd-position formula in the indicated residue ring."""
    modulus = 3**size
    value = sum(
        3**j * pow(2, -(date - position), modulus)
        for j, position in enumerate(reversed(odds[-size:]))
    )
    return (3 * value + 1 if phase else value) % modulus


def encode(records, bits):
    """Store one residue per extreme and two integer quotients per site."""
    dates = [row[1] for row in records]
    first, last = min(dates), max(dates)
    high = records[dates.index(first)][0]
    low = records[dates.index(last)][0]
    quotients = []
    for x, v, _, _ in records:
        quotients.append((high // 6 ** (v - first) - x, x // 6 ** (last - v) - low))
    return high % 6 ** (last - first), low % (1 << bits), tuple(quotients)


def decode(code, dates, bits):
    """Recover sites modulo a power of two from the two modular divisions."""
    first, last = min(dates), max(dates)
    high, low, quotients = code
    output = []
    for v, (q1, q2) in zip(dates, quotients, strict=True):
        left, right = 6 ** (v - first), 6 ** (last - v)
        d1 = left * q1 + high % left
        residue = (high - d1) // left % right
        d2 = right * q2 + residue
        output.append((right * low + d2) % (1 << bits))
    return output


def main():
    """Enumerate affine rows, grouping by the full list's last stopping prefix."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    t, bits = (7, 3) if args.quick else (10, 4)
    print('Ordinary time and residue size', t, bits)
    rows = [(0, 1), (1, 5), (2, 7), (3, 2)]
    histories = defaultdict(set)
    unread = defaultdict(Counter)
    clock_ok = code_ok = ternary_ok = True
    pending = tested = 0
    for n in range(1 << (t + bits)):
        values = [(3**j * n + c, t - j) for j, c in rows]
        records = [completed(x, steps) for x, steps in values]
        actual = [ordinary(x, steps) for x, steps in values]
        clock_ok &= actual == [row[0] for row in records]
        dates = tuple(row[1] for row in records)
        phases = tuple(row[2] for row in records)
        pending += sum(phases)
        code = encode(records, bits)
        code_ok &= decode(code, dates, bits) == [x % (1 << bits) for x in actual]
        length = max(dates) + 1
        prefix = length, n % (1 << length)
        high = actual[dates.index(min(dates))]
        low = actual[dates.index(max(dates))]
        delta = max(dates) - min(dates)
        histories[prefix].add((dates, phases, high - 6**delta * low, low % 2))
        unread[prefix][(low % (1 << bits)) >> 1] += 1
        for x, v, phase, odds in records:
            if 0 < delta <= len(odds):
                tested += 1
                ternary_ok &= ternary_residue(v, phase, odds, delta) == x % 3**delta
    check.check('shortcut clock and ordinary path', clock_ok)
    check.check('reconstruction of every residue', code_ok)
    check.check('last crossing determines phases and intercept', all(len(s) == 1 for s in histories.values()))
    check.check(
        'uniform unread bits given each stopped prefix',
        all(len(c) == 1 << (bits - 1) and len(set(c.values())) == 1 for c in unread.values()),
    )
    check.check('reversed ternary residues', ternary_ok)
    counts = len(histories), pending, tested
    expected = (57, 1352, 1600) if args.quick else (247, 21872, 42336)
    check.check('prefix, pending step and ternary test counts', counts == expected, str(counts))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
