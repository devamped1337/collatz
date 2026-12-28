"""Test the supercritical price and the epoch corridor at first margin events.

Every head below the bound that is prime to three, of either parity, is
walked at the bump levels one to three until its first margin event or the
horizon of three bit lengths plus twelve epochs. All arithmetic uses Python
integers and fractions. The range is finite and the general statement is
proved on paper. Run from the repository root with uv run --no-sync python
and the path of this file.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

# least a >= 0 with 2^a x = 2 or 8 modulo 9, keyed by x modulo 9
GAP = {1: 1, 2: 0, 4: 1, 5: 2, 7: 3, 8: 0}


def step(x: int) -> tuple[int, int, bool]:
    """Return the steering gap, the steered backstep and its integrality."""
    a = GAP[x % 9]
    q, r = divmod((x << (a + 1)) - 1, 3)
    return a, q, r == 0


def doubled_margin(x: int) -> int:
    """Return twice the margin x - 3*2^(bitlen(x)-2), an integer."""
    return 2 * x - 3 * (1 << (x.bit_length() - 1))


def power_two(n: int) -> Fraction:
    """Return two to an integer power."""
    return Fraction(1 << n) if n >= 0 else Fraction(1, 1 << -n)


def walk(head: int, ell: int, tally: Counter) -> dict | None:
    """Walk to the first margin event and check every clause there."""
    b = head.bit_length()
    x, y = head, head << (2 * ell)
    s_x = s_y = deep = c_x = c_y = 0
    for j in range(3 * b + 13):
        mx, my = doubled_margin(x), doubled_margin(y)
        tally['nonzero margins'] += mx != 0 and my != 0
        tally['states'] += 1
        a_j = j + s_x
        beta = x.bit_length()
        e = y.bit_length() - beta
        # carry identities and the bit-length ledgers on the agreed prefix
        tally['carry'] += 3**j * x == (head << a_j) - c_x
        tally['carry'] += 3**j * y == ((head << (2 * ell)) << (j + s_y)) - c_y
        tally['ledger'] += beta == b + s_x - deep
        tally['ledger'] += e == 2 * ell + s_y - s_x
        tally['ledger'] += a_j - beta + 2 == j + deep - b + 2
        if (mx <= 0) != (my <= 0):
            zeta = Fraction(c_x, 3**j)
            zeta_y = Fraction(c_y, 3**j)
            eta = y * power_two(-e) - x
            m = Fraction(mx, 2)
            d = a_j - beta + 2
            return {
                'j': j,
                'd': d,
                'D': deep,
                'b': b,
                'm': m,
                'identity': eta == zeta - zeta_y * power_two(-e),
                'companion margin': Fraction(my, 2) == power_two(e) * (m + eta),
                'delta': (zeta + m) / (3 * power_two(beta - 2)),
                'center': (head << a_j) * 2
                == 3 ** (j + 1) * (1 << (beta - 1)) + 2 * 3**j * (m + zeta),
            }
        # the price at an agreed epoch, for the control
        tally['agreed epochs'] += 1
        tally['price fails off events'] += 3 ** (j + 1) >= 1 << (j + deep + 2)
        deep += mx < 0
        a, x, whole = step(x)
        a_y, y, whole_y = step(y)
        tally['integral steps'] += whole and whole_y
        tally['steps'] += 1
        c_x = (c_x << (a + 1)) + 3**j
        c_y = (c_y << (a_y + 1)) + 3**j
        s_x += a
        s_y += a_y
    return None


def main() -> int:
    """Run the walk over every head below the bound."""
    quick = evidence_parser(__doc__).parse_args().quick
    bits = 11 if quick else 15
    chk = Checker()
    tally: Counter = Counter()
    events: list[tuple[int, int, dict]] = []
    for head in range(1, 1 << bits):
        if head % 3 == 0:
            continue
        for ell in (1, 2, 3):
            row = walk(head, ell, tally)
            if row is not None:
                events.append((head, ell, row))
    print(f'heads below 2^{bits} prime to 3, levels 1 to 3: {len(events)} first events')
    parity = Counter(head % 2 for head, _, _ in events)
    sign = Counter(row['m'] > 0 for _, _, row in events)
    print(
        f'  odd heads {parity[1]}, even heads {parity[0]}; positive margins {sign[True]}'
    )
    chk.check('events occur at heads of both parities', parity[0] > 0 and parity[1] > 0)
    chk.check('events occur on both margin arms', sign[True] > 0 and sign[False] > 0)
    chk.check('every backstep is integral', tally['integral steps'] == tally['steps'])
    chk.check('no margin is zero', tally['nonzero margins'] == tally['states'])
    chk.check('carry identities at every epoch', tally['carry'] == 2 * tally['states'])
    chk.check(
        'bit-length ledgers at every epoch', tally['ledger'] == 3 * tally['states']
    )
    chk.check('event epochs are positive', all(row['j'] >= 1 for _, _, row in events))
    chk.check(
        'defect identity at every event', all(row['identity'] for _, _, row in events)
    )
    chk.check(
        'companion margin identity',
        all(row['companion margin'] for _, _, row in events),
    )
    chk.check('event-center identity', all(row['center'] for _, _, row in events))
    chk.check(
        'delta is positive at every event',
        all(row['delta'] > 0 for _, _, row in events),
    )
    price = all(
        3 ** (row['j'] + 1) < 1 << (row['j'] + row['D'] + 2) for _, _, row in events
    )
    chk.check('supercritical price at every event', price)
    floor = all(2 * row['j'] >= row['b'] + row['d'] - 2 for _, _, row in events)
    chk.check('2j >= b + d - 2 at every event', floor)
    window = [(head, ell, row) for head, ell, row in events if ell == 1 and row['d'] <= 2]
    ceiling = all(3 ** (row['j'] + 1) < 1 << (row['b'] + 2) for _, _, row in window)
    chk.check('corridor ceiling at in-window events', ceiling)
    print(
        f'  in-window l=1 events: {len(window)}; least d: {min(r["d"] for _, _, r in events)}'
    )
    least = min(events, key=lambda item: item[2]['delta'])
    print(
        f'  least delta {float(least[2]["delta"]):.3e} at head {least[0]}, level {least[1]}'
    )
    fails = tally['price fails off events']
    print(
        f'  control: the price fails at {fails} of {tally["agreed epochs"]} agreed epochs'
    )
    chk.check('the price is not a property of every agreed epoch', fails > 0)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
