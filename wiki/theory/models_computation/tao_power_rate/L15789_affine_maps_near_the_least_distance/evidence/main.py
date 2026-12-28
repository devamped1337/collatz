"""Test the stopping loss and backward counts for affine pairs.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/main.py
at repository root. Both modes use exact integer arithmetic.
"""

from __future__ import annotations

from math import comb

from tools import Checker, evidence_parser


def trial(checker: Checker, m: int, d: int) -> None:
    """Use shifts z/9 and base residues x modulo 2^m."""
    q = m // 2
    target = 2 * sum(comb(q, i) * max(0, q - d - 2 * i) for i in range(q + 1))
    runs = positive = clipped = terminal = losses = 0
    for z in range(-10, 11):
        first = excess = loss = 0
        for x in range(1 << m):
            y, v = x, 9 * 3**d * x + z
            gap, moves, j = d, 0, 0
            word = mask = 0
            start = None
            for t in range(m + 1):
                a, b = y % 2, v % 2
                idle = t < m and gap == 0 and a == b
                if idle and start is None:
                    start = (t, max(0, 2 + d - j), v - 9 * y)
                if not idle and start is not None:
                    u, p, delta = start
                    w, rem = divmod(3**p * delta, 9 << (t - u))
                    if rem or ((w << t) - z) % 3**p:
                        raise ArithmeticError((m, d, z, x, start, t))
                    runs += 1
                    positive += p > 0
                    clipped += p == 0
                    terminal += t == m
                    start = None
                if t == m:
                    break
                if idle:
                    mask |= 1 << t
                else:
                    word |= b << t
                moves += a != b
                gap += b - a
                j += a
                y = (3 * y + 1 if a else y) // 2
                v = (3 * v + 9 if b else v) // 2

            # Recover the second input bit by bit, using the base on idle runs.
            y = x
            residue, count, offset = 0, 0, 0
            for t in range(m):
                bit = y % 2 if mask & (1 << t) else (word >> t) & 1
                lift = (3**count * residue + offset) >> t
                residue += ((bit - lift) % 2) << t
                if bit:
                    offset = 3 * offset + (1 << t)
                    count += 1
                y = (3 * y + 1 if y % 2 else y) // 2
            decoded = (9 * (residue - 3**d * x)) % (1 << m)
            if decoded != z % (1 << m):
                raise ArithmeticError((m, d, z, x, decoded))
            first += abs(gap) - d
            excess += 2 * max(0, -gap)
            if moves < q:
                remaining = q - moves
                ways = sum(
                    comb(remaining, i)
                    for i in range(remaining + 1)
                    if gap + 2 * i < remaining
                )
                loss += ways << moves

        # Multiply the conditional sign probabilities by 2^q.
        if first != excess or (target << m) - (first << q) > 2 * q * loss:
            raise ArithmeticError((m, d, z, first, excess, target, loss))
        losses += (target << m) > (first << q)

    print(f'm={m} d={d}  runs={runs} positive={positive} clipped={clipped}'
          f' terminal={terminal} losses={losses}')
    checker.check(f'degree {d} positive and zero trit depths', positive > 0 and clipped > 0)
    checker.check(f'degree {d} idle runs ending at the deadline', 0 < terminal < runs)
    checker.check(f'degree {d} strict stopping loss', losses > 0)


def main() -> int:
    """Enumerate every cylinder at one deadline for both degrees."""
    m = 7 if evidence_parser(__doc__).parse_args().quick else 9
    checker = Checker()
    for d in (1, 2):
        trial(checker, m, d)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
