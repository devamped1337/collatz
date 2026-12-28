"""Check finite determinant and periodic-piece identities.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16174_dispersion_of_squared_slopes/evidence/main.py

Compare ranks over the rationals, jet products, composition moments,
determinant divisibility and 135 lifted parity words. Allow a few seconds
with Python integers, fractions, tools and scripts/collatz_controls.py.
With --quick use two composition shapes and scales through 16 in place
of four shapes and scales through 128. These tests cannot reach the
onset of the dispersion bound or certify the polynomial argument.
"""

from __future__ import annotations

import sys
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if p.joinpath('tools', '__init__.py').is_file()
)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.joinpath('scripts')))
import collatz_controls as oracle
from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Stop on a failed intermediate identity, including in optimized mode."""
    if not condition:
        raise RuntimeError(message)


def rank(mat):
    a = [list(map(Q, row)) for row in mat]
    k = 0
    for j in range(len(a[0])):
        i = next((l for l in range(k, len(a)) if a[l][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        for l in range(k + 1, len(a)):
            if a[l][j]:
                c = a[l][j] * Q(1, a[k][j])
                a[l] = [x - c * y for x, y in zip(a[l], a[k], strict=True)]
        k += 1
    return k


def algebra(chk: Checker) -> None:
    for dims in ((2,), (3,), (1, 2), (2, 2), (1, 1, 1)):
        n = len(dims) + 1
        rows = list(product(*(range(n * d) for d in dims)))
        cols = list(product(range(1, n + 1), *(range((n - 1) * d) for d in dims)))
        matrix = []
        for row in rows:
            line = []
            for i, *powers in cols:
                term = 1
                for d, j, k in zip(dims, row, powers, strict=True):
                    e = j - k
                    term *= comb(d, e) * (-i) ** (d - e) if 0 <= e <= d else 0
                line.append(term)
            matrix.append(line)
        chk.check(f'elimination rank for degrees {dims}', rank(matrix) == len(rows))
    # In two variables the determinant for z^a and w^b has order a*b.
    for a, b in product(range(1, 8), repeat=2):
        for z in (2, 3):
            mat = [
                [z**a * int(i == j) for j in range(b)]
                + [int(i == b + j) for j in range(b)]
                for i in range(2 * b)
            ]
            require(
                prod(r[i] for i, r in enumerate(mat)) == z ** (a * b), 'jet product'
            )


def determinant_tests(chk: Checker, quick: bool) -> None:
    # Compare a monomial count to the elementary uniform-composition formulas.
    tests = 0
    cases = ((2, 1, 12), (3, 2, 12), (4, 2, 6), (4, 3, 5))
    for n, ell, d in cases[:2] if quick else cases:
        size = n * ell
        weights = [i // ell - 2 for i in range(size)]
        total = comb(d + size - 1, size - 1)
        r = max(1, d // (2 * size * ell))
        diagonal = [(n - ell + i) * ell + i for i in range(ell)]
        mass = first = second = hit = 0

        def vectors(q, left):
            if q == 1:
                yield [left]
            else:
                for i in range(left + 1):
                    for tail in vectors(q - 1, left - i):
                        yield [i] + tail

        for e in vectors(size, d):
            t = sum(i * j for i, j in zip(weights, e, strict=True))
            mass += 1
            first += t
            second += t * t
            hit += min(e[i] for i in diagonal) >= r
        mu = Q(sum(weights), size)
        var = Q(sum(t * t for t in weights), size) - mu * mu
        require(mass == total and Q(first, total * d) == mu, 'composition mean')
        require(
            Q(second, total * d * d) - mu * mu == var * Q(d + size, d * (size + 1)),
            'variance',
        )
        require(
            hit == comb(d - r * ell + size - 1, size - 1), 'top determinant fraction'
        )
        tests += 1
    for h in range(2, 17 if quick else 129):
        u = 1 << (32 * h)
        b = (32 * h) ** 8
        require(
            257**h < 1 << (16 * h) and 32 * h * (1 << (16 * h)) * 12 + 48 * h * h < u,
            'pruning',
        )
        require(3 * 2 * 26**2 * (4096 * h**4) ** 2 * 4 < b, 'concentration')
        require(b > 128 * 3 * 4096 * h**5, 'index slack')
        require(
            (1 << 90) * h**16 * (32 * h).bit_length()
            >= b * (64 * b * b.bit_length() + 2),
            'scale count',
        )
    # Top row minor after a substitution whose second column is dependent
    # modulo a short column. Check vanishing of its constant term modulo 2^j.
    for j, a, c, d, f in product(
        range(1, 9), range(-2, 3), range(3), range(3), range(3)
    ):
        x, y = (a << j) + c, (c << j) + d
        v, w = f * x + (d << j), f * y + (a << j)
        require((x * w - y * v) % (1 << j) == 0, 'determinant savings')
    chk.check(
        'monomial counts and moments, scales through ' + ('16' if quick else '128'),
        tests == (2 if quick else 4),
    )


def pieces(chk: Checker) -> None:
    count = 0
    for words in (('10', '1', '0'), ('011', '10', '1'), ('1', '110', '00', '1')):
        for reps in product((2, 3, 5), repeat=len(words)):
            blocks = [word * r for word, r in zip(words, reps, strict=True)]
            seq = ''.join(blocks)
            x = 0
            for i, bit in enumerate(seq):
                y = x
                for _ in range(i):
                    y = oracle.shortcut_step(y)
                if y % 2 != int(bit):
                    x += 1 << i
            y = x + (1 << (2 * len(seq)))
            j = t = 0
            prev = None
            for word, block in zip(words, blocks, strict=True):
                a = 0
                for i, bit in enumerate(word):
                    if int(bit):
                        a = 3 * a + (1 << i)
                c = Q(a, 3 ** word.count('1') - (1 << len(word)))
                val = Q(1 << t, 3**j) * (y + c)
                if prev is not None:
                    require(
                        val - prev == Q(1 << t, 3**j) * (c - old) != 0, 'difference'
                    )
                for bit in block:
                    require(y % 2 == int(bit), 'parity')
                    y = oracle.shortcut_step(y)
                    t += 1
                    j += int(bit)
                require(val == Q(1 << t, 3**j) * (y + c) != 0, 'shift')
                prev, old = val, c
            count += 1
    chk.check('periodic affine products', count == 135)


def main() -> int:
    """Run the selected exact checks."""
    args = evidence_parser(
        __doc__ or 'Check finite determinant and periodic-piece identities.'
    ).parse_args()
    chk = Checker()
    algebra(chk)
    determinant_tests(chk, args.quick)
    pieces(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
