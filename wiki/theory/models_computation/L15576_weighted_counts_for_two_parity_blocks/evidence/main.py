"""Certify four bounds for the paired parity blocks in L15576.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/main.py

Both modes use Clang, 128-bit integers, tools and rational arithmetic.
Full mode recomputes all four trees. Quick mode checks the scalar
inequalities on the stated bounds and reduces the direct examples.
The separation theorem and the induction on the trees are on paper.
"""

from __future__ import annotations

import subprocess
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

# Rank, upper bound in units of 2^-50, deadline in thousandths,
# exponent in millionths.
ROWS = (
    (862, 604465637581572, 1430, 262768),
    (919, 614911151261495, 1400, 262996),
    (992, 631332330746049, 1363, 264721),
    (1102, 661690351251953, 1311, 269441),
)


def run_trees() -> list[tuple[int, int, int]]:
    """Bound the four fixed trees by directed integer arithmetic."""
    source = Path(__file__).resolve().parent / 'util' / 'binary.c'
    with TemporaryDirectory() as tmp:
        program = Path(tmp) / 'binary'
        subprocess.run(  # noqa: S603
            [  # noqa: S607
                'clang',
                '-std=c11',
                '-O3',
                '-Wall',
                '-Wextra',
                '-Werror',
                '-ftrapv',
                '-fsanitize=undefined',
                '-fno-sanitize-recover=all',
                str(source),
                '-o',
                str(program),
            ],
            cwd=tmp,
            check=True,
        )
        result = subprocess.run(  # noqa: S603
            [str(program)], cwd=tmp, text=True, stdout=subprocess.PIPE, check=True
        )
    rows = []
    for line in result.stdout.splitlines():
        r, bound, count = map(int, line.split())
        rows.append((r, bound, count))
    return rows


def log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose the natural logarithm by the atanh series through degree 81."""
    if not 1 <= x <= 3:
        raise ValueError('argument outside [1,3]')
    z = (x - 1) / (x + 1)
    low = sum((2 * z**j / j for j in range(1, 82, 2)), Fraction())
    return low, low + 2 * z**83 / (83 * (1 - z * z))


def check_exponents(checker: Checker) -> None:
    """Use the lower bound for the height in both upper estimates."""
    low2, high2 = log_bounds(Fraction(2))
    _, high3 = log_bounds(Fraction(3))
    ell = 2 * high3 / (3 * low2)
    for r, top, deadline, exponent in ROWS:
        gap = 2 - (1 - Fraction(r, 2000)) * ell
        saving = log_bounds(Fraction(2**50, top))[0] / high2
        checker.check(f'length at rank {r}', deadline * gap > 2000)
        checker.check(f'count at rank {r}', (2 - saving) * 10**6 < 3 * gap * exponent)
    lam = Fraction(105664167, 10**8)
    d = 70 / (27 * lam) + 1 + 1 / (lam + lam**2 + lam**3)
    checker.check('comparison with L15363(b)', d / (d - 1) > Fraction(1363, 1000))
    checker.check('reciprocal covering dimension', 262768 * 10**6 < 208089 * 1262768)


def block(digits: tuple[int, ...]) -> int:
    """Read a signed chunk as the numerator with powers of nine and eight."""
    value = 0
    for i, d in enumerate(digits):
        value = 9 * value + d * 8**i
    return value


def check_coding(checker: Checker, length: int) -> None:
    """Compare all odd-to-odd coded residues directly, including negative offsets."""
    scale = 8**length
    words = list(product((0, 1), repeat=length))
    for c in (-9, -1, 1, 3, 7):
        offsets = set()
        for word in words:
            m = c * pow(9, -length, scale) * block(word) % scale
            offsets.add(m)
            x = 2 * m - 7 * c
            bits = []
            for _ in range(3 * length):
                bits.append(x % 2)
                x = (3 * x + c) // 2 if x % 2 else x // 2
            expected = [b for d in word for b in (1, d, 1 - d)]
            if bits != expected or x % 2 != 1:
                raise ValueError((c, word, bits, x))
        checker.check(
            f'odd terminal and distinct residues for c={c}', len(offsets) == len(words)
        )
    multiplicities = Counter(block(a) - block(b) for a in words for b in words)
    weighted = Counter()
    for digits in product((-1, 0, 1), repeat=length):
        weighted[block(digits)] += 2 ** digits.count(0)
    checker.check('exact difference weights', weighted == multiplicities)


def main() -> int:
    """Check the finite parts of the proof."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_coding(checker, 4 if args.quick else 7)
    check_exponents(checker)
    if args.quick:
        print('Quick mode omits the four recursive bounds.')
    else:
        rows = run_trees()
        checker.check('rank list', [t[0] for t in rows] == [t[0] for t in ROWS])
        for (r, bound, count), (rank, top, _, _) in zip(rows, ROWS, strict=True):
            checker.check(
                f'{count} calls at rank {r}',
                r == rank and 0 < bound <= top and count > 0,
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
