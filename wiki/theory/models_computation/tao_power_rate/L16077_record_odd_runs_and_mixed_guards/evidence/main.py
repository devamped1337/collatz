"""Check the record criterion and ternary transfer for L16077.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16077_record_odd_runs_and_mixed_guards/evidence/main.py
Use integers and fractions with the repository evidence tools. Full mode
tests b below 20000 and words to depth ten. Quick mode uses 256 and
depth five. Allow a few seconds. The finite census uses orbit traces.
The word tests sample the transfer and do not prove an unbounded claim.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step, including at zero and one."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def records(limit: int) -> list[int]:
    """Extend the maximum of all earlier orbits to the next start."""
    result = []
    high = -1
    for b in range(limit):
        top = b
        while top % 2:
            top = step(top)
        if top > high:
            result.append(b)

        # The starts zero and one close up at zero and in the pair (1, 2).
        x = b
        for _ in range(1000):
            high = max(high, x)
            x = step(x)
            if x <= b:
                break
        else:
            raise ArithmeticError(f'unfinished orbit at {b}')
    return result


def transfer(b: int, t: int, reserve: int, depth: int) -> bool:
    """Compare all permitted inverse paths through depth at b and at n."""
    e = ((b + 1) & -(b + 1)).bit_length() - 1
    q = 3**reserve
    n = b + q * ((-1 - b) * pow(q, -1, 2**t) % 2**t + 2**t)
    x = n
    for _ in range(t):
        if x % 2 == 0:
            return False
        x = step(x)
    y = (b + 1) * Fraction(3, 2) ** t - 1
    stack = [(x, y, 0, 0)]
    while stack:
        m, value, length, odd = stack.pop()
        if value < b or m < n or m - value < n - b:
            return False
        if value.denominator != 2 ** max(t - e - length, 0):
            return False
        if length == depth:
            continue
        stack.append((2 * m, 2 * value, length + 1, odd))
        if odd < t + reserve:
            child = (2 * value - 1) / 3
            if (child.denominator % 3 != 0) != (m % 3 == 2):
                return False
            if m % 3 == 2:
                stack.append(((2 * m - 1) // 3, child, length + 1, odd + 1))
    return True


def main() -> int:
    """Test all record candidates and a legal descent outside the criterion."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth = (256, 5) if args.quick else (20000, 10)
    anchors = [0, 1, 3, 7, 15, 255]
    print(f'b < {limit}, t and inverse length through {depth}')
    check.check(f'complete record list below {limit}', records(limit) == anchors)
    for b in anchors:
        for t in range(depth + 1):
            for reserve in (0, 1, 3):
                check.check(f'{b}, {t}, {reserve}', transfer(b, t, reserve, depth))

    x = 2075
    word = ''
    for _ in range(12):
        word += str(x % 2)
        x = step(x)
    check.check('inverse letters outside the criterion', word[::-1] == '001011111011')
    check.check('smaller merger', 2075 < 2217 and x == step(2217))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
