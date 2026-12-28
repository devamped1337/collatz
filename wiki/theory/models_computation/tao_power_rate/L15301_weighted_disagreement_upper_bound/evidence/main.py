"""Check the weighted disagreement bound in L15301.

Run from the repository root with the repository's NumPy and a C++17 compiler:
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/evidence/main.py

Allow a minute for the full check. Rebuild a potential, then verify it
on every residue modulo 3^14 with integer arithmetic. --quick compares
the merger and parent calculations with direct enumeration at height 6.
Neither run tests a set of misses or the infinite summation argument.
"""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

import numpy as np

from tools import Checker, evidence_parser

SOURCE = Path(__file__).resolve().parent / 'util' / 'potential.cpp'
UNIT = 10**7
CAP = 4083000
SCALE = 10**12
POW3 = np.array([3**i for i in range(15)], dtype=np.int64)


def weight(i, g, scale):
    """Floor scale times (3^i/2^g)^(8/7), checking both endpoints."""
    a, b = scale**7 * 3 ** (8 * i), 2 ** (8 * g)
    x = 1 << ((a // b).bit_length() // 7 + 1)
    while x:
        v = (6 * x + a // (b * x**6)) // 7
        if v >= x:
            break
        x = v
    if not x**7 * b <= a < (x + 1) ** 7 * b:
        raise ArithmeticError((i, g, scale))
    return x


def potential():
    """Generate the two potentials and return their sum on 13 trits."""
    table = [weight(i, g, 10**8) if g >= i else 0 for i in range(14) for g in range(48)]
    with TemporaryDirectory() as folder:
        exe, vector = Path(folder) / 'search', Path(folder) / 'vector'
        run(
            [
                'c++',
                '-O3',
                '-std=c++17',
                '-Wall',
                '-Wextra',
                '-Werror',
                '-ftrapv',
                SOURCE,
                '-o',
                exe,
            ],
            check=True,
        )
        run([exe, vector], input=' '.join(map(str, table)), text=True, check=True)
        return np.fromfile(vector, dtype=np.int64)


def mergers(height, last):
    """Split on the first track's parity. Stop each class at its first tie."""

    # The first six choices separate batches to limit memory.
    def block(t, i, j, c, r):
        if t == 7:
            yield from batch(t, i, j, c, r)
            return
        for p in (0, 1):
            q = (r + p) % 2
            u, v = i + p, j + q
            if max(u, v) > height:
                continue
            d = (3 ** (p + q) * r + p * 3**v - q * 3**u) // 2
            e = 3**p * c + (p << t)
            if u == v and d == 0:
                yield t + 1, np.array([u]), np.array([e])
            else:
                yield from block(t + 1, u, v, e, d)

    def batch(t, i, j, c, r):
        i, j, c, r = (np.array([x], dtype=np.int64) for x in (i, j, c, r))
        while t < last and len(i):
            p = np.arange(2 * len(i), dtype=np.int64) % 2
            q = (p + np.repeat(r, 2)) % 2
            u = np.repeat(i, 2) + p
            v = np.repeat(j, 2) + q
            d = (POW3[p + q] * np.repeat(r, 2) + p * POW3[v] - q * POW3[u]) // 2
            e = (1 + 2 * p) * np.repeat(c, 2) + (p << t)
            live = (u <= height) & (v <= height)
            merged = live & (u == v) & (d == 0)
            if merged.any():
                yield t + 1, u[merged], e[merged]
            live &= ~merged
            i, j, c, r = u[live], v[live], e[live], d[live]
            t += 1

    # After the two initial odd steps, the carry is 1 and the cross difference 9.
    yield from block(1, 1, 1, 1, 9)


def savings(height, last):
    """Accumulate the lower savings over the output residue of each class."""
    index = {}
    count = 0
    for t, odd, carry in mergers(height, last):
        count += len(odd)
        for i in np.unique(odd):
            index.setdefault((t, int(i)), []).append(carry[odd == i])
    result = np.zeros(3 ** (height + 1), dtype=np.int64)
    for (t, i), chunks in sorted(index.items()):
        modulus = 3 ** (i + 1)
        a = (np.concatenate(chunks) + 2 * 3**i) % modulus
        row = np.zeros(modulus, dtype=np.int64)
        for g in range(t, t + 22):
            y = a * pow(2, -g, modulus) % modulus
            np.add.at(row, y, weight(i, g, 10**8))
        result.reshape(-1, modulus)[:] += row
    return count, result // 10


def parents(h):
    """Sum gaps through 48, splitting the potential to avoid overflow."""
    modulus = 3 * len(h)
    result = np.zeros(modulus, dtype=np.int64)
    for parity in (0, 1):
        y = np.arange(1 + parity, modulus, 3, dtype=np.int64)
        hi, lo = np.zeros_like(y), np.zeros_like(y)
        for g in range(2 - parity, 49, 2):
            idx = (pow(2, g, modulus) * y % modulus) // 3
            w = weight(1, g, SCALE)
            hi += w * (h[idx] // 10000)
            lo += w * (h[idx] % 10000)
        result[y] = (hi // SCALE) * 10000 + ((hi % SCALE) * 10000 + lo) // SCALE
    return result


def small(check):
    """Check a smaller table by following actual pairs and forming all parents."""
    count, saved = savings(6, 12)
    expected = [0] * 3**7
    classes = 0
    for x in range(4097, 8192, 2):
        a, b = x, x - 2
        i = j = 0
        for t in range(1, 13):
            i += a % 2
            j += b % 2
            a = (3 * a + 1) // 2 if a % 2 else a // 2
            b = (3 * b + 1) // 2 if b % 2 else b // 2
            if i == j and a == b:
                # Keep one representative of the class modulo 2^t.
                if i <= 6 and x < 4096 + 2**t:
                    classes += 1
                    k = next(k for k in range(3) if (x + 2**t * k) % 3 == 2)
                    z = a + 3**i * k
                    m = 3 ** (i + 1)
                    for g in range(t, t + 22):
                        for y in range(z % m, len(expected), m):
                            expected[y] += weight(i, g, 10**8)
                        z = (z + (z % 2) * m) // 2
                break
    check.check(
        'first mergers through 12 steps',
        count == classes and np.array_equal(saved, [x // 10 for x in expected]),
    )
    h = [2500000000 - 17317 * r for r in range(3**6)]
    gaps = [(2**g, weight(1, g, SCALE)) for g in range(1, 49)]
    direct = [
        sum(
            w * h[((power * y - 1) // 3) % len(h)]
            for power, w in gaps
            if power * y % 3 == 1
        )
        // SCALE
        for y in range(3 * len(h))
    ]
    check.check(
        'parent sums at every lift modulo 3^7',
        np.array_equal(parents(np.array(h, dtype=np.int64)), direct),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    small(check)
    if args.quick:
        print('Reduced tables only. The 13-trit potential was not tested.')
        return check.finish()

    h = potential()
    if not check.check(
        'potential domain', h.size == 3**13 and h.min() >= 0 and h.max() <= 2500000000
    ):
        return check.finish()
    count, c = savings(13, 26)
    check.check('first equal-count merger classes', count == 247921)
    c[2::3] -= UNIT
    residual = 2 * (c + CAP) + parents(h) - np.tile(h, 3)
    print('classes', count, 'potential range', h.min(), h.max())
    print(
        'lifts',
        len(residual),
        'minimum residual',
        residual.min(),
        'at',
        residual.argmin(),
    )
    check.check(
        'all lifts give the claimed bound',
        len(residual) == 3**14 and 2 * CAP - int(residual.min()) <= 8165984,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
