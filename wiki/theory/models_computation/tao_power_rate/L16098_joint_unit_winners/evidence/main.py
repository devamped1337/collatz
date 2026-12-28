"""Check the finite reverse search and numerical bounds for L16098.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16098_joint_unit_winners/evidence/main.py
Both modes enumerate all 18 reverse steps with integers, fractions and
the repository checker. Allow a few seconds. Full mode also tests the
alternating and companion paths on positive integer examples. The
reduction, density argument and infinite escapes are outside this check.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from typing import NamedTuple

from tools import Checker, evidence_parser

THRESHOLDS = (12, 14, 18, 23, 42, 60, 84, 116, 164, 228)
COUNTS = {
    2: (1, 2, 4, 14, 47, 157, 541, 182, 148, 40, 47, 19, 23, 8, 9, 1, 0, 0),
    3: (1, 2, 7, 23, 77, 260, 654, 289, 307, 157, 207, 110, 147, 85, 107, 52, 69, 36),
    4: (1, 2, 7, 24, 82, 283, 280, 38, 21, 0, 0, 0, 0, 0, 0, 0, 0, 0),
}


class Edge(NamedTuple):
    """A change of the winning label and the numerator of its increment."""

    change: int
    numerator: int
    upper: Fraction


class State(NamedTuple):
    """One suffix with the restrictions on its earliest winner."""

    rank: int
    label: int
    binary: int
    residues: tuple[int, ...]
    edges: tuple[Edge, ...]


def threshold(rank: int) -> Fraction:
    """Return the inclusive lower endpoint of one rank."""
    shift = max(0, (rank - 8) // 2)
    return Fraction(THRESHOLDS[rank - 2 * shift] << shift, 12)


def advance(x: int) -> tuple[int, int]:
    """Return the actual gap and image of a positive odd integer."""
    y = 3 * x + 1
    gap = (y & -y).bit_length() - 1
    return gap, y >> gap


def follows(rows: list[tuple[int, int, Fraction]], x: int, label: int) -> bool:
    """Check one actual path against the suffix winners and strict caps."""
    for i, (k, w, cap) in enumerate(rows):
        if label > 2:
            return False
        # Express both costs in units of the smaller of the label powers.
        scale = 1 << max(k - label, 0)
        power = 1 << max(label - k, 0)
        difference = power * x - scale * w
        if i and difference < 0:
            return False
        if (difference + power) * cap.denominator >= scale * cap.numerator:
            return False
        gap, x = advance(x)
        label += gap
    return True


def candidates(rows: list[tuple[int, int, Fraction]], residue: int) -> bool:
    """Look for an odd rival, including the possibility of a cheaper nonunit."""
    k, w, cap = rows[0]
    for error in range(3, (cap.numerator - 1) // cap.denominator + 1, 2):
        for a in range(error.bit_length() + 1):
            power = 1 << a
            if 3 * power > 4 * error or (w + error) % (2 * power):
                continue
            if error < power and (a < 2 or (residue + error - power) % 3):
                continue
            if follows(rows, (w + error) // power - 1, k + a):
                return True
    return False


def predecessors(state: State) -> Iterator[State]:
    """Extend the suffix by one step and test the two true continuations."""
    upper = state.edges[0].upper if state.edges else Fraction(131, 27)
    for change in range(-state.rank, 5):
        rank = state.rank + 2 * change - 3
        if change == 0 or rank < 4:
            continue

        # Clear the denominator on a switch before inverting three.
        denominator = 1 << max(-change, 0)
        factor = 1 << max(change, 0)
        b = state.binary % denominator if change < 0 else 1
        arrival = b % 3 if change < 0 else factor % 3
        if arrival not in state.residues:
            continue
        bound = min(threshold(rank + 1), (factor * upper + b) / (3 * denominator))
        if bound <= threshold(rank):
            continue
        label = state.label - change
        modulus = 1 << (5 - label)
        binary = ((factor * state.binary - b) // denominator) * pow(3, -1, modulus)
        binary %= modulus
        if binary % 2 == 0 or binary % 16 == 3 or (rank == 4 and binary % 32 != 7):
            continue

        # Use a positive lift for the binary test. Ternary tests stay separate.
        edges = (Edge(change, b, bound), *state.edges)
        x = binary + modulus
        k, w = label, x
        rows = []
        for edge in edges:
            rows.append((k, w, edge.upper))
            if edge.change > 0:
                gap, w = advance(w)
                if gap != edge.change:
                    raise ArithmeticError('direct edge lost its gap')
            else:
                w = (3 * w << -edge.change) + edge.numerator
            k += edge.change
        if k != 0 or w % 32 != 7:
            raise ArithmeticError('lift changed the terminal residue')
        rows.append((k, w, Fraction(131, 27)))
        if not follows(rows, x, label):
            continue
        residues = tuple(
            a for a in (1, 2) if (change <= 2 or a == 1) and candidates(rows, a)
        )
        if residues:
            yield State(rank, label, binary, residues, edges)


def reverse(check: Checker) -> None:
    """Stop at the preceding four, the final pair of twos, or depth 18."""
    states = [State(4, 0, 7, (1, 2), ())]
    counts: dict[int, list[int]] = {last: [] for last in COUNTS}
    for length in range(1, 19):
        new = []
        returns = []
        for state in states:
            for prior in predecessors(state):
                word = tuple(edge.change for edge in prior.edges)
                if word[-2:] == (2, 2):
                    continue
                if length == 18 and word[-3:] != (-2, 4, 3):
                    raise ArithmeticError(f'unexpected final triple {word}')
                if prior.rank == 4:
                    returns.append(word)
                else:
                    new.append(prior)
        expected = []
        if length >= 4 and length % 2 == 0:
            expected = [(1,) + (1, 2) * ((length - 4) // 2) + (-2, 4, 3)]
        if returns != expected:
            raise ArithmeticError(f'previous fours at depth {length}: {returns}')
        states = new
        for last, row in counts.items():
            row.append(sum(state.edges[-1].change == last for state in states))
    for last, row in counts.items():
        check.check(
            f'continuing at each depth, final {last}', tuple(row) == COUNTS[last]
        )


def numerical_bounds(check: Checker) -> None:
    """Test the rank caps and the strict margins in the density argument."""
    two = Fraction(2)
    check.check(
        'potential approximates twice the log remainder',
        all(
            threshold(r) ** 2 >= two ** (r - 2)
            and threshold(r + 1) ** 2 <= two ** (r + 2)
            for r in range(13)
        ),
    )
    for q in (3, 4, 5):
        for r in range(q, 13):
            parity = (r - q) % 2
            if q == 5 and parity:
                continue
            cap = 7 if q == 5 or parity else 5
            if two ** ((q + parity - r) // 2) * threshold(r + 1) > cap:
                raise ArithmeticError(f'label cap at {q}, {r}')
    check.check('fourteen steps', 2 * 8**7 < 9**7)
    check.check('first missed label', 16 * 8**2495 < 9**2495)
    check.check('log growth at rank six', 20**100 > 2**151 * 7**100)
    check.check('log growth after a switch', 32**100 > 2**154 * 11**100)
    check.check('log of three', 2**1584 < 3**1000 < 2**1585)
    defect = Fraction(2, 10**7)
    eps = Fraction(5, 10**5)
    check.check(
        'admissible rank-five starts',
        (Fraction(1, 200) - defect / 2) / Fraction(51, 100) - 121 * defect
        > Fraction(5, 1000)
        > defect / eps + 60 * defect,
    )
    check.check('zero defects through the cap test', 15061 * eps < 1)
    check.check('switch margin', Fraction(250 - 1, 25) > 4 + 10000 * eps)
    check.check('even failures', eps * 10003 < 30 - 1)
    check.check(
        'companion margin',
        1000 * (4 + eps * 15000) < 84 * 4815 - 585 * (15003 - 3 * 4815),
    )


def examples() -> bool:
    """Test alternating pairs and the true path of each shifted companion."""
    for valuation in range(7, 41):
        for odd in (1, 3, 5, 7):
            initial = odd << valuation
            x = initial - 5
            for m in range(1, (valuation - 1) // 3 + 1):
                first, x = advance(x)
                second, x = advance(x)
                if (first, second) != (1, 2) or (x + 5) * 8**m != 9**m * initial:
                    return False
            for a in range(3):
                companion = (initial >> a) - 1
                for j in range(1, valuation - a):
                    gap, companion = advance(companion)
                    if gap != 1 or (companion + 1) << (a + j) != 3**j * initial:
                        return False
                if advance(companion)[0] < 2:
                    return False
    return True


def main() -> int:
    """Replay all proof calculations in both modes."""
    args = evidence_parser(__doc__ or 'Check L16098.').parse_args()
    check = Checker()
    numerical_bounds(check)
    reverse(check)
    if not args.quick:
        check.check('alternating paths and companions', examples())
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
