"""Verify the direct-return and simultaneous-winner thresholds exactly.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence/main.py
Requires tools from this repository. The full check takes a few seconds and
includes sample positive unit targets. The quick check skips the samples.
The proof supplies the tail inductions and the interpretation on escape.
"""

from fractions import Fraction
from functools import cache
from pathlib import Path

from tools import Checker, evidence_parser


def switch_charge(v):
    return max(5, 6 if v == 3 else 0, v + 2, (6 * v + 4) // 5)


def blocks():
    """Generate a superset of the allowed blocks, up to the size cutoff."""
    for ones in range(3):
        middle = (1,) if ones else (1, 2, 3)
        for g in middle + tuple(range(-16, -1)):
            fours = 0
            if abs(g) == 2:
                fours = 2 if ones else 3
            elif g <= -6:
                fours = 1 if g > -9 else 2
            for count in range(fours + 1):
                yield (-1,) * ones + (g,) + (4,) * count
    yield (-3, 1)
    yield (-3, -1)
    for v in range(3, 17):
        for count in range(1 + int(v >= 6) + int(v >= 9)):
            yield (-3, -v) + (4,) * count


def switch_floor(word):
    if word[0] == -2:
        return Fraction(13, 9)
    return {
        (-1, -2, 4): Fraction(275, 243),
        (-1, -2, 4, 4): Fraction(2731, 2187),
        (-1, -1, -2, 4, 4): Fraction(17, 3),
    }.get(word, 1)


def propagate(word, bound):
    """Upper bound for the incoming Z with the given outgoing bound."""
    for i in reversed(range(len(word))):
        gap = word[i]
        c = {
            -1: Fraction(1, 2),
            -2: Fraction(1, 4),
            -3: Fraction(7, 8),
            -4: Fraction(13, 16),
        }.get(gap, 1)
        if word == (-3,):
            c = Fraction(1, 8)
        elif word[i:] == (-7, 4):
            c = Fraction(37, 128)
        elif word[i:] == (-11, 4, 4):
            c = Fraction(709, 2048)
        bound = (c + Fraction(2) ** gap * bound) / 3
    return bound


def check_switches(check):
    data = Path(__file__).parent / 'assets' / 'thresholds.txt'
    table = tuple(map(int, data.read_text().split()))
    if len(table) != 66:
        raise ValueError('expected 66 thresholds')

    @cache
    def threshold(i):
        if i < 0:
            raise ValueError('negative rank')
        power = max(0, (i - 40) // 26)
        return Fraction(table[i - 26 * power] << (5 * power), 100)

    check.check('initial thresholds', threshold(0) == 1 < threshold(1))
    check.check(
        'threshold order', all(threshold(i) <= threshold(i + 1) for i in range(66))
    )
    check.check('threshold beyond all floors', threshold(40) > 6)
    upper = Fraction(1, 3) + sum(
        Fraction(1 << ((10 * i - 1) // 7), 3 ** (i + 1)) for i in range(1, 8)
    ) / (1 - Fraction(2**10, 3**7))
    check.check('strict record rank', upper == Fraction(8185, 3489) < threshold(7))
    check.check('binary logarithm comparison', 3**12 > 2**19)
    check.check(
        'final three fours', 128 < propagate((4, 4, 4), 1) == Fraction(4409, 27) < 256
    )
    check.check(
        'terminal and local rivals',
        propagate((-1, -2, 4), 1) == Fraction(7, 27)
        and propagate((-1, -2, 4, 4), Fraction(71, 27)) == Fraction(2731, 2187),
    )

    def candidates(v, fours):
        residue, period = (5, 32) if fours == 1 else (197, 512)
        period = min(period, 1 << v)
        return list(range(residue % period, 1 << v, period))

    def possible(v, fours):
        return [a for a in candidates(v, fours) if a % 3 == 1]

    check.check(
        'two fours before the residue test',
        [candidates(v, 2) for v in (6, 7, 8)] == [[5], [69], [197]],
    )

    check.check('size five followed by four', not possible(5, 1))
    check.check(
        'two fours at sizes six to eight', all(not possible(v, 2) for v in (6, 7, 8))
    )
    check.check('one four at size seven', max(possible(7, 1)) == 37)
    check.check('two fours at size eleven', max(possible(11, 2)) == 709)
    ordinary = terminals = comparisons = 0
    bad = []
    seen = set()
    for word in blocks():
        if word in seen:
            raise ArithmeticError('repeated block')
        seen.add(word)
        credit = 4 * (sum(word) - len(word)) - sum(
            switch_charge(-g) for g in word if g < 0
        )
        if word[-3:] == (4, 4, 4):
            terminals += 1
            if credit < 0 or threshold(credit + 1) <= propagate(word, 1):
                bad.append(word)
            continue
        ordinary += 1
        low = switch_floor(word)
        if low > 6 or (min(word) <= -12 and -credit < 43):
            bad.append(word)
        for i in range(max(0, 1 + credit), 66 + max(0, credit)):
            comparisons += 1
            if max(threshold(i), low) < propagate(word, threshold(i - credit)):
                bad.append((word, i))
    check.check(
        'block and rank coverage',
        (ordinary, terminals, comparisons) == (150, 2, 9894),
        str((ordinary, terminals, comparisons)),
    )
    check.check('all block inequalities', not bad, str(bad[:3]))
    print('Ordinary rank comparisons', comparisons)
    cases = []
    for d in range(3):
        fours = (4,) * d
        check.check(
            f'initial deficit after {d} fours',
            all(
                propagate(fours, threshold(5 * p - 12 * d))
                <= 2**p + (1 if not d else 3)
                for p in range(1, 15)
                if 5 * p > 12 * d
            ),
        )
        for p in range(2, 15):
            r = 5 * p - 2 - 12 * d
            if r <= 0:
                continue
            price = propagate(fours, threshold(r))
            if price > 3 * (1 << (p - 2)) + int(p >= 3):
                cases.append((d, p, price))
        check.check(
            f'initial tail after {d} fours',
            all(
                5 * p - 12 * d >= 40
                and propagate(fours, threshold(5 * p - 12 * d)) <= 3 * 2 ** (p - 2)
                for p in range(15, 41)
            ),
        )
    check.check(
        'two possible odd corrections',
        cases == [(2, 6, Fraction(11803, 225)), (2, 7, Fraction(22171, 225))],
        str(cases),
    )
    check.check('corrected entries', all(price <= 2**p - 5 for _, p, price in cases))


def check_winners(check):
    base = (12, 14, 18, 23, 42, 60, 84, 116, 164, 228)

    def threshold(r):
        if r < 8:
            return base[r]
        return base[8 + r % 2] << ((r - 8) // 2)

    check.check('common start', threshold(0) == 12 < threshold(1))
    check.check('common order', all(threshold(r) < threshold(r + 1) for r in range(10)))
    check.check(
        'common deficit',
        all(threshold(2 * p) <= 12 * (1 + (1 << p)) for p in range(1, 4))
        and threshold(8) <= 12 * 16,
    )
    check.check(
        'common odd deficit', all(threshold(2 * p - 1) <= 9 * 2**p for p in range(2, 6))
    )
    total = 0
    for fail in [0, 1]:
        for change in [1, 2, 3, 4, -1, -2, -3]:
            scale = Fraction(2) ** change
            upper = 1 - scale if change in (-1, -2) else 1
            bad = []
            for i in range(16):
                j = i + 2 + fail - 2 * change
                if j <= 0:
                    continue
                total += 1
                lower = max(threshold(i), (44 if change == 1 else 36) * fail)
                if 3 * lower < 12 * upper + scale * threshold(j):
                    bad.append(i)
            check.check(f'common failure {fail} change {change}', not bad, str(bad))
    check.check('common winner coverage', total == 196, str(total))
    print('Common winner inequalities', total)
    price = Fraction(35, 12)
    check.check('size one switch', 3 - Fraction(1, 14) > price)
    check.check('larger switch', Fraction(20, 7) * (3 - Fraction(1, 80)) > price**2)
    check.check('small direct pair with endpoint bonus', 8 > Fraction(4, 3) * 2 * price)
    check.check('group bonus', price > Fraction(8, 3))
    check.check(
        'arrival after a tolerance failure',
        min(
            Fraction(3 * 7 - 1, 4),
            Fraction(3 * 19 - 1, 8),
            Fraction(3 * 27 - 1, 16),
            Fraction(49 - 1, 16),
        )
        == 3,
    )
    check.check('two initial ones', Fraction(224, 9) > price**3)


def step(x):
    a = 3 * x + 1
    g = (a & -a).bit_length() - 1
    return a >> g, g


@cache
def best(y, d, units):
    """Best inverse offset and its duration. The last gap suffices to recurse."""
    if d == 0:
        return Fraction(0), 0
    offers = []
    for g in range(1, d + 5):
        v, r = divmod((y << g) - 1, 3)
        if r or ((units or d > 1) and v % 3 == 0):
            continue
        t, h = best(v % 3**d, d - 1, units)
        offers.append(((1 + 3 * t) / (1 << g), g + h))
    return max(offers)


@cache
def shortest(y, d, units):
    if d == 0:
        return 0
    bound = 4 * d
    for g in range(1, 3 * d + 2):
        if g + d - 1 >= bound:
            break
        v, r = divmod((y << g) - 1, 3)
        if r or ((units or d > 1) and v % 3 == 0):
            continue
        bound = min(bound, g + shortest(v % 3**d, d - 1, units))
    return bound


def sample(check, y, n, units):
    winners = []
    m = []
    h = []
    for d in range(n + 1):
        residue = y % 3 ** (d + 1)
        offset, duration = best(residue, d, units)
        m.append(shortest(residue, d, units))
        h.append(duration)
        x = (y - offset) * (1 << duration) / 3**d
        if x.denominator != 1 or x <= 0 or not int(x) % 2 or (units and not int(x) % 3):
            raise ValueError(f'Bad source at {d}')
        z = int(x)
        winners.append(z)
        for _ in range(d):
            z, g = step(z)
            duration -= g
        check.check(f'forward path {y} depth {d}', (z, duration) == (y, 0))
    switches = [d for d in range(1, n + 1) if step(winners[d])[0] != winners[d - 1]]
    return winners, m, h, switches


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_switches(check)
    check_winners(check)
    if args.quick:
        print('Quick run omits both inverse profiles.')
    else:
        w, m, h, s = sample(check, 187, 4, True)
        check.check('actual final gaps', [step(u)[1] for u in w[1:4]] == [4, 4, 4])
        check.check('unit sources', w == [187, 997, 5317, 28357, 2363])
        check.check(
            'three fours at the end',
            h == [0, 4, 8, 12, 10] and m == [0, 4, 7, 9, 10] and s == [4],
        )
        w, m, h, s = sample(check, 105486011, 11, False)
        check.check('odd shortest', m == [0, 1, 2, 6, 9, 10, 12, 13, 15, 16, 17, 18])
        check.check(
            'odd winning durations', h == [0, 1, 2, 6, 10, 10, 16, 16, 15, 20, 21, 18]
        )
        check.check(
            'odd switches', s == [3, 4, 5, 6, 7, 8, 9, 11] and w[11] == 156099311
        )
        z = 6090751
        gaps = []
        for _ in range(8):
            z, g = step(z)
            gaps.append(g)
        check.check('eight ones', gaps == [1] * 8 and z == w[11])
        check.check('shortest at the padded seed', h[11] == m[11])
        padded = m + [m[11] + j for j in range(1, 9)]
        scores = [7 * duration - 10 * d for d, duration in enumerate(padded)]
        records = [i for i in range(1, len(scores)) if scores[i] < min(scores[:i])]
        check.check('last two strict records', records[-2:] == [2, 19], str(records))
        check.check(
            'record comparison fails over odds',
            len([d for d in s if d > 2]) > padded[19] - padded[2] - 17,
        )
        check.check(
            'unit switch estimate fails for all odds', 5 * len(s) > 4 * (m[11] - 11)
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
