"""Check the tripling reduction and common endpoints by integer arithmetic.

At the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence/main.py
Both modes take a few seconds or less with the repository tools. Both
check every affine class from x = 2. Full mode checks 0 <= j <= 12,
1 <= s <= 256, 1 <= n <= 32 and the first twelve inverse levels.
Quick mode reduces the ranges. Neither test assigns basin labels.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def walk(x: int, t: int) -> tuple[int, int]:
    """Return the endpoint and odd count, continuing through one."""
    odds = 0
    for _ in range(t):
        odds += x % 2
        x = step(x)
    return x, odds


def affine_step(pair: tuple[int, int]) -> tuple[int, int]:
    """Apply one branch to slope times t plus intercept for all t >= 0."""
    a, b = pair
    if a % 2:
        raise ArithmeticError(('varying parity', pair))
    return (3 * a // 2 if b % 2 else a // 2), step(b)


def table(check: Checker) -> None:
    """Prove the orbit relations coefficient by coefficient."""
    counts = [0] * 5
    for r in range(2, 14):
        x = (12, r)
        if r % 2 == 0:
            row = 0
            y = (6, r // 2)
            valid = affine_step(x) == y
        elif r % 4 == 1:
            row = 1
            y = (9, (3 * r + 1) // 4)
            valid = affine_step(affine_step(x)) == y
        elif r % 3 == 2:
            row = 2
            y = (8, (2 * r - 1) // 3)
            valid = affine_step(y) == x
        elif r % 3 == 0:
            row = 3
            y = (4, r // 3)
            valid = y[1] % 2 == 1 and (3 * y[0], 3 * y[1]) == x
        else:
            row = 4
            y = (6, (r + 1) // 2)
            a, b = 8, (2 * r + 1) // 3
            valid = (
                r == 7
                and b % 2 == 1
                and b < r
                and (3 * a, 3 * b) == (24, 2 * r + 1)
                and affine_step(affine_step((a, b))) == y
                and affine_step((9 * a, 9 * b))
                == tuple(4 * v for v in affine_step(affine_step(x)))
            )
        if not valid or not all(0 < 5 * v <= 4 * w for v, w in zip(y, x)):
            raise ArithmeticError(('table', row, x, y))
        counts[row] += 1
    print('residue classes in table order', counts)
    check.check('twelve classes from x = 2', counts == [6, 3, 1, 1, 1])


def endpoints(
    check: Checker, max_j: int, max_s: int, max_n: int, expected: tuple[int, int, int]
) -> None:
    """Compare both paths with the formulas, including both cycle phases."""
    plus = phase_two = minus = 0
    for j in range(max_j + 1):
        for s in range(1, max_s + 1):
            y, odds = walk(s, 2 * j)
            if y not in (1, 2):
                continue
            for n in range(1, max_n + 1):
                left = walk(4 ** (j + 1) * n + s, 2 * j + 2)
                right = walk(4**j * (3 * n) + s, 2 * j)
                end = 3 ** (odds + 1) * n + y
                if left != (end, odds + 1) or right != (end, odds):
                    raise ArithmeticError(('positive offset', j, s, n))
                if s == 1 and n % 2 and step(end) != step(3**j * n):
                    raise ArithmeticError(('tripling sequence', j, n))
                plus += 1
                phase_two += y == 2
        for n in range(1, max_n + 1):
            left = walk(2 ** (j + 1) * n - 1, j + 1)
            right = walk(2**j * (3 * n) - 1, j)
            end = 3 ** (j + 1) * n - 1
            if left != (end, j + 1) or right != (end, j):
                raise ArithmeticError(('negative offset', j, n))
            minus += 1
    totals = (plus, phase_two, minus)
    print('positive pairs, those ending s at two, negative pairs', totals)
    check.check('staggered endpoints and odd counts', totals == expected)


def levels(check: Checker, depth: int) -> None:
    """Check the construction, separation, and common endpoints."""
    layer = {1}
    seen = set()
    for k in range(1, depth + 1):
        children = set()
        for y in layer:
            for h in range(1, 7):
                if 2**h * y % 9 in (4, 7):
                    s = 2 ** (6 - h) * ((2**h * y - 1) // 3)
                    if not (s > 0 and s % 3 and walk(s, 6) == (y, 1)):
                        raise ArithmeticError(('child', k, y, h, s))
                    children.add(s)
        if len(children) != 2**k or children & seen or 3**k * max(children) >= 64**k:
            raise ArithmeticError(('level', k))
        if k == 1:
            check.check('first two offsets', children == {16, 20})
        for s in children:
            if walk(s, 6 * k) != (1, k):
                raise ArithmeticError(('odd count at one', k, s))
            for j in (3 * k, 3 * k + 1):
                for n in (1, 7):
                    left = walk(4 ** (j + 1) * n + s, 2 * j + 2)
                    right = walk(4**j * (3 * n) + s, 2 * j)
                    q = j - 2 * k
                    end = 3 ** (q + 1) * n + 1
                    if left != (end, q + 1) or right != (end, q):
                        raise ArithmeticError(('common endpoint', k, j, n, s))
                    if step(end) != step(3**q * n):
                        raise ArithmeticError(('common label', k, j, n, s))
        seen.update(children)
        layer = children
    print('distinct offsets, common endpoint pairs', len(seen), 4 * len(seen))
    check.check(
        'distinct offsets through all levels', len(seen) == 2 ** (depth + 1) - 2
    )


def main() -> int:
    """Select the finite ranges."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    table(check)
    if args.quick:
        print('quick ranges j <= 4, s <= 32, n <= 4 and levels 1 to 5')
        endpoints(check, 4, 32, 4, (184, 92, 20))
        levels(check, 5)
    else:
        print('full ranges j <= 12, s <= 256, n <= 32 and levels 1 to 12')
        endpoints(check, 12, 256, 32, (31136, 15872, 416))
        levels(check, 12)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
