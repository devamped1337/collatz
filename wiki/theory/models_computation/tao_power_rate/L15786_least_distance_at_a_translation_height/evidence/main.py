"""Check rational restarts, conditional laws and approximation records.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/main.py
from the repository root with Python and the shared tools.
The full check takes a few seconds. Use --quick for smaller ranges.
These finite identities do not prove the limiting estimates.
"""

from __future__ import annotations

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def word(numerator: int, denominator: int, length: int) -> tuple[int, int]:
    """Keep an odd denominator throughout the shortcut iteration."""
    bits = 0
    for i in range(length):
        if numerator % 2:
            bits |= 1 << i
            numerator = 3 * numerator + denominator
        numerator //= 2
    return bits, numerator


def count(x: int) -> int:
    """Count odd inputs in four steps."""
    return word(x, 1, 4)[0].bit_count()


def restarts(checker: Checker, depth: int, bound: int) -> None:
    """Compare signed gap laws before and after each common prefix."""
    samples = classes = positive = negative = 0
    for d in range(1, depth + 1):
        period = 16 << d
        prefixes = [word(x, 1, d) for x in range(period)]
        for b in range(bound + 1):
            denominator = 3**b
            for c in (-5, -3, -1, 1, 3, 5):
                shift = c << d
                lift = shift * pow(denominator, -1, period) % period
                observed = Counter()
                for x, (bits, site) in enumerate(prefixes):
                    p = bits.bit_count()
                    other, end = word(x * denominator + shift, denominator, d)
                    if other != bits or end - site * denominator != c * 3**p:
                        raise ArithmeticError(f'prefix {d, b, c, x}')
                    tail, _ = word(end, denominator, 4)
                    if bits + (tail << d) != word(x + lift, 1, d + 4)[0]:
                        raise ArithmeticError(f'word lift {d, b, c, x}')
                    observed[p, tail.bit_count() - count(site)] += 1
                    samples += 1
                expected = Counter()
                for p in range(d + 1):
                    delta = c * pow(3, p - b, 16) % 16
                    for u in range(16):
                        expected[p, count(u + delta) - count(u)] += comb(d, p)
                    negative += p < b
                    positive += p > b
                    classes += 1
                if observed != expected:
                    raise ArithmeticError(f'conditional law {d, b, c}')
    checker.check('binary lifts', samples == 96 * (bound + 1) * ((2 << depth) - 2))
    checker.check('prefix classes', classes == 3 * (bound + 1) * depth * (depth + 3))
    checker.check('both exponent signs', min(positive, negative) > 0)
    print(f'{samples} starts, {classes} prefix count classes')


def records(checker: Checker, limit: int) -> None:
    """Track nearest integers for the unperturbed and perturbed tests."""
    pairs = equal = nonzero = boundary = 0
    for k in range(1, limit + 1):
        for v in range(-3, 4):
            for center in (2 * k, 2 * k + 1):
                previous = None
                for s in range(max(1, -v), 17):
                    den = 2 * 4**s
                    num = center * 3 ** (s + v)
                    m = (num + den // 2) // den
                    error = 16 * abs(num - m * den)
                    boundary += error == den
                    if error >= den:
                        previous = None
                        continue
                    if previous is not None:
                        pairs += 1
                        equal += 4 * m == 3 * previous
                        nonzero += m != 0
                    previous = m
    checker.check('constant rational records', equal == pairs)
    checker.check('zero and nonzero records', 0 < nonzero < pairs)
    checker.check('strict endpoint encountered', boundary > 0)
    print(f'{pairs} adjacent pairs, {nonzero} nonzero, {boundary} exact thresholds')


def main() -> int:
    """Exhaust the indicated branches at both cutoffs."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    depth, bound, limit = (4, 3, 64) if args.quick else (7, 5, 1024)
    restarts(checker, depth, bound)
    records(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
