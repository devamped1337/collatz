"""Check the integer lifts and parity tests in L16134.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence/main.py
Use exact integer and rational arithmetic. Allow a few seconds.
Add --quick for depths 5 through 7 instead of 5 through 10.
No asymptotic claim is tested.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def follow(x: Fraction, length: int) -> tuple[Fraction, int]:
    """Read a parity word in the ring of ternary rationals."""
    word = 0
    for i in range(length):
        bit = x.numerator % 2
        word |= bit << i
        x = (3 * x + 1) / 2 if bit else x / 2
    return x, word


def depth(t: int, check: Checker) -> tuple[int, int]:
    """Enumerate translated queries and their collisions at one date."""
    classes = defaultdict(list)
    centers = []
    width = 2**t
    for word in range(width):
        k = c = 0
        for i in range(t):
            if word >> i & 1:
                k += 1
                c = 3 * c + 2**i
        x = Fraction(-c, 3**k)
        residue = -c * pow(3**k, -1, width) % width
        check.check(
            f'inverse {t} {word}',
            follow(x, t) == (0, word) and follow(Fraction(residue), t)[1] == word,
        )
        centers.append((residue, k, c))
        classes[k, c % 3**k].append((word, c))

    seen = defaultdict(set)
    paired = multiple = 0
    for r, k, c in centers:
        sizes = []
        base = r + width * (10 * width)
        for j, b in ((2, 4), (1, 1)):
            d = 3**j * c + width * b
            power = 3 ** (k + j)
            copies = classes[k + j, d % power]
            sizes.append(len(copies))
            for word, offset in copies:
                shift = (d - offset) // power
                coord = r + shift
                seen[j, k, coord].add(r)
                for low in (0, 1):
                    start = base + low * width
                    u, _ = follow(Fraction(start), t)
                    actual = follow(Fraction(start + shift), t)
                    check.check(
                        f'query {r} {j} {word} {low}',
                        actual == (3**j * u + b, word),
                    )
        paired += min(sizes) >= 1
        multiple += min(sizes) >= 2
        if min(sizes):
            answers = []
            for low in (0, 1):
                u, _ = follow(Fraction(base + low * width), t)
                y, v = 9 * u + 4, 3 * u + 1
                answers.append(follow(y, 1)[0] != follow(v, 1)[0])
            check.check(f'vote {t} {r}', sum(answers) == 1)
    numerators = {r: c for r, _, c in centers}
    for (j, k, coord), residues in seen.items():
        keys = {numerators[r] % 3**k for r in residues}
        check.check(f'incidences {j} {k} {coord}', len(keys) == 1)
    return paired, multiple


def main() -> int:
    """Check the lifts and the number of centers with simultaneous copies."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    expected = [(5, 1), (11, 4), (19, 11), (42, 21), (85, 51), (186, 109)]
    if args.quick:
        expected = expected[:3]
    actual = [depth(t, check) for t in range(5, 5 + len(expected))]
    check.check('one and two copies of both forms', actual == expected)
    print('Centers with single and multiple tests', actual)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
