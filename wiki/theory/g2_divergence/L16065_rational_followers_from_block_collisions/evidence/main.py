"""Test the collision map, common lines, residue counts, and offset windows.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16065_rational_followers_from_block_collisions/evidence/main.py
Both modes use exact integers and fractions with repository helpers and
take a few seconds or less. Full mode enumerates through k=3 and samples
windows to k=16. Quick mode takes k=2 and windows through k=8.
The tests do not exhibit failure of F for k>=6 or decide infinite following.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

Vector = tuple[int, ...]


def carry(word: Vector) -> int:
    """Compose the affine steps in time order."""
    c = 0
    for i, bit in enumerate(word):
        c = 9 * c + 8**i * bit
    return c


def numerators(word: Vector, q: int, a: int) -> Vector:
    """Require exact division at every step on the original pair."""
    path = [a]
    for bit in word:
        a, error = divmod(9 * a - q * bit, 8)
        if error:
            raise ArithmeticError((word, q, path[0]))
        path.append(a)
    return tuple(path)


def dot(x: Vector, y: Vector) -> int:
    """Compute a dot product of equal-length vectors."""
    return sum(a * b for a, b in zip(x, y, strict=True))


def collision(word: Vector, b: Vector) -> tuple[int, int]:
    """Compute J and N, rejecting noncollisions."""
    k = len(b)
    if len(word) != 2 * k - 1 or not 1 <= max(map(abs, b)) <= 8:
        raise ArithmeticError((word, b))
    blocks = tuple(carry(word[j : j + k]) for j in range(k))
    m, error = divmod(dot(b, blocks), 9**k - 8**k)
    if error:
        raise ArithmeticError((word, b))
    weights = tuple(b[j] * 8 ** (k - 1 - j) for j in range(k))
    first = sum(x * 9**j for j, x in enumerate(weights))
    second = 8 ** (k - 1) * m + sum(x * carry(word[:j]) for j, x in enumerate(weights))
    return first, second


def census(k: int) -> tuple[int, int]:
    """Test the lattice and determinant identities on every short collision."""
    length = 2 * k - 1
    d = 9**k - 8**k
    count = failures = 0
    for word in product(range(2), repeat=length):
        starts = tuple(carry(word[j : j + k]) for j in range(k))
        u = carry(word) * pow(9, -length, 8**length) % 8**length
        path = numerators(word, 1, u)
        diffs = tuple(path[j + k] - path[j] for j in range(k))
        passed = False
        for b in product(range(-8, 9), repeat=k):
            if not any(b) or dot(b, starts) % d:
                continue
            count += 1
            j, n = collision(word, b)
            numerators(word, j, n)
            if not j or 8**length * dot(b, diffs) != d * (u * j - n):
                raise ArithmeticError((word, b, j, n))
            height = sum(map(abs, b))
            if (
                abs(n * 9**length - carry(word) * j) * d
                >= 8**length * height * 9**length
            ):
                raise ArithmeticError((word, b, 'offset'))
            passed |= abs(j) >= 9 * height
        failures += not passed
    return count, failures


def generator(word: Vector, q: int, a: int, vectors: tuple[Vector, ...]) -> bool:
    """Check a least multiplier on one line and three small collisions."""
    k = (len(word) + 1) // 2
    path = numerators(word, q, a)
    if gcd(q, *path) != 1:
        return False
    diffs = tuple(path[j + k] - path[j] for j in range(k))
    for t, b in enumerate(vectors, 1):
        j, n = collision(word, b)
        if (j, n) != (t * q, t * a) or 16 * k * abs(j) >= 9**k - 8**k or dot(b, diffs):
            return False
    return True


def fibers(word: Vector, q: int, a: int) -> int:
    """Count distinct block residues for each sum of numerator differences."""
    k = (len(word) + 1) // 2
    d = 9**k - 8**k
    path = numerators(word, q, a)
    diffs = tuple(path[j + k] - path[j] for j in range(k))
    blocks = tuple(carry(word[j : j + k]) for j in range(k))
    groups: dict[int, set[int]] = {}
    for c in product(range(9), repeat=k):
        groups.setdefault(dot(c, diffs), set()).add(dot(c, blocks) % d)
    return max(map(len, groups.values()))


def window(word: Vector) -> set[tuple[int, int]]:
    """Compare entrance and terminal searches for every permitted multiplier."""
    length = len(word)
    k = (length + 1) // 2
    d = 9**k - 8**k
    m, n = 8**length, 9**length
    c = carry(word)
    u = c * pow(n, -1, m) % m
    v = -c * pow(m, -1, n) % n
    high = Fraction(8 * k * m, d)
    if 2 * (high + 72 * k) >= m:
        raise ArithmeticError('centered residues do not suffice')
    initial = set()
    terminal = set()
    factor = 64 * (Fraction(9, 8) ** k - 1) ** 2
    for q in range(1, 72 * k):
        low = (Fraction(9**k, 144 * k) - 8 * q * k - 1) / factor
        a = (q * u + m // 2) % m - m // 2
        if low < abs(Fraction(a * n - q * c, n)) < high:
            numerators(word, q, a)
            initial.add((q, a))
        y = (q * v + n // 2) % n - n // 2
        if low * n < m * abs(y) < high * n:
            start, error = divmod(m * y + q * c, n)
            if error or numerators(word, q, start)[-1] != y:
                raise ArithmeticError((word, q, y))
            terminal.add((q, start))
    if initial != terminal:
        raise ArithmeticError((word, initial, terminal))
    return initial


def main() -> int:
    """Compare the two tests and verify the explicit witnesses."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    cases = [(1, 32, 2), (2, 672, 4), (3, 11856, 0)]
    for k, collisions, failures in cases[:2] if args.quick else cases:
        check.check(f'collision census k={k}', census(k) == (collisions, failures))
    check.check(
        'generator (512,512) at k=6',
        generator(
            tuple(map(int, '11111111010')),
            512,
            512,
            ((1, 7, -7, 0, 0, 0), (2, 5, -6, 0, 0, 0), (3, 3, -5, 0, 0, 0)),
        ),
    )
    check.check(
        'generator (1732,39168) at k=7',
        generator(
            tuple(map(int, '0010010101100')),
            1732,
            39168,
            (
                (4, 0, 0, -4, 5, 1, -4),
                (-1, 8, 0, 1, 2, 2, -8),
                (3, -1, -1, -4, 6, 2, -4),
            ),
        ),
    )
    check.check('17 residues at a fixed difference', fibers((0, 1, 0), 17, 8) == 17)
    check.check(
        '217 residues at a fixed difference', fibers((0, 0, 1, 0, 0), 217, 64) == 217
    )
    word = (0, 1) * 7 + (0,)
    hits = window(word)
    j, _ = collision(word, (1, 0, -1, 0, 0, 0, 0, 0))
    check.check(
        'occupied window with a passing collision',
        hits == {(17 * t, 8 * t) for t in range(29, 34)} and abs(j) == 17 * 8**5,
    )
    for k in (6, 7, 8) if args.quick else (6, 7, 8, 9, 10, 16):
        prefix = tuple(i.bit_count() % 2 for i in range(2 * k - 1))
        check.check(f'Thue-Morse window k={k}', not window(prefix))
    repeated = tuple(map(int, '01101001011'))
    check.check(
        'repeated level-three block at k=6', window(repeated) == {(202, -805936)}
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
