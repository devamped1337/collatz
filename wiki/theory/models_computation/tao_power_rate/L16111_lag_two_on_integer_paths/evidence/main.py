"""Test finite arrival bounds, product masks, contact identities, and orbits.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16111_lag_two_on_integer_paths/evidence/main.py
Allow a few seconds. Both modes use Python integers and tools.Checker for
the complete finite reductions. Quick mode reduces the extra gap and orbit
samples. The program does not verify the asymptotics or occupation input.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def row(y: int, length: int) -> str:
    """Iterate the lift and read the exact floor differences."""
    result = ''
    for _ in range(length):
        z = 3 * y + (y & -y)
        result += str(2 + y.bit_length() - z.bit_length())
        y = z
    return result


def check_small(check: Checker) -> list[int]:
    """Compute all first arrivals below the cutoff and exhaust the crossing test."""
    arrivals = []
    for odd in range(1, 32768, 2):
        u = odd
        h = 0
        while u != 1 and h < 113:
            u = 3 * u + 1
            u //= u & -u
            h += 1
        check.check(f'odd part {odd}', u == 1)
        arrivals.append(h)
    check.check('long arrival', arrivals[26623 // 2] == 113)
    hits = []
    for j in range(1, 6):
        for k in range(1, 3 ** (j - 1)):
            value = 3 * k + (k & -k)
            if value >= 3**j:
                hits.append((j, k, value))
    check.check('crossing list', hits == [(3, 8, 32), (5, 64, 256), (5, 80, 256)])
    check.check('lower rate', 98305**1318 < 2 ** (17 * 1318 - 547))
    check.check('upper rate', 3**12 > 2**19)
    return arrivals


def live(length: int) -> list[str]:
    """Build words by rejecting all forbidden suffixes."""
    words = ['']
    for _ in range(length):
        words = [
            w
            for prefix in words
            for bit in '01'
            if not (w := prefix + bit).endswith(('11', '000', '00100'))
        ]
    return words


def products(a: str, b: str) -> list[int]:
    """Count a positive, negative, or vanishing contribution at each date."""
    v = [int(x) - int(y) for x, y in zip(a, b, strict=True)]
    return [x * y for x, y in zip(v[:-2], v[2:], strict=True)]


def marked(mask: str) -> bool:
    """Apply the two forbidden-word tests."""
    return '11' not in mask and '00000' not in mask


def check_words(check: Checker) -> None:
    """Test ambiguous signed prefixes and the distinct unsigned observations."""
    words = live(8)
    check.check('eight-bit count', len(words) == 11)
    decode = {}
    sparse = set()
    for a, b in product([*words, '00000000'], repeat=2):
        mask = ''.join(str(abs(v)) for v in products(a, b))
        check.check('detection', marked(mask) == (a in words) ^ (b in words))
        if not marked(mask) and '11' not in mask:
            sparse.add(mask)
        if a in words and b == '00000000':
            decode[mask] = a
    check.check(
        'live pairs without adjacent marks', sparse == {'000001', '100000', '000000'}
    )
    check.check('unique decoding', sorted(decode.values()) == words)
    check.check(
        'signed ambiguity at five',
        products(row(1, 7), row(71, 7))
        == products(row(27, 7), row(129, 7))
        == [1, 0, 0, 0, 0],
    )


def check_gaps(check: Checker, limit: int) -> None:
    """Count signs independently inside each possible live contact gap."""
    total = negative = 0
    for length in range(5, limit + 1):
        candidates = [w[1:-1] for w in live(length + 1) if w[0] == w[-1] == '1']
        for a, b in product(candidates, repeat=2):
            if int(a, 2) & int(b, 2):
                continue
            total += 1
            values = products(a, b)
            p, m = values.count(1), values.count(-1)
            h = a.count('1') + b.count('1')
            check.check(
                'gap identities', p + 3 * m == length - 5 and m == length - 3 - h
            )
            if m:
                negative += 1
                check.check('minimum gap', length >= 10)
    check.check('nonempty gap samples', total > negative > 0)
    print('Complete live gaps, with negatives', total, negative)


def check_intervals(check: Checker, arrivals: list[int], limit: int) -> None:
    """Compare the observations with actual arrivals on whole and clipped paths."""
    for x in range(1, limit + 1):
        for z in (x + 1, 3 * x + 17):
            a, b = row(x, 125), row(z, 125)
            s, t = sorted(arrivals[(v // (v & -v)) // 2] for v in (x, z))
            values = products(a, b)
            stream = ''.join(str(abs(v)) for v in values)
            marks = {j for j in range(118) if marked(stream[j : j + 6])}
            check.check(
                'arrival sandwich',
                set(range(max(0, s - 2), t - 8))
                <= marks
                <= set(range(max(0, s - 8), t - 5)),
            )
            for low, high in ((0, 117), (s // 2, t), (s, s + 4), (t // 2, t + 3)):
                gap = max(0, min(t, high) - max(s, low))
                p1 = sum(
                    {a[i : i + 3], b[i : i + 3]} == {'101', '010'}
                    for i in range(low, high - 2)
                )
                signed = sum(values[low : max(low, high - 2)])
                check.check(
                    'clipped contribution',
                    2 * (gap - 8) + 5 * p1 - 10 <= 10 * signed
                    and signed <= gap + 2 + p1,
                )


def main() -> int:
    """Run all exact reductions and the additional samples."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    arrivals = check_small(check)
    check.check(
        'ambiguity arrivals',
        [arrivals[x // 2] for x in (1, 71, 27, 129)] == [0, 37, 41, 44],
    )
    check_words(check)
    check_gaps(check, 13 if args.quick else 23)
    check_intervals(check, arrivals, 24 if args.quick else 256)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
