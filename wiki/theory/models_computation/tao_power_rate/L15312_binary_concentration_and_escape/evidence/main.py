"""Test the common root and every neighbor in two finite examples for L15312.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15312_binary_concentration_and_escape/evidence/main.py
Both modes take a few seconds using Python integers and the repository checker.
Use n=4,6 and all shifts from -2^n to 2^n. Check the adjusted and actual
counts, the common first hit, and the left exclusion. This tests the finite
identities only. No escape or boundary estimate is inferred from the samples.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def advance(x: int, t: int) -> tuple[int, int]:
    """Return the signed image and odd count after t steps."""
    count = 0
    for _ in range(t):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def main() -> int:
    """Replay two small trees with the same free integer throughout each tree."""
    evidence_parser(__doc__ or 'Check lifts in L15312.').parse_args()
    check = Checker()
    # n, root, marked sites with both clocks, v, merger time after the
    # h+n initial steps, and time from that merger to the first hit of one.
    cases = [
        (4, 5, {7: (4, 7), 9: (5, 9), 15: (4, 8)}, 19**160 + 9, 672, 3013),
        (6, 11, {39: (7, 13), 57: (6, 12), 59: (6, 12)}, 19**240 + 1, 1268, 3630),
    ]
    for n, r, marks, v, p, tail in cases:
        # Recover the marks without using the lifted paths.
        found = {}
        for x in range(1, 2**n, 2):
            y = x
            h = 0
            for i in range(1, 6 * n + 1):
                y = 3 * y + 1
                while y % 2 == 0:
                    y //= 2
                    h += 1
                if y == r and i >= n:
                    found[x] = (i, h)
        check.check(f'n={n} odd depths and durations', found == marks)

        g = 7 * n
        target = r + 2**n * 3**g * v
        lifts = {x: x + 2**h * (target - r) // 3**i for x, (i, h) in marks.items()}
        if n == 4:
            check.check('different clocks break spacing', lifts[9] - lifts[7] != 2)
        else:
            check.check('equal clocks preserve spacing', lifts[59] - lifts[57] == 2)
        centers = set(lifts.values())
        adjusted = set()
        missing = comparisons = 0
        for x, (i, h) in marks.items():
            z = lifts[x]
            check.check(
                f'{x} lifted arrival',
                (z - x) % 6**n == 0 and advance(z, h) == (target, i),
            )
            early = [advance(z, k)[0] for k in range(h)]
            protected = {y for y in early if y % 2}
            check.check(
                f'{x} protected sites', len(protected) == i and min(protected) > 2
            )

            t = h + n
            actual = set()
            for d in range(-(2**n), 2**n + 1):
                comparisons += 1
                c, j = advance(x + d, t)
                a = g - i + j
                w, count = advance(z + d, t)
                if (w, count) != (3**a * v + c, j) or min(z + d, w) <= 0:
                    check.check(f'{x} shift {d} initial steps', False)
                end, extra = advance(w, p)
                adjusted.add((end, a + extra))
                actual.add((end, count + extra))

                # Walk until the predicted first hit, checking every date.
                y = z + d
                outside = d < 0 and y % 2 == 1 and y not in centers
                missing += int(outside)
                for _ in range(t + p + tail):
                    if y == 1 or (outside and y in protected):
                        check.check(f'{x} shift {d} premature visit', False)
                        break
                    y = (3 * y + 1) // 2 if y % 2 else y // 2
                if y != 1:
                    check.check(f'{x} shift {d} final site', False)
            check.check(f'{x} one site and actual count', len(actual) == 1)
        check.check(f'n={n} one adjusted pair', len(adjusted) == 1)
        check.check(f'n={n} full intervals', comparisons == (99 if n == 4 else 387))
        check.check(f'n={n} missing odd neighbors', missing == (24 if n == 4 else 95))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
