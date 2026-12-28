"""Check first contractions, exact ties and inverse prefix counts.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence/main.py
Use --quick to restrict the windows and keep one inverse example.
Both modes use exact integer arithmetic and run in a few seconds
or less. No limit or density is inferred.
"""

from __future__ import annotations

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def first_visit(y: int, target: set[int], ordinary: bool) -> tuple[int, int] | None:
    """Run the chosen map to a first visit or a repeated site."""
    seen = set()
    count = 0
    for t in range(2048):
        if y in target:
            return t, count
        if y in seen:
            return None
        seen.add(y)
        if y % 2:
            count += 1
            y = 3 * y + 1
            if ordinary:
                continue
        y //= 2
    raise ArithmeticError('unresolved orbit')


def contraction(y: int, length: int) -> tuple[int, int, int, int]:
    """Return the first contraction date, count, word and site."""
    k = word = 0
    for t in range(512):
        if 1 << t >= 3**k << length:
            return t, k, word, y
        odd = y % 2
        word = 2 * word + odd
        k += odd
        y = (3 * y + 1 if odd else y) // 2
    raise ArithmeticError('unresolved first contraction')


def winners(times: dict[int, int]) -> set[int]:
    """Keep every minimizer among finite times."""
    best = min(times.values(), default=None)
    return {y for y, t in times.items() if t == best}


def check_windows(check: Checker, quick: bool) -> None:
    """Check all prefixes and both clocks for overlapping windows of length 32."""
    length = 5
    width = 1 << length
    height = 4
    offsets = [512, 737, 767, 768, 1023] if quick else range(512, 1024)
    ties = differences = misses = 0
    for x in offsets:
        starts = range(x, x + width)
        multiple = (x + width - 1) // width * width
        cuts = {y: contraction(y, length) for y in starts}
        check.check(
            'zero offset date', cuts[multiple] == (length, 0, 0, multiple // width)
        )
        counts = Counter(t for t, *_ in cuts.values())
        check.check('word and endpoint injective', len(set(cuts.values())) == width)
        for t, k, _, v in cuts.values():
            q = t - length
            check.check('odd count at cut', 3**k <= 1 << q < 3 ** (k + 1))
            check.check(
                'affine correction', 0 <= 3 * ((v << t) - x * 3**k) <= (3 + k) << t
            )
            check.check('date multiplicity', 3 * counts[t] <= (6 + k) * comb(t, k))

            # Enclose the actual site at two different block origins.
            for q0 in (0, 2 * (q // 2)):
                k0 = 0
                while 3 ** (k0 + 1) <= 1 << q0:
                    k0 += 1
                base = (x * 3**k0) >> (length + q0)
                centered = (base * 3 ** (k - k0)) >> (q - q0)
                check.check('block shift', 0 <= v - centered <= height**6)

        for target in ({1}, {5, 13}, {9}):
            shortcut = {}
            ordinary = {}
            for y in starts:
                d, k, _, v = cuts[y]
                visit = first_visit(y, target, False)
                suffix = first_visit(v, target, False)
                plain = first_visit(y, target, True)
                if visit is None:
                    check.check('miss', suffix is None and plain is None)
                    continue
                t, j = visit
                check.check('first hit from cut', suffix == (t - d, j - k))
                check.check('ordinary clock', plain == (t + j, j))
                shortcut[y] = t
                if plain is not None:
                    ordinary[y] = plain[0]

            fast, slow = winners(shortcut), winners(ordinary)
            if x == 737 and target == {5, 13}:
                check.check(
                    'finite date tie', fast == {738, 739, 768} and slow == {768}
                )
            ties += len(fast) > 1
            differences += fast != slow
            misses += not fast
    print(
        'Windows, shortcut ties, unequal winning sets, all miss',
        len(offsets),
        ties,
        differences,
        misses,
    )


def check_inverse(check: Checker, height: int, q: int) -> None:
    """Enumerate two choices at every inverse step and trace every start forward."""
    a = k = 0
    while 3**a < height**4:
        a += 1
    while 3 ** (k + 1) <= 1 << q:
        k += 1
    count = k + a
    date = 7 * count + 3
    length = date - q
    width = 1 << length
    x = (width << height) + width // 4 + 17
    power = 3**count
    middle = (x + width // 2) * power
    v = middle >> date
    while v % 6 not in (1, 5):
        v += 1
    check.check('center', abs((v << date) - middle) <= 4 << date)
    centered = (power * (x >> length)) >> q
    check.check('polynomial shift', abs(v - centered) <= height**6)
    suffix = first_visit(v, {1}, False)
    if suffix is None:
        raise ArithmeticError('inverse test target was missed')

    level = [(v, 0)]
    for _ in range(count):
        predecessors = []
        for u, used in level:
            for gap in range(2, date // count + 1):
                multiple = u << gap
                if multiple % 9 in (4, 7):
                    predecessors.append(((multiple - 1) // 3, used + gap))
        check.check('two continuations per node', len(predecessors) == 2 * len(level))
        level = predecessors

    starts = {u << (date - used) for u, used in level}
    check.check('distinct starts', len(starts) == 1 << count)
    for y in starts:
        check.check('window', x <= y < x + width)
        check.check(
            'inverse allowance', 0 <= 3 * ((v << date) - power * y) <= count << date
        )
        u = y
        j = 0
        for t in range(date):
            check.check(
                'strict site and contraction',
                u > v and 3 ** (count - j) < 1 << (date - t),
            )
            j += u % 2
            u = (3 * u + 1 if u % 2 else u) // 2
        check.check('common site and count', (u, j) == (v, count))
        check.check(
            'first visit shared',
            first_visit(y, {1}, False) == (date + suffix[0], count + suffix[1]),
        )
    print(
        'Residual height, window exponent, site, distinct starts, hit',
        height,
        length,
        v,
        len(starts),
        date + suffix[0],
    )


def main() -> int:
    """Test the finite prefix comparisons and the change of clock."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check_windows(check, args.quick)
    check_inverse(check, 4, 4)
    if not args.quick:
        check_inverse(check, 8, 6)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
