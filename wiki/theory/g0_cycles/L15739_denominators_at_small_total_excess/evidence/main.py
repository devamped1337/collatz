"""Check the finite logarithm certificate and examples of the integral kernels.

Run uv run --no-sync python wiki/theory/g0_cycles/L15739_denominators_at_small_total_excess/evidence/main.py
from the repository root. Both modes use integer and rational operations
and the repository's SymPy. Set CC to choose a C11 compiler. Allow
a minute. Quick mode shortens the floor sweep and kernel sample and
does not certify the final envelope bounds. The infinite argument
and the modular differential identity are on paper.
"""

from __future__ import annotations

import os
import shlex
import subprocess
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

from sympy import ZZ, Matrix
from sympy.matrices.normalforms import invariant_factors, smith_normal_decomp

from tools import Checker, evidence_parser

FIRST = 85_000
LAST = 200_000
D = FIRST + 1
H = LAST - FIRST + 1
STOP = 80_000_000
UNIT = 10**20


def weights() -> list[int]:
    """Compute the ramp times the Möbius function, scaled by H."""
    mu = [1] * (LAST + 1)
    for d in range(2, LAST + 1):
        if all(d % j for j in range(2, isqrt(d) + 1)):
            for i in range(d, LAST + 1, d):
                mu[i] *= -1
            for i in range(d * d, LAST + 1, d * d):
                mu[i] = 0
    return [0] + [min(H, LAST + 1 - d) * mu[d] for d in range(1, LAST + 1)]


def log_lower(x: int, y: int) -> int:
    """Lower bound in units of 10^(-20) on the reduced interval."""
    if not y <= x <= 2 * y:
        raise ValueError('invalid log input')
    t = (x - y) * UNIT // (x + y)
    square = t * t // UNIT
    power = t
    total = 0
    for j in range(1, 45, 2):
        total += 2 * power // j
        power = power * square // UNIT
    return total


def slopes(checker: Checker, w: list[int]) -> None:
    """Enclose the compensator and the log-factorial slope."""
    two = log_lower(2, 1)
    checker.check(
        'series tail and log two', 3 * UNIT < 3**45 and two > 693147 * (UNIT // 10**6)
    )

    def log_integer(n: int) -> int:
        k = n.bit_length() - 1
        return k * two + log_lower(n, 1 << k)

    ld = log_integer(D)
    c = slope = 0
    for d in range(1, LAST + 1):
        if w[d]:
            c += w[d] * UNIT // d
            slope += w[d] * (ld - log_integer(d)) // d
    scale = H * UNIT
    checker.check(
        'compensator',
        2200 * scale < 1000 * D * c < 1000 * D * (c + LAST) < 2201 * scale,
    )
    error = LAST + 9000 * sum(map(abs, w))
    checker.check(
        'factorial slope',
        999968 * scale < 10**6 * (slope - error) < 10**6 * (slope + error) < 999969 * scale,
    )


def envelopes(checker: Checker, w: list[int], quick: bool) -> None:
    """Charge both running maxima at the left endpoints of the blocks."""
    stop = D + 15_000 if quick else STOP
    pos, neg = sum(max(0, v) for v in w), sum(max(0, -v) for v in w)
    checker.check('weight totals', (pos, neg) == (4981589828, 4981076906))
    checker.check(
        'integer ranges',
        2 * isqrt(STOP) * H < 2**31 and 6 * STOP * (pos + neg) < 2**63,
    )
    with TemporaryDirectory() as directory:
        source = Path(__file__).resolve().parent / 'util' / 'ramp.c'
        exe = Path(directory) / 'ramp'
        compiler = shlex.split(os.environ.get('CC', 'cc'))
        command = [*compiler, '-O3', '-std=c11', str(source), '-o', str(exe)]
        subprocess.run(command, check=True)  # noqa: S603 -- compile bundled code
        result = subprocess.run(  # noqa: S603 -- run the temporary binary
            [str(exe)],
            input=' '.join(map(str, [stop, *w[1:]])),
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        )
    rows = result.stdout.splitlines()
    scale = 5000 * H
    cap = 5000 * max(pos, neg) + 4 * scale
    high = [0, 0]
    loss = [0, 0]
    for start, line in zip(range(D, stop, 1000), rows, strict=True):
        end, low, top = map(int, line.split())
        if end != min(start + 999, stop - 1) or low > top:
            raise ValueError(f'invalid bounds at {start}')
        if start in (D, D + 14_000, D + 250_000, D + 79_914_000):
            direct = sum(w[d] * (end // d) for d in range(1, LAST + 1))
            value = 5 * (direct - H) - 11 * H * (end // D)
            checker.check(f'block at {start}', low <= value <= top)
        for i, v in enumerate((top, -low)):
            height = 1000 * v + 5 * H * (end // D)
            if height > high[i]:
                loss[i] += ((height - high[i]) * UNIT + start - 1) // start
                high[i] = height
    checker.check('terminal majorant', max(high) <= cap)
    if quick:
        return
    for i, bound in enumerate((1455, 1670)):
        loss[i] += ((cap - high[i]) * UNIT + STOP - 1) // STOP
        checker.check(f'envelope {i}', loss[i] * 10**6 < bound * scale * UNIT)


def integrals(checker: Checker) -> None:
    """Certify pole contents, the real maximum and the substituted value."""
    for q, r in ((2, 3), (3, 1), (5, 1), (7, 1)):
        content = sum(
            count * sum(root % q**k == 0 for k in range(1, r + 1))
            for root, count in ((35, 26), (30, 14), (40, 14), (28, 14), (42, 14))
        )
        checker.check(f'content at {q}', content + 10 * (q == 2) >= 27 * (r + (70 % q == 0)))

    cells = [(0, 49, 1)]
    leaves = 0
    while cells:
        l, h, d = cells.pop()
        num = h**13 * (max(abs(l - 25 * d), abs(h - 25 * d)) * (49 * d - l)) ** 14
        den = (1225 * d - h) ** 27 * d**14
        if num**50 * 2**5239 < den**50:
            leaves += 1
        elif d >= 2**16:
            raise ValueError(f'unresolved cell {l}, {h}, {d}')
        else:
            cells.extend(((2 * l, l + h, 2 * d), (l + h, 2 * h, 2 * d)))
    checker.check('real interval cover', leaves == 551)
    t = 1225 * Q(12591, 7409) ** 2
    z = 1225 - t
    value = t**13 * ((t - 25) * (t - 49)) ** 14 / abs(z) ** 27
    checker.check('residue series', value**50 < 2**9059)


def deletion(checker: Checker) -> None:
    """Integrate the lower prime envelope over all profitable open cells."""
    points = {Q(1, 200), Q(1)}
    for k in (26, 14, 27):
        points.update(Q(k, 27 * i) for i in range(1, 200 * k // 27 + 1))
    cuts = sorted(points)
    savings = []
    for l, h in zip(cuts[:-1], cuts[1:], strict=True):
        v = 2 / (27 * (l + h))
        if (26 * v // 1) % 2 and (13 * v // 1) + (14 * v // 1) == 27 * v // 1:
            gain = (9983 * h - 10017 * l) / 10000
            if gain > 0:
                savings.append(gain)
    cost = Q(28 * 10017, 27 * 10000) - sum(savings)
    checker.check('prime cost', len(savings) == 38 and cost < Q(990629, 10**6))
    clear = Q(17998, 10000)
    checker.check('clearing rate', Q(99065, 10**5) / Q(693147, 10**6) + Q(10, 27) < clear)
    beta = Q(409, 100)
    checker.check('separation', Q(9059, 50) + 27 * clear < beta * (Q(5239, 50) - 27 * clear))
    checker.check(
        'transfer exponents', 2 * beta < 12 and (beta - 1) / (beta + 1) == Q(309, 509)
    )


def row(d: int, sign: int, top: int) -> list[int]:
    """Evaluate the slots 1 and X at successive powers of V, scaled by d^top."""
    return [s * d ** (top - j) for j in range(top + 1) for s in (1, sign)]


def kernels(checker: Checker, limit: int) -> None:
    """Lift two-slot relations in the algebra with X=(1,-1) and V=(1/a,1/b)."""
    count = 0
    for a, b in combinations(range(2, limit + 1), 2):
        for n in range(2, 5):
            columns = Matrix([row(a, 1, n), row(b, -1, n)])
            _, _, right = smith_normal_decomp(columns, domain=ZZ)
            basis = right[:, 2:]
            zero = Matrix.zeros(2, basis.cols)
            lifts = basis.col_join(zero).row_join(zero.col_join(basis))
            target = Matrix([row(a, 1, n + 1), row(b, -1, n + 1)])
            if not (target * lifts).is_zero_matrix:
                raise ValueError(f'nonzero shift at {a=}, {b=}, {n=}')
            factors = invariant_factors(lifts, domain=ZZ)
            if tuple(abs(x) for x in factors if x) != (1,) * (2 * n + 2):
                raise ValueError(f'incomplete integral kernel at {a=}, {b=}, {n=}')
            count += 1
    checker.check(
        f'full shifted kernels in {count} examples',
        count == 3 * (limit - 1) * (limit - 2) // 2,
    )


def main() -> int:
    """Run the certificate and the examples."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if args.quick:
        print('Quick mode stops at 100000 and tests denominators through four.')
    w = weights()
    slopes(checker, w)
    envelopes(checker, w, args.quick)
    integrals(checker)
    deletion(checker)
    kernels(checker, 4 if args.quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
