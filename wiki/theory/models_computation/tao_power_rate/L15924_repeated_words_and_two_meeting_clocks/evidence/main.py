"""Check repeated exits, delay exclusions and early visits.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15924_repeated_words_and_two_meeting_clocks/evidence/main.py
from the repository root. Use --quick for shorter residue blocks.
Both modes run the complete finite exclusions in Sections 5 and 6.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def path(x: int, length: int) -> tuple[int, str]:
    """Return the ordinary endpoint and its chronological departure bits."""
    bits = []
    for _ in range(length):
        bits.append(str(x % 2))
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, ''.join(bits)


def zeros(z: int) -> tuple[int, int]:
    """Count calls and solutions to (1) with first zero at position zero."""
    def visit(j: int, i: int, residual: int) -> tuple[int, int]:
        # The residual and next term are scaled by 3^(i+4).
        if j > z:
            return 1, int(residual == 0)
        if residual <= 0:
            return 1, 0
        calls, hits = 1, 0
        term = 3 ** (j + 3) * 2**i
        while (2 ** (z - j + 1) - 1) * term >= residual:
            if term <= residual:
                count, found = visit(j + 1, i + 1, 3 * (residual - term))
                calls += count
                hits += found
            term *= 2
            residual *= 3
            i += 1
        return calls, hits

    return visit(2, 1, 3 * (5 * 3**z - 81))


def signed_orbit(x: int) -> tuple[int, int]:
    """Return the minimum cycle site and the number of halvings to first repeat."""
    seen = {}
    halvings = 0
    while x not in seen:
        seen[x] = len(seen)
        halvings += x % 2 == 0
        x = (3 * x - 1 if x % 2 else x) // 2
    return min(list(seen)[seen[x]:]), halvings


def shifted(y: Fraction) -> tuple[str, list[Fraction]]:
    """Compute literal bits and prefix sums for the shifted site y."""
    bits = ''
    sums = [Fraction(0)]
    for i in range(13):
        if y.numerator % 2:
            sums.append(sums[-1] + Fraction(2**i, 3 ** bits.count('1')))
            bits += '0'
            y = (y + 1) / 2
        else:
            sums.append(sums[-1])
            bits += '1'
            y = 3 * y / 2
    return bits, sums


def exclusions(checker: Checker) -> None:
    """Reproduce the six exhaustive searches and the signed anchor reductions."""
    searches = [zeros(z) for z in range(1, 7)]
    checker.check('calls and solutions', searches == [(n, 0) for n in (1, 1, 4, 14, 15, 6)])
    paths = [signed_orbit(5 * 3**i + 1) for i in range(5)]
    checker.check('hits of one', paths[:2] == [(1, 3), (1, 4)])
    checker.check('other cycles', [a for a, _ in paths[2:]] == [17, 17, 5])
    u = -3 - 4 * Fraction(2, 3) ** 8
    source, sums = shifted(u)
    donor, costs = shifted(3 * u)
    checker.check('two words', (source, donor) == ('0011111111011', '0110110110000'))
    checker.check('remaining source sum', sums[13] + Fraction(2**13 * 8, 3**10 * 11) < 4)
    checker.check('last two donor sums', costs[12:] == [Fraction(5537, 729), Fraction(9633, 729)])
    checker.check('prefix exclusions', all(costs[i] != 3 * sums[i] for i in range(1, 14)))


def repeats(checker: Checker, size: int) -> None:
    """Check actual repetitions and full residue blocks in either parity."""
    examples = [('1', -1, 1, 1, 1), ('110', -5, 1, 1, 1), ('1110', -19, 11, 19, 5)]
    for word, a, den, b, period in examples:
        g = word.count('1') * period
        factor = 3 ** (2 * g) - 1
        step = factor & -factor
        literal = True
        for parity in (0, 1):
            exits = []
            for i in range(size):
                r = (2 + parity + 2 * i) * period
                x = (a + b * 2 ** (r * len(word))) // den
                end, bits = path(x, r * len(word))
                literal &= bits == word * r
                literal &= end * den == a + b * 3 ** (r * word.count('1'))
                exits.append(end)
            residues = {(z - exits[0]) % (size * step) for z in exits}
            checker.check(f'{word} parity {parity}', residues == set(range(0, size * step, step)))
        checker.check(f'{word} literal exits', literal)


def successful(u: int, n: int) -> bool:
    """Compare both endpoints and adjusted counts after n steps."""
    a, left = path(u, n)
    b, right = path(3 * u + 1, n)
    return a == b and left.count('1') == right.count('1') + 1


def blocks(checker: Checker, n: int) -> None:
    """Compare five run classes to the fair pair and check the first sharp match."""
    size = 2**n
    fair = sum(successful(i, n) for i in range(1, size + 1))
    for k, first in enumerate((7, 1, 13, 53, 37)):
        start = first + 5 * 2 ** (k + 3)
        residues = set()
        hits = 0
        valid = True
        for i in range(size):
            r = start + i * 2 ** (k + 2)
            q = 9**r
            u, left = path(q - 5, 5 + k)
            v, right = path(3 * q - 1, 5 + k)
            valid &= left == '0010' + '1' * k + '0' and right == '0100' + '1' * k + '0'
            valid &= v == 3 * u + 1 and u % 2 == 1 - i % 2
            residues.add(u % size)
            hits += successful(u, n)
        checker.check(f'run {k} sampling', valid and len(residues) == size and hits == fair)
        q = 9**start
        dates = [t for t in range(7 + k) if path(q - 5, t)[0] == path(3 * q - 1, t)[0]]
        checker.check(f'run {k} meeting', dates == [k + 6])


def guards(checker: Checker) -> None:
    """Check one full ternary period per precision and the actual smaller visitor."""
    for h, first in enumerate((85, 247, 733, 733, 9481), 6):
        period = 3 ** (h - 2)
        guard = [r for r in range(1, 2 * period, 2) if pow(8, r + 1, 3**h) == 37]
        checker.check(f'guard {h}', guard == [first])
        x = 8**first - 5
        z = (8 * x + 3) * 2**h // 3**h - 1
        expected = (path(x, 1)[0], '1' * h + '0100')
        checker.check(f'visit {h}', 0 < z < x and path(z, h + 4) == expected)


def main() -> int:
    """Run the finite proof checks and sample two progression lengths."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    exclusions(checker)
    repeats(checker, 4 if args.quick else 16)
    blocks(checker, 3 if args.quick else 6)
    guards(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
