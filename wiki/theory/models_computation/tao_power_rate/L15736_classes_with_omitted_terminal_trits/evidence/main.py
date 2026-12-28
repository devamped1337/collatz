"""Check class increments, erasures and forced prefix probabilities.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/main.py
from the repository root with Python and the shared tools.
Use all words with first bit one through length 13 (9 with --quick).
The exact integer and rational checks take about 15 seconds on a busy host. They test no limiting law.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, prod

from tools import Checker, evidence_parser


def numerator(word: int) -> int:
    """Evaluate the forward affine numerator by its one positions."""
    value = 0
    while word:
        low = word & -word
        value = 3 * value + low
        word -= low
    return value


def class_law(checker: Checker, limit: int) -> None:
    """Build all translates, including prefixes shorter than the omission count."""
    projections = mixed = changes = 0
    for r in range(limit + 1):
        previous = {}
        for t in range(1, limit + 1):
            high = 1 << (t - 1)
            groups = defaultdict(list)
            for word in range(1, 1 << t, 2):
                a = word.bit_count()
                value = numerator(word)
                modulus = 3 ** max(0, a - r)
                groups[a, value % modulus].append((word, value))
                if a > r:
                    erased = word
                    for _ in range(r):
                        erased &= erased - 1
                    if (numerator(erased) - value) % modulus or (erased ^ word) & high:
                        raise ArithmeticError(f'erasure at {(r, t, word)}')
                    projections += 1
            current = {}
            for (a, _), group in groups.items():
                modulus = 3 ** max(0, a - r)
                scale = 3 ** max(0, r - a)
                values = {b for _, b in group}
                if len(values) != len(group):
                    raise ArithmeticError(f'collision at {(r, t, group)}')
                split = group[0][0] < high <= group[-1][0]
                mixed += 0 < r < a and split
                # Changing the reference word translates the whole difference set.
                for word, value in (group[0], group[-1]) if split else (group[0],):
                    offsets = {(value - b) // modulus * scale for b in values}
                    if (
                        len(offsets) != len(group)
                        or 0 not in offsets
                        or any(j % 2 for j in offsets)
                    ):
                        raise ArithmeticError(f'offsets at {(r, t, word)}')
                    if t > 1:
                        prior, divisor, factor = previous[word % high]
                        center = numerator(word % high)
                        old = {(center - b) // divisor * factor for b in prior}
                        if not old <= offsets or (old != offsets) != split:
                            raise ArithmeticError(f'increment at {(r, t, word)}')
                        changes += old != offsets
                for word, _ in group:
                    current[word] = (values, modulus, scale)
            previous = current
    checker.check('projections with and without split classes', projections > mixed > 0)
    checker.check('strict growth of translate sets', changes > 0)
    print(
        f'{projections} projections, {mixed} mixed omitted classes, {changes} changes at representatives'
    )


def likelihoods(checker: Checker, limit: int) -> None:
    """Compare prefix counts, product ratios and the derivative correction."""
    tested = 0
    for s in range(2, limit + 1):
        for n in range(1, s):
            words = [w for w in range(1, 1 << s, 2) if w.bit_count() == n]
            p = Fraction(n, s)
            q = 1 - p
            for t in range(1, s + 1):
                counts = Counter(w % (1 << t) for w in words)
                for a in range(t):
                    b = t - 1 - a
                    u = range(1, a + 1)
                    v = range(b)
                    w = range(1, t)
                    mass = p**a * q**b
                    ratio = prod(1 - Fraction(i, n) for i in u)
                    ratio *= prod(1 - Fraction(i, s - n) for i in v)
                    ratio /= prod((1 - Fraction(i, s) for i in w), start=Fraction(1))
                    actual = counts[(1 << (a + 1)) - 1]
                    if mass * ratio != Fraction(actual, len(words)):
                        raise ArithmeticError(f'prefix likelihood at {(s, n, t, a)}')
                    first = sum(w) - sum(u) / p - sum(v) / q
                    derivatives = []
                    for k in (1, 2):
                        derivatives.append(
                            sum(
                                (-1) ** j
                                * comb(b, j)
                                * comb(a + j, k)
                                * p ** (a + j - k)
                                for j in range(b + 1)
                                if a + j >= k
                            )
                        )
                    if first * mass != -q * (derivatives[0] + p * derivatives[1]):
                        raise ArithmeticError(f'forced derivative at {(s, n, t, a)}')
                    tested += 1
    checker.check('sampling without replacement and first correction', tested > 0)
    print(f'{tested} likelihood and derivative comparisons')


def main() -> int:
    """Run finite comparisons with the stated cutoff."""
    args = evidence_parser(__doc__).parse_args()
    limit = 9 if args.quick else 13
    checker = Checker()
    class_law(checker, limit)
    likelihoods(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
