"""Check two rises, guarded mergers and legal alternatives.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/evidence/main.py
from the repository root with Python and the shared tools.
The full check takes a few seconds. Use --quick for shorter words.
These finite identities give no global outgoing estimate.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product

from tools import Checker, evidence_parser


def rises(checker: Checker, limit: int) -> None:
    """Find the first exponent in each interval and execute both runs."""
    error = 16 * (Fraction(1, 2**18) + Fraction(8, 21 * 10**6))
    margin = Fraction(1601063, 10**8) - error
    checker.check('visitor margin', margin > Fraction('.0159'))
    for k in range(3, limit + 1):
        modulus = 2 ** (k + 1)
        solutions = [
            h
            for h in range(2 ** (k - 1), 2**k)
            if (5 * pow(3, h, modulus) + 1) % modulus == 0
        ]
        (h,) = solutions
        x = 5 * 2**h - 1
        for i in range(h + k - 1):
            numerator = 3 * x + 1
            divisor = numerator & -numerator
            if divisor != (4 if i == h - 1 else 2):
                raise ArithmeticError(f'wrong gap at {k}, {i}')
            x = numerator // divisor
        checker.check(
            f'two rises at {k}',
            h % 2 == 1 and 2**k * (x + 1) == 3 ** (k - 1) * (5 * 3**h + 1),
        )


def path(word: str, x: int) -> list[int]:
    """Follow every guard on the actual input."""
    sites = []
    for letter in word:
        if letter == 'E' and x % 2 == 0:
            x //= 2
        elif letter == 'O' and x % 2 == 1:
            x = (3 * x + 1) // 2
        elif letter == 'P' and x % 6 == 5:
            x = (3 * x - 5) // 2
        else:
            raise ArithmeticError(f'illegal {letter} at {x}')
        sites.append(x)
    return sites


def mergers(checker: Checker, limit: int) -> None:
    """Test three starts in each progression."""
    mass = Fraction(0)
    for k in range(limit + 1):
        modulus = 2 ** (k + 4)
        target = 2 ** (k + 2) * 3 ** (k + 1)
        base = (1 + target) * pow(3, -1, modulus) % modulus
        (first,) = [x for x in range(base, 3 * modulus, modulus) if x % 6 == 5]
        mass += Fraction(6, 3 * modulus)
        for j in range(3):
            x = first + 3 * j * modulus
            v = 3 * x - 1
            left = path('OP' + 'O' * k + 'EE', x)
            right = path('PE' + 'O' * k + 'EO', x)
            if v & -v != 2 ** (k + 2) or (v - target) % modulus:
                raise ArithmeticError(f'wrong residue at {k}, {j}')
            if [a == b for a, b in zip(left, right)] != [False] * (k + 3) + [True]:
                raise ArithmeticError(f'wrong meeting at {k}, {j}')
        tail = Fraction(1, 2 ** (k + 3))
        checker.check(f'density through {k}', mass + tail == Fraction(1, 4))


def numerator(word: str) -> int:
    """Return the constant numerator over two to the word length."""
    value = 0
    for i, letter in enumerate(word):
        if letter != 'E':
            value = 3 * value + (1 if letter == 'O' else -5) * 2**i
    return value


def possible(word: str) -> bool:
    """Reject only violations forced by trits after an odd output."""
    trit = None
    for letter in word:
        if letter == 'E':
            if trit is not None:
                trit = 3 - trit
        else:
            if letter == 'P' and trit == 1:
                return False
            trit = 2
    return True


def alternatives(checker: Checker, limit: int) -> None:
    """Enumerate every word of the same slope as each prefix and suffix."""
    checker.check(
        'illegal unguarded identity',
        numerator('POOEE') == numerator('OEPEO') and not possible('OEPEO'),
    )
    total = 0
    for k in range(limit + 1):
        word = 'OP' + 'O' * k + 'EE'
        for target in (word[:-1], word[1:]):
            matches = []
            n = len(target)
            for evens in combinations(range(n), target.count('E')):
                for odds in product('OP', repeat=n - len(evens)):
                    total += 1
                    letters = iter(odds)
                    test = ''.join(
                        'E' if i in evens else next(letters) for i in range(n)
                    )
                    if numerator(test) == numerator(target) and possible(test):
                        matches.append(test)
            checker.check(f'unique {target}', matches == [target])
    print(f'{total} words of the prescribed slopes')


def main() -> int:
    """Run the finite tests with integer or rational arithmetic."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    rises(checker, 7 if args.quick else 12)
    mergers(checker, 10 if args.quick else 64)
    alternatives(checker, 4 if args.quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
