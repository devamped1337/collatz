"""Compare two ladder kernels with direct shortcut paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence/main.py
Use the repository tools and exact integers and fractions. Check lengths
through ten and finite products with up to ten factors, each of length at
most five. Quick mode uses lengths through six and up to eight factors.
Both take a few seconds or less. No infinite fixed measure or limit is tested.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take a single shortcut step."""
    return (3 * x + 1 if x % 2 else x) // 2


def ladder_words(limit: int) -> Iterator[tuple[int, ...]]:
    """Enumerate words by their forward score."""
    for length in range(1, limit + 1):
        for word in product((0, 1), repeat=length):
            score = [0]
            for bit in word:
                score.append(score[-1] + 5 * bit - 3)
            if score[-1] >= 0 and all(s > score[-1] for s in score[1:-1]):
                yield word


def inverse(y: int, word: tuple[int, ...]) -> int | None:
    """Invert each step on its integral domain."""
    for bit in reversed(word):
        if bit:
            if y % 3 != 2:
                return None
            y = (2 * y - 1) // 3
        else:
            y *= 2
    return y


def check_classes(check: Checker, limit: int) -> None:
    """Test individual domains and a two-step average."""
    words = list(ladder_words(limit))
    for word in words:
        modulus = 3 ** sum(word)
        hits = []
        for y in range(1, 2 * modulus + 1):
            x = inverse(y, word)
            if x is None:
                continue
            hits.append(y)
            v = x
            bits = []
            for _ in word:
                bits.append(v % 2)
                v = step(v)
            check.check(f'forward path {word} at {y}', tuple(bits) == word and v == y)
        check.check(
            f'one class {word}', len(hits) == 2 and hits[1] - hits[0] == modulus
        )
    short = list(ladder_words(5))
    modulus = 3 ** max(map(sum, short))
    mean = Q()
    for y in range(1, modulus**2 + 1):
        for w in short:
            x = inverse(y, w)
            if x is None:
                continue
            for u in short:
                if inverse(x, u) is not None:
                    mean += Q(3 ** sum(w + u), 2 ** len(w + u))
    check.check('two steps of Haar averaging', mean / modulus**2 == Q(121, 256))
    print(
        'Word lengths, words, trit period for two steps',
        (limit, len(words), modulus**2),
    )


def backwards(n: int, limit: int) -> Counter:
    """Expand the finite kernels backwards from every terminal."""
    words = list(ladder_words(limit))
    terms = Counter()

    def expand(y: int, k: int, duration: int, slope: Q, exact: bool) -> None:
        if not k:
            terms[y, duration, 'B'] += slope
            if exact:
                terms[y, duration, 'K'] += Q(1, y)
            return
        for w in words:
            x = inverse(y, w)
            if x is not None:
                factor = Q(3 ** sum(w), 2 ** len(w))
                expand(x, k - 1, duration + len(w), slope * factor, exact and x > 16)

    for y in range(17, 2**n, 2):
        expand(y, n, 0, Q(1, y), True)
    return terms


def forwards(n: int, limit: int) -> Counter:
    """Factor each eligible forward path at its first minimum."""
    terms = Counter()
    # x <= y 2^(at), with a < 1/10 and t <= n times the length limit.
    bound = 2 ** (n + (n * limit + 9) // 10)
    for x in range(1, bound, 2):
        values = [x]
        scores = [0]
        correction = Q(1)
        for t in range(1, n * limit + 1):
            v = values[-1]
            scores.append(scores[-1] + 5 * (v % 2) - 3)
            if scores[-1] < 0:
                break
            if v % 2:
                correction *= Q(3 * v, 3 * v + 1)
            y = step(v)
            values.append(y)
            if t < n or y % 2 == 0 or not 16 < y <= 2**n:
                continue
            left = 0
            kept = True
            for _ in range(n):
                if left == t:
                    break
                right = min(range(left + 1, t + 1), key=scores.__getitem__)
                if right - left > limit:
                    break
                kept &= values[left] > 16
                left = right
            else:
                if left == t:
                    terms[x, t, 'B'] += correction / x
                    if kept:
                        terms[x, t, 'K'] += Q(1, x)
    return terms


def main() -> int:
    """Check both the genuine map and the ternary arithmetic."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for x in range(1, 17):
        v = x
        for _ in range(20):
            if v == 1:
                break
            v = step(v)
        check.check(f'descent from {x}', v == 1)
    check_classes(check, 6 if args.quick else 10)
    for n in (8,) if args.quick else (7, 8, 9, 10):
        terms = backwards(n, 5)
        check.check(f'source, duration, and weight at {n}', terms == forwards(n, 5))
        if n == 8:
            dates = {t for x, t, tag in terms if tag == 'K' and x == 27}
            check.check('two distinct eighth exits from 27', dates == {16, 18})
        print('Factors, nonzero terms in both sums combined', (n, len(terms)))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
