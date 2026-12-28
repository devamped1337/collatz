"""Check L15574 on small words and groups, and verify the scalar bounds.

Run uv run --no-sync python wiki/theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/main.py
from the repository root. Quick mode checks the small examples
and the scalar parameters. A full run also uses Clang, 128-bit
integers and the table in assets. Allow 1 GiB and a few minutes.
The terminal fourth moment has its own replay in L15362.
"""

from __future__ import annotations

import subprocess
from collections import Counter
from fractions import Fraction
from functools import cache as memoize
from itertools import product
from math import isqrt, prod
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser, log2_enclosure

SHAPES = (
    ((1,), (2, 2, 3)),
    ((1,), (2, 2)),
    ((2, 2), (2, 2)),
    ((2, 2, 2), (2, 2)),
    ((2, 2, 2), (1,)),
)
WEIGHTS = (28, 24, 1, 20, 16, 64)


def check_cuts(checker: Checker) -> None:
    """Reconstruct the exponents of the individual box sums in (6)."""
    n = 244 - 56
    for rank, a, b, t in ((80, 50, 40, 2), (80 - 56, 16, 16, 3)):
        checker.check(
            f'two cuts at rank {rank}',
            0 < a < rank
            and 0 < b < rank
            and n - a - b >= rank
            and rank == t * (rank - b)
            and Fraction(b, 4 * (rank - a)) + Fraction(rank - b, 2 * (rank - a)) == 1,
        )

    # Split the first-member factors between the three shift inputs.
    first = (Fraction(50, 2), Fraction(40, 8), Fraction(80 - 40, 4))
    shifts = (Fraction(16, 2), Fraction(16, 2), Fraction(24))
    checker.check(
        'allocation of powers to shift inputs',
        (first[2] - 2, first[0] - 24 + first[1] + 2, 24) == shifts,
    )
    outer = (Fraction(16, 4), Fraction(16, 16), Fraction(24 - 16, 8))
    powers = (
        Fraction(56, 2),
        outer[2],
        *(outer[1] * j / 8 for j in (1, 5, 2)),
        outer[0],
    )
    sizes = (1, *(2 * prod(b) * prod(c) for b, c in SHAPES))
    checker.check(
        'joint norm weights and residual',
        tuple(p * v for p, v in zip(powers, sizes, strict=True)) == WEIGHTS
        and 244 - sum(WEIGHTS) == 91,
    )


def box(axes: tuple[int, ...], weights: tuple[int, ...]) -> int:
    """Sum over all shifts on one axis before dropping that axis."""
    if not axes:
        return sum(weights)
    size = len(weights)
    total = 0
    for shifts in product(range(size), repeat=axes[-1] - 1):
        values = tuple(
            x * prod(weights[(i + h) % size] for h in shifts)
            for i, x in enumerate(weights)
        )
        total += box(axes[:-1], values)
    return total


def linked(
    inner: tuple[int, ...], outer: tuple[int, ...], weights: tuple[int, ...]
) -> int:
    """Evaluate a linked sum in a cyclic group with counting measure."""
    size = len(weights)
    values = tuple(
        box(inner, tuple(x * weights[(i + d) % size] for i, x in enumerate(weights)))
        for d in range(size)
    )
    return box(outer, values)


def check_groups(checker: Checker) -> None:
    """Test a rank-two code and a subgroup with nonconstant restrictions."""
    code = [(a, b, (a + b) % 3, (a - b) % 3) for a, b in product(range(3), repeat=2)]
    # Repeat each coordinate 61 times. Every nonzero vector in this
    # linear space has fewer than 80 zero coordinates.
    checker.check(
        'projection condition on the trit code',
        max(row.count(0) for row in code if any(row)) * 61 < 80,
    )
    for weights in product(range(3), repeat=3):
        lhs = sum(prod(weights[i] for i in row) ** 61 for row in code)
        # Use the weights themselves for all six finite inputs. Raising
        # (6) to the eighth power clears each box exponent.
        sums = [linked(b, c, weights) for b, c in SHAPES]
        rhs = max(weights) ** (91 * 8) * sum(weights) ** 224
        rhs *= prod(x**k for x, k in zip(sums, (8, 1, 5, 2, 32), strict=True))
        checker.check(f'joint bound on the trit code at {weights}', lhs**8 <= rhs)

    # Each restriction is a translate of (1,1,0) times its coset weight.
    for inner, outer in SHAPES:
        lhs = linked(inner, outer, (2, 3, 0, 0, 3, 1, 2, 0, 1))
        rhs = linked(inner, outer, (1, 1, 0)) * linked(inner, outer, (2, 3, 1))
        checker.check(f'quotient modulo three for {inner}, {outer}', lhs <= rhs)


def check_reversal(checker: Checker) -> None:
    """Compare strict pair differences and their ternary residue counts."""
    n = 8
    modulus = 3**n
    forward = []
    reverse = []
    for word in product((0, 1), repeat=n):
        y = Fraction(0)
        for bit in reversed(word):
            y = 2 * (bit + y) / 3
            if y >= 1:
                break
        else:
            x = 0
            z = 0
            for i, bit in enumerate(word):
                x = 3 * x + 2**i * bit
                z = (bit + 3 * z * pow(2, -1, modulus)) % modulus
            forward.append(x)
            reverse.append(z)

    def differences(values: list[int], unit: int) -> Counter[int]:
        pairs = Counter(x + y for x in values for y in values)
        counts: Counter[int] = Counter()
        for x, a in pairs.items():
            for y, b in pairs.items():
                counts[(x - y) * unit % modulus] += a * b
        return counts

    direct = differences(forward, pow(2, 1 - n, modulus))
    checker.check(
        'reversed words at eight trits',
        len(direct) > 1 and direct == differences(reverse, 1),
    )


def log_upper(x: Fraction) -> Fraction:
    """Enclose the binary logarithm of a rational from above."""
    return log2_enclosure(x.numerator, 64)[1] - log2_enclosure(x.denominator, 64)[0]


def check_exponents(checker: Checker) -> None:
    """Include the fixed initial block and the separation margin."""
    m = 10000
    n, r = 244 * m, 80 * m
    alpha = log_upper(Fraction(3))
    b = (n - r) * alpha + 1
    early = log_upper(Fraction(2658165218, 10**9))
    terminal = log_upper(Fraction(2572223, 10**6))
    exponent = (4 + 3 * n * early + b * terminal) / (4 * (3 * n + 1))
    gamma = Fraction(473610, 10**6)
    checker.check('individual gap margin', 3**4 * 2 < 4**4)
    checker.check(
        'deadline and comparison to earlier bounds',
        1 + b / (3 * n + 1) < Fraction(1355101, 10**6) < Fraction(847, 625)
        and 3**12 > 2**19
        and Fraction(847, 625) < min(1 / (1 - Fraction(19, 72)), 1 + Fraction(95, 252)),
    )
    checker.check('interval count', exponent < Fraction(47360984, 10**8) < gamma)
    checker.check('reciprocal dimension', gamma / (1 + gamma) < Fraction(321395, 10**6))


Shape = tuple[int, ...]


def require(ok: bool, message: str) -> None:
    """Abort on an invalid witness even with assertions disabled."""
    if not ok:
        raise ValueError(message)


def ceildiv(a: int, b: int) -> int:
    """Round a positive rational up to the next integer."""
    return -(-a // b)


def reader() -> list[tuple[int, int]]:
    """Minimize the automaton for the reversed forbidden words through length 16."""
    y = Fraction(1)
    w = ''
    bad = []
    for _ in range(16):
        d, y = divmod(3 * y / 2, 1)
        if d == 0:
            t = w + '1'
            bad.append(t[::-1])
        w += str(d)
    pre = sorted({v[:i] for v in bad for i in range(len(v))}, key=lambda t: (len(t), t))

    def step(x: str) -> int:
        return (
            -1
            if x.endswith(tuple(bad))
            else max(i for i, t in enumerate(pre) if x.endswith(t))
        )

    row = [(step(x + '0'), step(x + '1')) for x in pre]
    label = [0] * len(row)
    while True:
        pairs = [tuple(label[x] if x >= 0 else -1 for x in p) for p in row]
        u = list(dict.fromkeys(pairs))
        updated = [u.index(p) for p in pairs]
        if updated == label:
            return u
        label = updated


BASE = Path(__file__).resolve().parent
S = 1 << 88
D = 256
UNIT = 1 << 32
N_MAHLER = 244
SIZES = [1, 24, 8, 32, 64, 16]
SCALE = 1 << 36


def power_hi(x: int, p: int, q: int) -> int:
    """Upper dyadic approximation to S * (x/S) ** (p/q) by ceiling roots."""
    require(x >= S and 0 < p < q, 'power domain')
    if x == S:
        return S
    y = S
    rem = p
    for _ in range(52):
        if not rem:
            break
        x = isqrt(x * S - 1) + 1
        rem *= 2
        if rem >= q:
            y = (y * x + S - 1) // S
            rem -= q
    if rem:
        y = (y * x + S - 1) // S
    return y


def polynomial(B: Shape) -> list[tuple[int, int, int]]:
    """Enumerate maps of a box to three letters, recording the two nonzero counts."""
    # All nonbase shifts on every axis other than the first.
    out = Counter()
    for shifts_data in product(range(3), repeat=sum(n - 1 for n in B[1:])):
        shifts = []
        seq = shifts_data
        for n in B[1:]:
            shifts.append((0, *seq[: n - 1]))
            seq = seq[n - 1 :]
        hist = Counter(sum(p) % 3 for p in product(*shifts))
        for u in product(range(3), repeat=B[0]):
            out[tuple(sum(hist[(i - j) % 3] for j in u) for i in (1, 2))] += 1
    return [(i, j, c) for (i, j), c in out.items()]


@memoize
def terms(B: Shape) -> list[tuple[int, int, int, int]]:
    """Give the three exponents and the multiplicity of each monomial."""
    size = prod(B)
    return [(size - i - j, i, j, c) for i, j, c in polynomial(B)]


@memoize
def outer_terms(C: Shape) -> list[tuple[int, int, int]]:
    """Identify the last two variables in the outer box."""
    acc = Counter()
    for i, _, _, c in terms(C):
        acc[i] += c
    size = prod(C)
    return [(i, size - i, c) for i, c in sorted(acc.items())]


def box_three(B: Shape, x: int, y: int, z: int) -> int:
    """Evaluate the unnormalized box polynomial on three integer inputs."""
    sz = prod(B)
    px = [1] * (sz + 1)
    py = [1] * (sz + 1)
    pz = [1] * (sz + 1)
    for t in range(1, sz + 1):
        px[t] = px[t - 1] * x
        py[t] = py[t - 1] * y
        pz[t] = pz[t - 1] * z
    return sum(c * px[i] * py[j] * pz[k] for i, j, k, c in terms(B))


def linked_three(B: Shape, C: Shape, x: int, y: int, z: int) -> int:
    """Group pairs of inner boxes by equal and unequal outer letters."""
    same = box_three(B, x * x, y * y, z * z)
    moved = box_three(B, x * y, y * z, z * x)
    sz = prod(C)
    ps = [1] * (sz + 1)
    pm = [1] * (sz + 1)
    for t in range(1, sz + 1):
        ps[t] = ps[t - 1] * same
        pm[t] = pm[t - 1] * moved
    return sum(c * ps[i] * pm[j] for i, j, c in outer_terms(C))


def table() -> list[int]:
    """Validate the six triples at every vertex and round the linked norms up."""
    require([2 * prod(a) * prod(b) for a, b in SHAPES] == SIZES[1:], 'volumes')
    require(sum(WEIGHTS) <= N_MAHLER, 'factor norm')
    rows = []
    scale_pows = [SCALE**m for m in SIZES]
    scale_sumw = SCALE ** sum(WEIGHTS)
    d_pown = D**N_MAHLER
    with (BASE / 'assets' / 'trits.cert').open('rb') as f:
        for i in range(D + 1):
            for j in range(i + 1):
                raw = f.readline(256)
                fields = raw.split()
                require(
                    len(fields) == 12
                    and all(1 <= len(a) <= 12 and a.isdigit() for a in fields),
                    'grid syntax',
                )
                w = list(map(int, fields))
                require(
                    raw == (' '.join(map(str, w)) + '\n').encode()
                    and max(w) <= 2 * SCALE,
                    'grid bounds',
                )
                for z, t in enumerate((i, j)):
                    require(
                        prod(u**a for u, a in zip(w[z::2], WEIGHTS, strict=True))
                        * d_pown
                        >= (t**N_MAHLER) * scale_sumw,
                        'grid domination',
                    )
                q = [SCALE + w[0] + w[1]] + [
                    linked_three(a, b, SCALE, x, y)
                    for (a, b), x, y in zip(SHAPES, w[2::2], w[3::2], strict=True)
                ]
                h = S
                for value, k, m, sp in zip(q, WEIGHTS, SIZES, scale_pows, strict=True):
                    t = ceildiv(value * S, sp)
                    require(t >= S, 'unit baseline')
                    h = ceildiv(h * power_hi(t, k, N_MAHLER * m), S)
                rows.append(ceildiv(h * UNIT, S))
        require(f.read() == b'', 'certificate EOF')
    require(
        rows[0] == UNIT
        and len(rows) == (D + 1) * (D + 2) // 2
        and max(rows) <= 4 * UNIT,
        'grid size',
    )
    return rows


def check_transfer(checker: Checker) -> None:
    """Reconstruct the support and test the final ratio at every positive slot."""
    tr = reader()
    require(len(tr) == 15 and tr[0][0] == 0, 'reader root')
    rows = table()
    checker.check('15 classes and 33153 pairs of grid inequalities', len(rows) == 33153)
    data = [f'{a + 1} {b + 1}' for a, b in tr] + list(map(str, rows))
    body = '\n'.join(data) + '\n'
    source = BASE / 'util' / 'boxes.c'
    with TemporaryDirectory() as tmp:
        program = Path(tmp) / 'boxes'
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
        malformed = (
            body[:-1],
            body + '0',
            '0' + body,
            ' ' + body,
            body.replace('\n', '\n0', 1),
        )
        for i, bad in enumerate(malformed):
            trial = subprocess.run(  # noqa: S603
                [str(program)],
                cwd=tmp,
                input=bad,
                text=True,
                capture_output=True,
                check=False,
            )
            checker.check(
                f'reject malformed input {i}',
                trial.returncode == 1
                and not trial.stdout
                and trial.stderr == 'operator check failed\n',
            )
        raw = subprocess.run(  # noqa: S603
            [str(program)],
            cwd=tmp,
            input=body,
            text=True,
            capture_output=True,
            check=True,
        )
    step, live, rate = map(int, raw.stdout.split())
    checker.check(
        '48 passes over 7260 rows and 6561 residues', step == 48 and not raw.stderr
    )
    checker.check('final support unchanged since pass eight', live == 35_643_131)
    checker.check('upward ratio in billionths', 0 < rate <= 2_658_165_218, str(rate))


def main() -> int:
    """Run all small checks in either mode."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_cuts(checker)
    check_groups(checker)
    check_reversal(checker)
    check_exponents(checker)
    for axes, shapes in enumerate(SHAPES):
        checker.check(
            f'folded linked sum {axes + 1}',
            all(
                linked_three(*shapes, *values) == linked(*shapes, values)
                for values in ((1, 0, 0), (1, 2, 3), (3, 1, 2), (4, 4, 4))
            ),
        )
    if args.quick:
        print('Quick mode omits the vertex table and the transfer calculation.')
    else:
        check_transfer(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
