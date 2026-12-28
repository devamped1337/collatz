"""Check shifted bridge classes, overlaps, competition, and the three lifts.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence/main.py
Use --quick for the smaller ranges. Both modes take a few seconds or less.
The driver uses integers, rational numbers, and tools. Finite tests of the proof do not bound
asymptotic losses, survival probabilities, or the unbounded gaps.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import accumulate, combinations, pairwise
from math import comb

from tools import Checker, evidence_parser

Word = tuple[int, ...]


def lists(length: int, total: int) -> list[Word]:
    """Enumerate compositions by their partial sums."""
    return [
        tuple(y - x for x, y in pairwise((0, *cuts, total)))
        for cuts in combinations(range(1, total), length - 1)
    ]


def numerator(word: Word) -> int:
    """Return 2^H times the offset."""
    result = 0
    for j, gap in enumerate(word):
        result = (result << gap) + 3**j
    return result


def shifted(check: Checker, k: int) -> tuple[int, list[Word]]:
    """Test the terminal shift before trimming against competing classes."""
    a = k.bit_length() - 1
    r = a * a
    n = k - r
    left = (3**n).bit_length()
    right = (3**r).bit_length() - a
    first = [
        w
        for w in lists(n, left)
        if all(1 << u >= 3**i for i, u in enumerate(accumulate(w), 1))
    ]
    last = [
        w
        for w in lists(r, right)
        if all(1 << u <= 3**i for i, u in enumerate(accumulate(reversed(w)), 1))
    ]
    check.check(
        f'rotation before the shift at {k}', n * len(first) >= comb(left - 1, n - 1)
    )
    check.check(
        f'rotation after the shift at {k}', r * len(last) >= comb(right - 1, r - 1)
    )
    words = [x + y for x in first for y in last]
    for w in words:
        above = all(1 << (u + a) >= 3**i for i, u in enumerate(accumulate(w), 1))
        check.check(f'height and weight of {w}', above and 8 * 3**k >= k << sum(w))

    # The newest gaps enter on the left of the reversed reading.
    for j in range(1, k + 1):
        shared = {w[: k - j] for w in words}
        fresh = [sum(w[:j]) for w in words if w[j:] in shared]
        if k == 5 and j == 2:
            check.check('two fresh gaps, three shared', bool(fresh))
        check.check(f'overlap {k}, {j}', all(1 << u <= 4 * 3**j for u in fresh))
    return n, words


def competition(check: Checker, k: int, n: int, words: list[Word]) -> None:
    """Check the cut at a maximum against every short competitor."""
    modulus = 3**k
    classes = {numerator(w) * pow(2, -sum(w), modulus) % modulus for w in words}
    changed_total = False
    split = False
    for total in range(k, 2 * k + 3):
        seen = set()
        for w in lists(k, total):
            offset = numerator(w)
            seen.add(offset)
            v = offset * pow(2, -total, modulus) % modulus
            if v not in classes:
                continue
            changed_total |= total != sum(words[0])
            # Scale all weights by the same denominator.
            weights = [3**i << (total - u) for i, u in enumerate(accumulate(w), 1)]
            peak = max(weights[n:])
            if peak <= 1 << total:
                continue
            split = True
            i = k - weights[::-1].index(peak)
            length = k - i
            prefix, tail = w[:i], w[i:]
            residual = ((v << sum(prefix)) - numerator(prefix)) // (3**i)
            check.check(
                f'suffix class {w}',
                (residual << sum(tail)) % (3**length) == numerator(tail) % (3**length),
            )
            check.check(f'suffix size {w}', 3 * numerator(tail) <= length << sum(tail))
        check.check(
            f'injective packing {k}, {total}', len(seen) == comb(total - 1, k - 1)
        )
    check.check(f'competing totals and split at {k}', changed_total and split)


def lifts(check: Checker, k: int) -> None:
    """Compare the row at exponent one with all three odd arguments."""
    modulus = 3**k
    c = {x: 1 + (7 * x + 2) % modulus for x in range(2, modulus, 3)}
    f = [
        0 if x % 3 == 0 else 2 * c[x] if x % 3 == 2 else c[2 * x % modulus]
        for x in range(modulus)
    ]
    for m in c:
        # Scale the program by four and use f at twice its normal size.
        values = [
            f[2 * m % modulus] + 3 * f[((2 * y - 1) // 3) % modulus]
            for y in (m, m + modulus, m + 2 * modulus)
        ]
        row = c[4 * m % modulus]
        if m % 9 != 5:
            index = (4 * m - 2) // 3 if m % 9 == 2 else (2 * m - 1) // 3
            minimum = min(c[(index + t * (modulus // 3)) % modulus] for t in range(3))
            row += (3 if m % 9 == 2 else 6) * minimum
        check.check(f'three lifts {k}, {m}', min(values) == row)


def memory(check: Checker, b: int, k: int) -> None:
    """Project an initially dependent binary and ternary law after b+k+1 steps."""
    modulus = 3 ** (k + 1)
    binary = 2 << b
    period = 2 * (modulus // 3)
    # Form R_(k+1) forward on ternary residues, starting at zero.
    law = [Q(1)] + [Q(0)] * (modulus - 1)
    for _ in range(k + 1):
        result = [Q(0)] * modulus
        for g in range(1, period + 1):
            weight = Q(1 << (period - g), (1 << period) - 1)
            scale = pow(2, -g, modulus)
            for z, mass in enumerate(law):
                result[(3 * z + 1) * scale % modulus] += weight * mass
        law = result

    # Pull back densities. For g>b the binary argument has stabilized.
    f = {
        (x, y): Q(1 + x * (y % (modulus // 3)))
        for x in range(1, binary, 2)
        for y in range(modulus)
    }
    mean = sum(f.values()) / len(f)
    for _ in range(b + k + 1):
        # Division by three needs the next output trit. Average over its
        # three lifts, which run over all lifts of the parent residue.
        short = modulus // 3
        projected = {
            (x, y): sum(f[x, y + j * short] for j in range(3)) / 3
            for x in range(1, binary, 2)
            for y in range(short)
        }
        result = dict.fromkeys(f, Q(0))
        for g in range(1, b + period + 1):
            weight = Q(3, 1 << g)
            if g > b:
                weight *= Q(1 << period, (1 << period) - 1)
            for x, y in f:
                z, rem = divmod((y << g) - 1, 3)
                if not rem:
                    parent = ((x << g) - 1) * pow(3, -1, binary) % binary
                    result[x, y] += weight * projected[parent, z % short]
        f = result
    marginal = [
        sum(f[x, y] for x in range(1, binary, 2)) / (1 << b) for y in range(modulus)
    ]
    check.check(f'fresh gaps {b}, {k}', marginal == [mean * modulus * p for p in law])


def main() -> int:
    """Check both rotation constraints and all selected row comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for k in (5, 6) if args.quick else (5, 6, 7, 10, 12, 14):
        n, words = shifted(check, k)
        if k <= 7:
            competition(check, k, n, words)
        print(f'{k} gaps, {len(words)} shifted lists before exclusions')
    for k in range(2, 4 if args.quick else 7):
        lifts(check, k)
    for b, k in ((1, 1),) if args.quick else ((1, 1), (2, 2), (3, 1)):
        memory(check, b, k)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
