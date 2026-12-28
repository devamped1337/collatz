"""Check the finite bounds on binary displays in L15768.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence/main.py
from the repository root. Allow a minute for full mode, a few seconds
for --quick, which omits the universal continuation search. Only integer
arithmetic and the shared tools package are needed. The reduction to
these finite searches and all asymptotic claims require the proof.
"""

from __future__ import annotations

from itertools import accumulate, product
from math import isqrt

from tools import Checker, evidence_parser


def advance(x: int, n: int) -> tuple[int, int]:
    """Return the endpoint and odd count by individual steps."""
    count = 0
    for _ in range(n):
        if x % 2:
            x = 3 * x + 1
            count += 1
        x //= 2
    return x, count


def check_width(checker: Checker) -> None:
    """Test every possible restart after deleting the top nine bits."""
    restarts: dict[tuple[int, int], int] = {}
    for seed in range(512):
        x, odd = seed, 0
        for q in range(1016):
            key = x, odd
            restarts[key] = min(q, restarts.get(key, q))
            odd += x % 2
            x = (x + (2 * x + 1) * (x % 2)) // 2
    checker.check('distinct continuation pairs', len(restarts) == 5373)

    table = []
    for x in range(4096):
        z, count = advance(x, 12)
        table.append((z, count, 3**count))
    settled = [advance(x, 256) for x in range(4096)]
    checker.check(
        'short positive starts have settled by 256',
        all(z in {1, 2} for z, _ in settled[1:]),
    )
    tested = 0
    for (base, odd), q in restarts.items():
        if odd + 1015 - q <= 571:
            tested += 512
            continue
        multiplier = 3**odd
        for v in range(512):
            y, k, left = base + v * multiplier, odd, 1015 - q
            while left >= 12:
                if 0 < y < 4096 and left >= 256:
                    phase, added = settled[y]
                    k += added + (left - 256 + (phase == 1)) // 2
                    left = 0
                    break
                z, added, factor = table[y & 4095]
                y = z + factor * (y >> 12)
                k += added
                left -= 12
                if k + left <= 571:
                    break
            if k + left > 571 and k + advance(y, left)[1] > 571:
                raise ValueError((base, odd, q, v))
            tested += 1
    checker.check('all continuation upper bounds', tested == 2750976)


def check_gaps(checker: Checker) -> None:
    """Find common cuts by intersecting integer ranges of possible starts."""
    totals = [0] * 4
    survivors = []
    for k in range(2, 6):
        for gaps in product(range(10), *([range(1, 10)] * (k - 1)), range(1, 11)):
            positions = list(accumulate(gaps))
            n = positions.pop()
            middle = [i for i in positions if 9 <= i < n - 9]
            if not middle or middle[-1] - middle[0] < 9:
                continue
            totals[k - 2] += 1
            x = sum(1 << i for i in positions)
            cuts = (1 << (n + 1)) - 1
            for a in (243, 81, 27, 9, 3):
                width = a.bit_length() - 1
                row = (a * x % (1 << n)) >> width
                need = row.bit_count() - 5
                if need <= 0:
                    continue
                if need > width:
                    cuts = 0
                    break
                ones = []
                while row:
                    bit = row & -row
                    ones.append(width + bit.bit_length() - 1)
                    row -= bit
                allowed = 0
                for start, end in zip(ones, ones[need - 1 :], strict=False):
                    if end - start < width:
                        allowed |= (1 << (start + 1)) - (1 << (end - width + 1))
                cuts &= allowed
                if not cuts:
                    break
            if cuts:
                survivors.append(gaps)
    checker.check('outside three blocks by weight', totals == [1, 143, 7948, 222686])
    checker.check(
        'surviving gaps',
        survivors == [(9, 5, 1, 3, 10), (9, 4, 1, 2, 2, 10), (9, 4, 2, 1, 2, 10)],
    )
    seeds = [sum(1 << i for i in accumulate(g[1:-1], initial=0)) for g in survivors]
    checker.check('odd parts', seeds == [609, 689, 721])
    checker.check(
        'remaining counts', [advance(x, 1015)[1] for x in seeds] == [513, 512, 506]
    )


def check_examples(checker: Checker) -> None:
    """Test actual costs, the suffix multiplier margin, and the tagged paths."""
    n = 1024
    rows = [(3**j, (3**j).bit_length() - 1) for j in range(isqrt(n) + 1)]
    x = 689 << 9
    costs = [
        max(
            ((x * a % (1 << n)) & ~(2**w - 1) & ~((2**w - 1) << q)).bit_count()
            for a, w in rows
        )
        for q in range(n + 1)
    ]
    checker.check('exact cost with all 33 rows', min(costs) == 5)
    checker.check(
        'prefix attaining the count bound', advance(71 + (295 << 58), 1015)[1] == 571
    )
    checker.check('strict gain comparison', 10**580 < 3**580 << 1008)

    seen: set[int] = set()
    for h in range(4, 9):
        k = 1 << h
        x = (1 << k) + 1
        for _ in range(8 * k):
            if x in seen or x % 3 == 0 or x % 2 == 0:
                raise ValueError('invalid tagged departure')
            seen.add(x)
            t = (3 * x + 1) // 2
            x = next(y for y in range(t, t + 102, 3) if y % 2 and y % 17 == 3 + h % 8)
        if x in seen or x >= 1 << (10 * k):
            raise ValueError('exit of tagged path')
        seen.add(x)
    checker.check('disjoint tagged paths including exits', len(seen) == 3973)


def main() -> int:
    """Run the selected tests."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if not args.quick:
        check_width(checker)
    check_gaps(checker)
    check_examples(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
