"""Check the basin of 0 and the witnesses for attainable splits, exactly.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/evidence/main.py
Allow two minutes. With --quick the run takes a few seconds.

A map (a, I) is u -> 3^a u + I with an integer a and I in Z[1/3]. T acts on
Z[1/3] by the parity of the reduced numerator. All arithmetic is exact, with
integers and Fractions. The program checks:

- the elements of Z[1/3] that T sends to 0 in t steps, built backward from
  0, are the 2^t sums -sum 2^(t_r)/3^r over the subsets t_1 < ... < t_J of
  {0, ..., t-1}, with the odd steps at the dates t_r, the first visit to 0
  at date t_J + 1 and denominator 3^J;
- for fixed and seeded random lists of maps, some with negative exponents
  or intercepts outside the integers, that for each split seen as the exact
  partition at a prefix the point constructed in the proof cuts it out;
- for six fixed lists, that the splits cut out by the points of a grid are
  the attainable splits found by enumerating the prefixes.

The passage from a point to an attainable split is proved, not computed.
"""

from __future__ import annotations

import random
from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser

Map = tuple[int, Fraction]
State = frozenset[tuple[Map, int]]


def make(*pairs: tuple[int, int | Fraction]) -> tuple[Map, ...]:
    """Return a list of maps with intercepts as Fractions."""
    return tuple((a, Fraction(i)) for a, i in pairs)


# Lists whose attainable splits all appear at short prefixes.
FIXED: tuple[tuple[Map, ...], ...] = (
    make((0, 0), (1, 1), (2, 4)),
    make((0, 0), (1, 2), (2, 8)),
    make((0, 0), (0, 1), (0, 3)),
    make((0, 0), (0, 1), (1, 1), (1, 4)),
    make((0, 0), (0, 1), (1, 1), (1, 2)),
    make((-1, Fraction(1, 3)), (0, 0), (0, Fraction(2, 3))),
)


def tstep(x: Fraction) -> Fraction:
    """Apply T on Z[1/3] by the parity of the reduced numerator."""
    return x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2


def in_basin(x: Fraction) -> bool:
    """Decide whether x reaches 0: run T up to the first integer."""
    while x.denominator > 1:
        x = tstep(x)
    return x == 0


def value(alpha: Map, u: Fraction) -> Fraction:
    """Evaluate a map at u."""
    return Fraction(3) ** alpha[0] * u + alpha[1]


def pattern(family: tuple[Map, ...], u: Fraction) -> int:
    """Return the bitmask of the indices whose image at u reaches 0."""
    return sum(1 << q for q, alpha in enumerate(family) if in_basin(value(alpha, u)))


def advance(state: State, bit: int) -> State:
    """Read one more low bit of the tail v = bit + 2v'."""
    masks: dict[Map, int] = {}
    for (p, c), mask in state:
        site = Fraction(3) ** p * bit + c
        form = (p + site.numerator % 2, tstep(site))
        masks[form] = masks.get(form, 0) | mask
    return frozenset(masks.items())


def normalize(state: State) -> State:
    """Compose on the right with the inverse of the least remaining map."""
    p0, c0 = min(form for form, _ in state)
    return frozenset(
        ((p - p0, c - Fraction(3) ** (p - p0) * c0), mask) for (p, c), mask in state
    )


def side_of(state: State) -> int | None:
    """Return the side holding index 0 if the state has exactly two classes."""
    if len(state) != 2:
        return None
    return next(mask for _, mask in state if mask & 1)


def begin(family: tuple[Map, ...]) -> State:
    """Return the state at the empty prefix."""
    return frozenset((alpha, 1 << q) for q, alpha in enumerate(family))


def splits_by_enumeration(family: tuple[Map, ...], depth: int) -> set[int]:
    """Return the splits that are the exact partition at a prefix of length <= depth."""
    level = {normalize(begin(family))}
    found: set[int] = set()
    for _ in range(depth + 1):
        found |= {side for state in level if (side := side_of(state)) is not None}
        # a state with two classes yields no new split
        level = {
            normalize(advance(state, bit))
            for state in level
            if len(state) > 2
            for bit in (0, 1)
        }
    return found


def first_prefixes(
    family: tuple[Map, ...], depth: int
) -> dict[int, tuple[int, int, State]]:
    """For each split seen by the given date, return a date, a residue and the state."""
    found: dict[int, tuple[int, int, State]] = {}
    level = [(0, begin(family))]
    for date in range(depth + 1):
        for r, state in level:
            side = side_of(state)
            if side is not None:
                found.setdefault(side, (date, r, state))
        level = [
            (r + (bit << date), advance(state, bit))
            for r, state in level
            if len(state) > 2
            for bit in (0, 1)
        ]
    return found


def separating_point(first: Map, second: Map) -> Fraction:
    """Return a point at which exactly one of two distinct maps reaches 0."""
    d = 1 + max(a + len(str(i.denominator)) * 3 for a, i in (first, second))
    d = max(d, 1)
    while True:
        # h_i = (I_i + 1)/3^(a_i) - (2/3)^D/2^(a_i), distinct for all large D
        h = [
            (i + 1) / Fraction(3) ** a - Fraction(2, 3) ** d / Fraction(2) ** a
            for a, i in (first, second)
        ]
        if h[0] != h[1]:
            return -min(h)
        d += 1


def check_basin(chk: Checker, depth: int) -> None:
    """Compare the backward tree of 0 with the closed form."""
    level = {Fraction(0)}
    same = True
    props = True
    for t in range(1, depth + 1):
        level = {2 * y for y in level} | {(2 * y - 1) / 3 for y in level}
        formula = {}
        for size in range(t + 1):
            for dates in combinations(range(t), size):
                x = -sum(
                    (Fraction(2**d, 3 ** (r + 1)) for r, d in enumerate(dates)),
                    Fraction(0),
                )
                formula[x] = dates
        same = same and set(formula) == level and len(formula) == 2**t
    for x, dates in formula.items():
        y, odd, date = x, [], 0
        while y != 0 and date <= depth:
            if y.numerator % 2:
                odd.append(date)
            y = tstep(y)
            date += 1
        props = props and tuple(odd) == dates and x.denominator == 3 ** len(dates)
        props = props and date == (dates[-1] + 1 if dates else 0) and in_basin(x)
    chk.check(
        f'elements reaching 0 in t steps are the closed forms for t <= {depth}', same
    )
    chk.check('odd dates, first visit to 0 and denominators are as stated', props)


def random_family(rng: random.Random, size: int, integral: bool) -> tuple[Map, ...]:
    """Return a seeded random list of distinct maps."""
    family: set[Map] = set()
    while len(family) < size:
        a = rng.choice((0, 0, 1, 1, 2, 3) if integral else (-2, -1, 0, 0, 1, 2))
        q = 1 if integral else rng.choice((1, 1, 3, 9))
        family.add((a, Fraction(rng.randint(-12, 16), q)))
    return tuple(sorted(family))


def check_prefix_to_point(
    chk: Checker, families: list[tuple[Map, ...]], depth: int
) -> None:
    """Construct a point for every split seen at a prefix."""
    ok = True
    seen = 0
    for family in families:
        full = (1 << len(family)) - 1
        for side, (date, r, state) in first_prefixes(family, depth).items():
            seen += 1
            first, second = (form for form, _ in state)
            u = r + 2**date * separating_point(first, second)
            ok = ok and pattern(family, u) in (side, full ^ side)
    chk.check(
        f'the constructed point cuts out each of the {seen} splits seen',
        ok and seen > 0,
    )


def check_equal_sets(chk: Checker, depth: int, grid: int) -> None:
    """The splits cut out by a grid are those found by enumeration."""
    points = [Fraction(k, 3**e) for e in range(5) for k in range(-grid, grid + 1)]
    for family in FIXED:
        full = (1 << len(family)) - 1
        masks = {pattern(family, u) for u in points} - {0, full}
        by_points = {mask if mask & 1 else full ^ mask for mask in masks}
        by_prefix = splits_by_enumeration(family, depth)
        total = 2 ** (len(family) - 1) - 1
        label = ', '.join(f'({a},{i})' for a, i in family)
        chk.check(
            f'{label}: {len(by_prefix)} of {total} splits, the same by points and prefixes',
            by_points == by_prefix,
        )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the basin criterion.').parse_args()
    chk = Checker()
    rng = random.Random(1466)
    count = 10 if args.quick else 40
    families = list(FIXED)
    families += [
        random_family(rng, rng.randint(3, 5), integral=True) for _ in range(count)
    ]
    families += [
        random_family(rng, rng.randint(3, 4), integral=False) for _ in range(count)
    ]
    check_basin(chk, 9 if args.quick else 12)
    check_prefix_to_point(chk, families, 8 if args.quick else 11)
    check_equal_sets(chk, 14, 300 if args.quick else 1000)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
