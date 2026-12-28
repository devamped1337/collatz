"""Check the small shifts and examples of L15353.

Run uv run --no-sync python wiki/theory/g2_divergence/L15353_odd_return_score_gap/evidence/main.py
from the repository root. Both modes use integers and tools, take under
a CPU second, and cover the finite closure, 64 members of each family, the
transfer equality, and the failure with adjacent twos. The proof gives
the cutoff and the universal comparisons.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def check_offsets(checker: Checker) -> None:
    """Recover the allowable offsets by solving for forward successors."""
    # A seed at shift six can have an arbitrary successor outside the table.
    live = {(0, 0, 0), (1, 0, 0), (2, 0, 0)}
    live.update((1, 6, e) for e in range(1, 319, 2))
    candidates = {
        (gap, shift, offset)
        for gap, bound in ((1, 5), (2, 7))
        for shift in range(1, 7)
        for offset in range(1, (bound << shift) - 1, 2)
    }
    while True:
        added: set[tuple[int, int, int]] = set()
        for gap, shift, offset in candidates - live:
            # 3e - 2^h + 1 = 2^f e'. A zero numerator means a meeting.
            numerator = 3 * offset - (1 << shift) + 1
            if numerator == 0 and shift % 2 == 0:
                added.add((gap, shift, offset))
            if numerator <= 0 or numerator % 2:
                continue
            rival = (numerator & -numerator).bit_length() - 1
            suffix = shift + gap - rival
            after = numerator >> rival
            if (1, suffix, after) in live or (gap == 1 and (2, suffix, after) in live):
                added.add((gap, shift, offset))
        if not added:
            break
        live.update(added)

    checker.check('closure size', len(live) == 343)
    small = {(a, h, e) for a, h, e in live if 1 <= h <= 3}
    checker.check(
        'complete table through shift three',
        small
        == {
            (1, 1, 1),
            (2, 1, 1),
            (1, 2, 1),
            (2, 2, 1),
            (1, 3, 5),
            (2, 3, 5),
            (2, 3, 9),
        },
    )


def score_square(x: int) -> int:
    """Evaluate the squared unit score."""
    if x % 6 not in (1, 5) or x < 1:
        raise ValueError(x)
    if x == 1:
        return 0
    if x % 3 == 2:
        return (8 * x) ** 2
    if x % 4 == 3:
        return (12 * x) ** 2
    power = (x - 1) & (1 - x)
    return 3 ** (power.bit_length() + 1) * ((x - 1) // power) ** 2


def path(x: int, steps: int) -> tuple[list[int], list[int]]:
    """Return all odd sites and the actual halving counts."""
    sites = [x]
    gaps = []
    for _ in range(steps):
        top = 3 * x + 1
        power = top & -top
        x = top // power
        sites.append(x)
        gaps.append(power.bit_length() - 1)
    return sites, gaps


def check_examples(checker: Checker) -> None:
    """Compare the paths, first meeting times, and scores directly."""
    for k in range(64):
        for second in (False, True):
            prefix = [2] if second else []
            x = 377 + 384 * k if second else 91 + 96 * k
            y = 8 * x + (9 if second else 5)
            left, a = path(x, 3 + len(prefix))
            right, b = path(y, 3 + len(prefix))
            hits = [i for i, z in enumerate(left) if right[i] == z]
            low = 8 * x if second else 12 * x
            high = 27 * (x + 1) // 2 if second else 18 * x + 9
            checker.check(
                f'first meeting and scores at {x}',
                a == [*prefix, 1, 2, 1]
                and b == [*prefix, 3, 1, 3]
                and hits == [len(a)]
                and score_square(x) == low**2
                and score_square(y) == high**2,
            )

    sites, _ = path(25, 1)
    checker.check(
        'transfer equality',
        sites[1] == 19
        and 4 * 27**2 * 3 * score_square(sites[1]) == 9 * 152**2 * score_square(25),
    )
    left, a = path(27307, 10)
    right, _ = path(218497, 10)
    checker.check(
        'adjacent twos allow a lower score',
        a == [1, 2, 2, 2, 2, 2, 2, 1, 2, 1]
        and left[-1] == right[-1] == 12305
        and score_square(right[0]) < score_square(left[0]),
    )


def main() -> int:
    """Run the full finite check in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_offsets(checker)
    check_examples(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
