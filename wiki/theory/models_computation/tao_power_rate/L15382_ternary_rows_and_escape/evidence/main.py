"""Check signed trit rows, marked inverse paths and the binary mask in L15382.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/evidence/main.py
from the repository root. Both modes take a few CPU seconds with tools and
integer and rational arithmetic. The checks cover the first five trit rows,
three sampling strides and finite binary words. No limiting law is tested.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser, syr_step


def require(ok: bool, message: str) -> None:
    """Stop on a failed identity even under optimized Python."""
    if not ok:
        raise ValueError(message)


def trit_row(previous: list[Fraction]) -> list[Fraction]:
    """Push a full period by one independent geometric gap."""
    q = 3 * len(previous)
    period = 2 * len(previous)
    require(pow(2, period, q) == 1, 'geometric period')
    row = [Fraction()] * q
    for g in range(1, period + 1):
        weight = Fraction(3 << (period - g), (1 << period) - 1)
        unit = pow(2, -g, q)
        for x, value in enumerate(previous):
            row[unit * (1 + 3 * x) % q] += value * weight
    return row


def tail_at(y: int, difference: list[Fraction]) -> Fraction:
    """Sum the parents above the preceding box, including arbitrarily long gaps."""
    q = len(difference)
    period = 2 * q
    total = Fraction()
    for g in range(1, period + 1):
        x, remainder = divmod((y << g) - 1, 3)
        if remainder:
            continue
        # Adding a period preserves the parent modulo q. Discard initial
        # terms of this progression until its parent clears the cutoff.
        first = g
        while ((y << first) - 1) // 3 <= q // 3:
            first += period
        total += Fraction(3, y << first) * difference[x % q]
    return total * Fraction(1 << period, (1 << period) - 1)


def check_rows(checker: Checker) -> None:
    """Recover each signed box by forwarding the previous box and its tail."""
    early = (Fraction(), Fraction(1, 7), Fraction(-31482, 339815))
    row = [Fraction(1)]
    previous = []
    box = {}
    for k in range(1, 6):
        old = row
        row = trit_row(old)
        q = len(old)
        require(sum(row) == 3 * q and 0 <= min(row) <= max(row) <= 2**k, 'density')
        require(all(sum(row[x::q]) == 3 * old[x] for x in range(q)), 'projection')
        change = [mass - old[x % q] for x, mass in enumerate(row)]
        observed = {y: change[y] / y for y in range(1, q + 1, 2)}
        if k == 1:
            require(row == [0, 1, 2] and observed[1] == 0, 'initial box')
        else:
            pushed = dict.fromkeys(observed, Fraction())
            loss = Fraction()
            for x, mass in box.items():
                y, _ = syr_step(x)
                cost = mass / (3 * x + 1)
                pushed[y] += mass - cost
                loss += cost
            require(sum(box.values()) == sum(pushed.values()) + loss, 'discount')
            for y, mass in pushed.items():
                require(observed[y] == mass + tail_at(y, previous), 'incoming row')
        total = sum(observed.values())
        winner = (1, 1, 5, 5, 1)[k - 1]
        largest = max(observed.values())
        checker.check(
            f'trit {k}, {len(observed)} signed sites, push and tail',
            (k > len(early) or total == early[k - 1])
            and [y for y, mass in observed.items() if mass == largest] == [winner],
        )
        previous, box = change, observed


def check_marks(checker: Checker) -> None:
    """Decode each prefix from its terminal and compare with the original path."""
    for b in (1, 2, 3):
        checked = retained = 0
        for x in range(1, 256, 2):
            y = x
            path, gaps = [], []
            for _ in range(6):
                path.append(y)
                y, g = syr_step(y)
                gaps.append(g)
            # Reversing the chronological gaps turns suffixes into offset prefixes.
            duration = 0
            offset = Fraction()
            marked = []
            for j, g in enumerate(reversed(gaps), 1):
                duration += g
                offset += Fraction(3 ** (j - 1), 1 << duration)
                if j % b == 0:
                    site = (y - offset) * (1 << duration) / 3**j
                    require(site.denominator == 1, 'integral sample')
                    marked.append(site.numerator)
            if duration <= 48 and y <= 3**6:
                retained += 1
                require(
                    ((y - offset) * (1 << duration)) % 3**6 == 0, 'retained trit class'
                )
            require(marked == path[::b][::-1], 'sample order')
            code = sum(Fraction(1, 3**z) for z in marked)
            end = code + Fraction(1, 3**y)
            require(
                end == sum(Fraction(1, 3**z) for z in [*path[::b], y]),
                'interval endpoint',
            )
            require(
                Fraction(3**6, 1 << duration) / (y - offset) == Fraction(1, x),
                'reciprocal coefficient',
            )
            if len(set(marked)) == len(marked):
                require(
                    all(int(code * 3**z) % 3 == 1 for z in marked),
                    'distinct site digits',
                )
                checked += 1
        checker.check(
            f'stride {b}, 128 starts, {checked} distinct samples, {retained} pass both cuts',
            checked > 0 and 0 < retained < 128,
        )


def check_mask(checker: Checker) -> None:
    """Realize every binary digit list through length six in its residue class."""
    tested = 0
    for length in range(1, 7):
        for digits in product((0, 1), repeat=length):
            # The last numerator is divisible by 8^length. This fixes
            # the initial M modulo 8^length since nine is odd.
            modulus = 8**length
            offset = sum(9 ** (length - j - 1) * 8**j * d for j, d in enumerate(digits))
            start = offset * pow(9, -length, modulus) % modulus + modulus
            x = 2 * start - 7
            m = start
            for i, digit in enumerate(digits):
                z, g = syr_step(x)
                y, h = syr_step(z)
                require(
                    x % 16 == 9 + 2 * digit and (g, h) == (2 - digit, 1 + digit),
                    'binary gap pair',
                )
                require(y > x and 8 * ((y + 7) // 2) == 9 * m - digit, 'binary step')
                if i + 1 < length:
                    require(
                        (z % 16 in (9, 11)) == (digit == digits[i + 1]),
                        'overlapping phases',
                    )
                x, m = y, (y + 7) // 2
            tested += 1
    for x in range(1, 4096, 2):
        z, g = syr_step(x)
        _, h = syr_step(z)
        require(((g, h) in ((1, 2), (2, 1))) == (x % 16 in (9, 11)), 'mask converse')
    checker.check(f'{tested} binary words and 2048 mask tests', tested == 126)


def main() -> int:
    """Run the same finite checks in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_rows(checker)
    check_marks(checker)
    check_mask(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
