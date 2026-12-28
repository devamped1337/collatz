"""Test exact mark products, adjacent shortening and the constants of the cover.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/evidence/main.py
from the repository root. Use --quick for starts through 256 instead of 2048.
The full integer checks take seconds. They do not test the clock hypotheses.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def step(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


@cache
def fixed(x: int) -> bool:
    """Test all possible drops of the tilted value, including ties."""
    y = x
    for i in range(1, 16 * x.bit_length() + 1):
        y = step(y)
        if y**16 << i < x**16:
            return False
    return True


def trace(x: int, targets: set[int]) -> list[int]:
    path = [x]
    while x not in targets and not fixed(x):
        x = step(x)
        path.append(x)
    return path


def readings(path: list[int]) -> tuple[int, int, Fraction]:
    t = len(path) - 1
    j = sum(x % 2 for x in path[:-1])
    return t - 2 * j, j, Fraction(path[0] * 3**j, path[-1] << t)


def samples(checker: Checker, limit: int) -> None:
    """Check the stopping selection even with an even designated site."""
    for target in (5, 8):
        targets = {target, 1}
        cuts = shortened = 0
        for x in range(1, limit + 1):
            path = trace(x, targets)
            clock, count, mark = readings(path)
            for i, site in enumerate(path):
                left, _, prefix = readings(path[: i + 1])
                right, _, suffix = readings(trace(site, targets))
                if left + right != clock or prefix * suffix != mark:
                    raise ArithmeticError(f'failed decomposition at {x}, cut {i}')
                cuts += 1
            if x % 2 == 0:
                continue
            other = trace(x + 1, targets)
            joined = any(
                a == b and readings(path[: i + 1])[1] == readings(other[: i + 1])[1]
                for i, (a, b) in enumerate(zip(path[:-1], other[:-1]))
            )
            if not joined:
                continue
            odd = (x + 1) // ((x + 1) & -(x + 1))
            shorter = trace(odd, targets)
            _, new_count, new_mark = readings(shorter)
            if not (
                shorter[-1] == path[-1]
                and len(shorter) < len(path)
                and new_count == count
                and new_mark - new_mark / odd <= mark - mark / x <= mark <= new_mark
            ):
                raise ArithmeticError(f'failed shortening at {x}, target {target}')
            shortened += 1
        checker.check(f'mark and clock cuts with {target}', cuts > limit)
        checker.check(f'nested intervals with {target}', shortened > 0)
        print(f'{target}: {cuts} cuts and {shortened} shorter witnesses')


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    samples(checker, 256 if args.quick else 2048)
    checker.check('odd fraction at a tilted minimum', 3**944 < 2**1500)
    checker.check('binary entropy bound', 2**977 * 59**590 * 41**410 > 100**1000)
    checker.check('clock after halving', 9**2 * 2 > 12**2)
    checker.check('empty terminal tail', 6**6 > 2 * 5**6)
    checker.check('geometric tail sum', 6**8 > 2 * 5**8)
    checker.check('central deadline', 3**5 < 2**8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
