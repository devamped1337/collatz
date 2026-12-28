"""Check finite steps of L16160 on automatic value sets.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16160_automatic_value_sets/evidence/main.py

Allow a few seconds. Use --quick for shorter words and lower precisions.
The checks use Python integers and the repository harness, with no data files.

Check odd-base digit loops modulo powers of two, parity lifting and the two
bounds in the density estimate. Compare the four terms of the linear
representation on padded words with direct arithmetic for a test language.
No escaping orbit is known. These checks do not test the translation lemma,
the infinite limits or the state lower bound on an actual escape.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def iterate(x: int, n: int) -> tuple[int, int]:
    """Return the shortcut endpoint and departure word, earliest bit low."""
    word = 0
    for i in range(n):
        if x % 2:
            word += 1 << i
            x = 3 * x + 1
        x //= 2
    return x, word


def valuation(x: int) -> int:
    """Return the exponent of two in a positive integer."""
    return (x & -x).bit_length() - 1


def check_pumps(chk: Checker, quick: bool) -> None:
    """Repeat the same block twice per step after the leading digit 1."""
    bits = 5 if quick else 9
    for base in (3, 5, 7, 9, 15):
        for length in range(1, 3 if quick else 5):
            scale = base**length
            for block in (0, 1, scale - 1):
                # Append the suffix digit b-1. The coefficient of scale^(2n)
                # is b * (scale - 1 + block) / (scale - 1).
                h = (
                    valuation(scale**2 - 1)
                    + valuation(scale - 1 + block)
                    - valuation(scale - 1)
                )
                modulus = 1 << (h + bits)
                prefix = 1
                samples = set()
                for _ in range(1 << bits):
                    samples.add((base * prefix + base - 1) % modulus)
                    for _ in range(2):
                        prefix = (scale * prefix + block) % modulus
                low = (2 * base - 1) % (1 << h)
                expected = set(range(low, modulus, 1 << h))
                images = {iterate(x, h)[0] % (1 << bits) for x in samples}
                chk.check(
                    f'base {base}, length {length}, block {block}: '
                    f'full ball modulo 2^{h + bits} and all images modulo 2^{bits}',
                    samples == expected and images == set(range(1 << bits)),
                )


def check_density(chk: Checker, quick: bool) -> None:
    """Check the two counts through 2^n without assuming injectivity."""
    for n in range(1, 8 if quick else 14):
        size = 1 << n
        words = set()
        counts: Counter[int] = Counter()
        for x in range(1, size + 1):
            y, word = iterate(x, n)
            j = word.bit_count()
            words.add(word)
            counts[j] += 1
            if iterate(x + size, n) != (y + 3**j, word):
                chk.check(f'parity lift at n={n}, x={x}', False)
                return
            # Bound the actual affine correction after clearing 2^n.
            if not 0 <= size * y - 3**j * x <= 3**n - size:
                chk.check(f'endpoint correction at n={n}, x={x}', False)
                return
        chk.check(
            f'n={n}: parity bijection, lift, binomial counts and endpoint bound',
            words == set(range(size))
            and all(counts[j] == comb(n, j) for j in range(n + 1)),
        )
        large = sum(count for j, count in counts.items() if 5 * j > 3 * n)
        chk.check(
            f'n={n}: entropy bound on the strict upper tail',
            large**5 * (3**3 * 2**2) ** n <= 5 ** (5 * n),
        )


def member(x: int, base: int) -> bool:
    """Test the positive numerals with no consecutive zeros by division."""
    if x <= 0:
        return False
    while x:
        if x % (base * base) == 0:
            return False
        x //= base
    return True


def advance(state: int, digit: int) -> int | None:
    """Skip padding, then remember whether the last digit was zero."""
    # The canonical automaton uses a start state, two live states and
    # a dead state. Drop the dead state and skip padding in a fresh start
    # state 0. The old start is then unreachable. None kills a path.
    if digit:
        return 1
    if state == 2:
        return None
    return 0 if state == 0 else 2


def transformed(word: tuple[int, ...], base: int, d: int, e: int) -> int:
    """Sum the paths for 2x - dy = e by sparse integer row updates."""
    row = {(0, 0): 1}
    for digit in (0, *word):
        following: Counter[tuple[int, int]] = Counter()
        for (carry, state), weight in row.items():
            for output in range(base):
                r = base * carry + 2 * digit - d * output
                target = advance(state, output)
                if -2 < r < d and target is not None:
                    following[r, target] += weight
        row = following
    return sum(weight for (r, state), weight in row.items() if r == e and state)


def check_words(chk: Checker, quick: bool) -> None:
    """Compare all four terms separately, including on the empty word."""
    singleton = (1, 0, 1)
    for base, depth in ((2, 10), (3, 7), (5, 5), (6, 4), (10, 4)):
        if quick:
            depth = 3
        checked = 0
        for length in range(depth + 1):
            for word in product(range(base), repeat=length):
                x = 0
                state: int | None = 0
                matched = 0
                for digit in word:
                    x = base * x + digit
                    if state is not None:
                        state = advance(state, digit)
                    if matched == 0 and digit == 0:
                        continue
                    if 0 <= matched < len(singleton) and singleton[matched] == digit:
                        matched += 1
                    else:
                        matched = -1
                actual = (
                    state in (1, 2),
                    transformed(word, base, 1, 0),
                    transformed(word, base, 3, 1),
                    matched == len(singleton),
                )
                y, rem = divmod(2 * x - 1, 3)
                expected = (
                    member(x, base),
                    member(2 * x, base),
                    rem == 0 and member(y, base),
                    x == base**2 + 1,
                )
                if actual != expected:
                    chk.check(
                        f'base {base}, word {word}: four terms',
                        False,
                        f'got {actual}, expected {expected}',
                    )
                    return
                checked += 1
        chk.check(
            f'base {base}: all padded words through length {depth}',
            checked == (base ** (depth + 1) - 1) // (base - 1),
        )


def main() -> int:
    """Run the finite checks in the selected ranges."""
    args = evidence_parser(__doc__ or 'Check automatic value sets.').parse_args()
    chk = Checker()
    check_pumps(chk, args.quick)
    check_density(chk, args.quick)
    check_words(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
