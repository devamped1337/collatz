"""Check the exact finite identities behind the natural extension of the shortcut.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/evidence/main.py
The run takes a few seconds, and --quick shortens the words.

A past is read from its most recent letter. For a word w = w_1...w_n the map
g_w = g_{w_1} o ... o g_{w_n} is stored as (J, n, N) with
g_w(x) = (3^J x + N)/2^n. All arithmetic is on integers and fractions.
The program checks

- that distinct words give distinct affine maps, and that the parities of the
  backward orbit of zero under g_w^(-1) spell w from its last letter;
- the closed formula for g_w(0) as a sum over the ones of w;
- that n steps of the skew product prepend the n forward parities of x to the
  past, and that the inverse formula undoes a step given its parity;
- that one step carries residues modulo 2^(m+1) with pasts of length n
  bijectively to residues modulo 2^m with pasts of length n + 1;
- that the two branches do not commute and the signs of the three drifts;
- that 10001 and 00111, continued by zeros, have the same value 19/32, and that
  no two shorter words ending in a one share a value.

Almost sure recovery of the past is a limit statement and is not tested here.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

Word = tuple[int, ...]
Affine = tuple[int, int, int]


def shortcut(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def branch(e: int, x: Fraction) -> Fraction:
    """Apply g_e."""
    return (3 * x + 1) / 2 if e else x / 2


def unbranch(e: int, y: Fraction) -> Fraction:
    """Apply the inverse of g_e."""
    return (2 * y - 1) / 3 if e else 2 * y


def affine(w: Word) -> Affine:
    """Return (J, n, N) with g_w(x) = (3^J x + N)/2^n."""
    ones, length, numerator = 0, 0, 0
    for e in reversed(w):
        numerator = 3 * numerator + 2**length if e else numerator
        ones += e
        length += 1
    return ones, length, numerator


def at_zero(w: Word) -> Fraction:
    """Return g_w(0), the common value of the past w000..."""
    _, length, numerator = affine(w)
    return Fraction(numerator, 2**length)


def series(w: Word) -> Fraction:
    """Return the sum of b_i 3^(k_i - 1)/2^i over the word."""
    total, ones = Fraction(0), 0
    for i, e in enumerate(w, start=1):
        if e:
            total += Fraction(3**ones, 2**i)
            ones += 1
    return total


def check_words(chk: Checker, n_max: int) -> None:
    """Check freeness, the reading of a word from its map, and the series."""
    maps: set[Affine] = set()
    count, spelled, summed = 0, True, True
    for n in range(1, n_max + 1):
        for w in product((0, 1), repeat=n):
            count += 1
            maps.add(affine(w))
            summed &= series(w) == at_zero(w)
            z = Fraction(0)
            for e in w:
                z = unbranch(e, z)
            letters = []
            for _ in range(n):
                e = z.numerator % 2
                letters.append(e)
                z = branch(e, z)
            spelled &= z == 0 and tuple(reversed(letters)) == w
    chk.check(
        f'{count} words of length at most {n_max} give distinct maps',
        len(maps) == count,
    )
    chk.check('parities of g_w^(-1)(0) spell w from its last letter', spelled)
    chk.check('g_w(0) equals the sum over the ones of w', summed)


def check_step(chk: Checker, steps: int, length_max: int) -> None:
    """Check the action of the skew product on a point and its past."""
    prepends, undone = True, True
    for x0 in range(-40, 41):
        for length in range(length_max + 1):
            for w in product((0, 1), repeat=length):
                x, value, past = x0, at_zero(w), w
                for _ in range(steps):
                    e = x % 2
                    before = (Fraction(x), value)
                    x, value, past = shortcut(x), branch(e, value), (e, *past)
                    undone &= before == (unbranch(e, Fraction(x)), unbranch(e, value))
                prepends &= value == at_zero(past)
    chk.check('each step prepends the current parity to the past', prepends)
    chk.check('the inverse formula undoes each step given its parity', undone)


def check_residues(chk: Checker, m_max: int, length_max: int) -> None:
    """Check the measure preserving bijection on residues and finite pasts."""
    good = True
    for m in range(1, m_max + 1):
        for length in range(length_max + 1):
            images = {
                (shortcut(x) % 2**m, (x % 2, *w))
                for x in range(2 ** (m + 1))
                for w in product((0, 1), repeat=length)
            }
            good &= len(images) == 2 ** (m + length + 1)
    chk.check(
        'one step is a bijection from residues and pasts to one longer past', good
    )


def check_hypotheses(chk: Checker) -> None:
    """Check the two exact inputs of the boundary theorem."""
    chk.check('g_0 g_1 differs from g_1 g_0', affine((0, 1)) != affine((1, 0)))
    # twice the real, ternary and binary drifts are ln(3/4), ln(1/3) and ln 4
    ones, length, _ = affine((0, 1))
    real = (branch(0, Fraction(1)) - branch(0, Fraction(0))) * (
        branch(1, Fraction(1)) - branch(1, Fraction(0))
    )
    chk.check(
        'the product of the two slopes is 3^J/2^n', real == Fraction(3**ones, 2**length)
    )
    ternary, binary = Fraction(1, 3**ones), Fraction(2**length)
    chk.check(
        'drifts are negative at infinity and three, positive at two, with sum zero',
        real < 1 and ternary < 1 and binary > 1 and real * ternary * binary == 1,
    )


def check_coincidence(chk: Checker, n_max: int) -> None:
    """Check the shortest pair of pasts with one value at both places."""
    left, right = (1, 0, 0, 0, 1), (0, 0, 1, 1, 1)
    chk.check(
        '10001 and 00111 have the value 19/32',
        at_zero(left) == at_zero(right) == Fraction(19, 32),
    )
    seen: dict[Fraction, Word] = {}
    pairs = []
    for n in range(1, n_max + 1):
        for head in product((0, 1), repeat=n - 1):
            w = (*head, 1)
            value = at_zero(w)
            if value in seen:
                pairs.append((seen[value], w))
            seen[value] = w
    chk.check(
        f'it is the only such pair through length {n_max}',
        len(pairs) == 1 and set(pairs[0]) == {left, right},
    )


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check the natural extension.').parse_args()
    chk = Checker()
    check_words(chk, 9 if args.quick else 13)
    check_step(chk, 6, 3 if args.quick else 6)
    check_residues(chk, 4 if args.quick else 7, 4 if args.quick else 6)
    check_hypotheses(chk)
    check_coincidence(chk, 5)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
