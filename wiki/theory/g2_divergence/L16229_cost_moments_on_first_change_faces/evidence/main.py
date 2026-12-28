"""Check face moments and the first unread digit of binary followers.

Run uv run --no-sync python wiki/theory/g2_divergence/L16229_cost_moments_on_first_change_faces/evidence/main.py
from the repository root. Allow several minutes with four threads and
c++ supporting C++17 and unsigned 128-bit integers. Cost comparisons
use exact Python integers. The --quick run stops the costs at 13 bits.
Neither mode certifies a bound at unbounded lengths.
"""

from __future__ import annotations

import subprocess
from bisect import bisect_left
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser


def sums(bits: list[int], modulus: int) -> list[int]:
    """All subset sums, reduced before sorting."""
    result = [0]
    for b in bits:
        result += [(x + b) % modulus for x in result]
    return result


def histogram(k: int) -> list[int]:
    """Count the first unread digits on mixed words, using two lists."""
    width = 8**k
    modulus = 8 * width
    bits = [8**i * pow(9, -1 - i, modulus) % modulus for i in range(k)]
    left = sums(bits[: k // 2], modulus)
    right = sorted(sums(bits[k // 2 :], modulus))
    doubled = right + [x + modulus for x in right]
    counts = [0] * 8
    for x in left:
        start = -x % modulus
        low = bisect_left(doubled, start)
        for j in range(8):
            high = bisect_left(doubled, start + (j + 1) * width)
            counts[-j % 8] += high - low
            low = high
    counts[0] -= 1
    counts[1] -= 1
    return counts


def direct(k: int, word: int, n: int) -> tuple[int, int]:
    """Inverse formula followed by ordinary integer iteration."""
    modulus = 8**k
    x = sum(8**i * pow(9, -1 - i, modulus) for i in range(k) if word >> i & 1)
    x %= modulus
    for _ in range(k):
        x += x // 8
    cost = forbidden = 0
    for _ in range(k, n):
        d = x % 8
        cost += d * (d - 1)
        forbidden += int(d > 1)
        x += x // 8
    return cost, forbidden


def faces(k: int, costs: list[int]) -> dict[tuple[int, int], list[int]]:
    """The first bit is read at the low end."""
    entries = [0, *costs, 0]
    return {
        (b, j): entries[(1 << j) - b :: 1 << (j + 1)]
        for b in (0, 1)
        for j in range(1, k)
    }


def ratio(costs: list[int], p: int) -> Fraction:
    """Sharp comparison with the centered moment of order 2p."""
    n, total = len(costs), sum(costs)
    if not total:
        return Fraction(1)
    if n == 1:
        return Fraction(0)
    loss = sum((n * x - total) ** (2 * p) for x in costs)
    scale = (n - 1) ** (2 * p - 1)
    return Fraction(loss * scale, total ** (2 * p) * (scale + 1))


def margin(costs: list[int]) -> Fraction:
    """Walsh margin on a whole face."""
    v = costs.copy()
    step = 1
    while step < len(v):
        for i in range(0, len(v), 2 * step):
            for j in range(i, i + step):
                a, b = v[j], v[j + step]
                v[j], v[j + step] = a + b, a - b
        step *= 2
    return Fraction(v[0] - sum(map(abs, v[1:])), len(v))


def examples(checker: Checker) -> None:
    """The digit histogram, the lattice example, and two comparisons."""
    checker.check(
        'First unread digit at 24',
        histogram(24)
        == [
            2104271,
            2107458,
            2104271,
            2097266,
            2090019,
            2086644,
            2090019,
            2097266,
        ],
    )
    checker.check(
        'Even costs', [direct(8, w, 9)[0] for w in range(32, 256, 64)] == [30, 6, 30, 6]
    )
    for k, t, expected in ((4, 3, 88), (7, 37, 17440)):
        table = [direct(k, w, k + t) for w in range(1, 2**k - 1)]
        total = sum((1 + 3 * t - 4 * h) ** 2 for _, h in table)
        costs = faces(k, [c for c, _ in table])
        passes = all(ratio(v, 1) < 1 for v in costs.values())
        checker.check(
            f'Two tests at {k}',
            total == expected and (total < (1 + 3 * t) ** 2) != passes,
        )
        if k == 4:
            checker.check('Small face', costs[0, 1] == [74, 96, 14, 28])
            checker.check(
                'Forbidden counts',
                [sum(h == j for _, h in table) for j in range(4)] == [0, 1, 4, 9],
            )


def run(checker: Checker, binary: Path, k: int) -> None:
    """One exact table, grouped first by horizon and then by face."""
    result = subprocess.run(  # noqa: S603 -- bundled verifier
        [str(binary), str(k)],
        check=True,
        capture_output=True,
        text=True,
    )
    end = 2 ** (k - 1)
    horizons = {256, 512, 1024, end // 2, end * 11 // 20, end * 3 // 5, end}
    for line in result.stdout.splitlines():
        size, n, *costs = map(int, line.split())
        horizons.remove(n)
        table = faces(k, costs)
        checker.check(
            f'{k} bits at {n}',
            size == k
            and len(costs) == 2**k - 2
            and all(
                len(values) == 2 ** (k - j - 1) for (_, j), values in table.items()
            ),
        )
        if n in (256, end):
            for w in (
                1,
                2,
                7,
                len(costs) // 7,
                len(costs) // 3,
                len(costs) - 10,
                len(costs),
            ):
                checker.check(
                    f'Direct iteration {w}', costs[w - 1] == direct(k, w, n)[0]
                )
        worst, where = max((ratio(v, 1), pos) for pos, v in table.items())
        if n == end:
            checker.check('Variance at full horizon', worst <= Fraction(5, 8))
            last = {
                17: Fraction(1889294381753059393, 3528971198648028225),
                18: Fraction(1943397992470688984385, 3614628107273961499969),
            }
            if k in last:
                checker.check(
                    'Exact maximum at 10', worst == last[k] and where == (1, 1)
                )
        if n == end // 2:
            checker.check('Variance at half horizon', worst > 1)
        if n == 256:
            checker.check(
                'Walsh signs',
                all((margin(v) > 0) == (len(v) < 512) for v in table.values()),
            )
            sample = {
                11: (Fraction(-44487, 64), 2696),
                12: (Fraction(-148857, 64), 2696),
                13: (Fraction(-2410359, 512), 2616),
            }
            if k in sample:
                checker.check(
                    'Walsh and minimum',
                    (min(map(margin, table.values())), min(costs)) == sample[k],
                )
        earlier = {32768: 106501314, 36044: 97486499, 39321: 89217383}
        if k == 17 and n in earlier:
            checker.check(f'At {n}', round(worst * 10**8) == earlier[n])
        short = {
            (16, 256): (72921575, 969921),
            (17, 512): (71441181, 467491),
            (18, 512): (142407900, 927639),
        }
        if (k, n) in short:
            fourth = max(ratio(v, 2) for v in table.values())
            checker.check(
                'Short horizon',
                (round(worst * 10**6), round(fourth * 10**6)) == short[k, n]
                and fourth < 1,
            )
    checker.check('All horizons', not horizons)


def main() -> int:
    """Recompute the full table or a short prefix."""
    args = evidence_parser(__doc__ or 'Check face costs.').parse_args()
    checker = Checker()
    examples(checker)
    source = Path(__file__).resolve().parent / 'util' / 'faces.cpp'
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'faces'
        command = [
            'c++',
            '-std=c++17',
            '-pthread',
            '-O3',
            str(source),
            '-o',
            str(binary),
        ]
        subprocess.run(command, check=True)  # noqa: S603 -- compile bundled verifier
        for k in range(11, 14 if args.quick else 19):
            run(checker, binary, k)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
