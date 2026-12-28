"""Check alphabet rates, local lift sums, and a forward mark code.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16053_regular_lags_at_a_minimum/evidence/main.py
Use --quick for odd starts below 1024 in place of 8192. Both modes take
a few seconds with Python integers, fractions, and the repository tools.
These are finite comparisons and path tests. No nontrivial positive
cycle is known, and the asymptotic estimates are not tested.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations_with_replacement

from tools import Checker, evidence_parser


def logarithm(x: Q) -> tuple[Q, Q]:
    """Enclose ln(x) for x >= 1."""
    z = (x - 1) / (x + 1)
    low = sum((2 * z**j / j for j in range(1, 161, 2)), Q(0))
    return low, low + 2 * z**161 / (161 * (1 - z**2))


def check_rates(check: Checker) -> None:
    """Bound the two costs from above, using lower bounds for subtractions."""
    base = logarithm(Q(2))[0]
    for q, h in enumerate((86, 115, 130) + (140,) * 6, 2):
        x = Q(h, 1000)
        size = logarithm(Q(q))[1]
        entropy = x * logarithm(1 / x)[0] + (1 - x) * logarithm(1 / (1 - x))[0]
        cost = size - entropy - x * logarithm(Q(q - 1))[0]
        bound = Q('.319679') * q * base
        check.check(f'diagonal {q}', cost < bound)
        check.check(
            f'disagreements {q}', (1 + 2 * x - q * x**2 / (q - 1)) * size < 2 * bound
        )
    check.check('large alphabets', logarithm(Q(11))[1] < Q('.315') * 11 * base)
    check.check('example exponent', Q('.36') - Q('.96') * Q('.31968') == Q('.0531072'))


def path(start: int, steps: int) -> tuple[list[int], list[int]]:
    """Return the odd sites and cumulative halving counts."""
    x, e = [start], [0]
    for _ in range(steps):
        y = 3 * x[-1] + 1
        k = (y & -y).bit_length() - 1
        x.append(y >> k)
        e.append(e[-1] + k)
    return x, e


def local_checks(limit: int) -> tuple[int, int]:
    """Test past-to-present comparisons for both choices of alignment."""
    total = largest = 0
    for start in range(1, limit, 2):
        x, e = path(start, 17)
        for c in range(4, 14):
            for t in (2, 3, 4):
                if min(x[c - t : c + t + 1]) != x[c] or len(set(x[c : c + t + 1])) <= t:
                    continue
                rows = []
                for r in range(t + 1):
                    v = [e[i + r] - e[i] for i in range(c - t, c + 1)]
                    if max(v) - min(v) <= 1:
                        rows.append((r, v[-1] - min(v), v[-1] - max(v)))
                if len(rows) < 2:
                    continue
                total += 1
                largest = max(largest, len(rows))
                for k in (1, 2):
                    d = min(row[k] for row in rows)
                    y = [x[c + row[0]] << (row[k] - d) for row in rows]
                    sums = {u + v for u, v in combinations_with_replacement(y, 2)}
                    if max(y) >= 4 * x[c] or len(sums) != len(y) * (len(y) + 1) // 2:
                        return -1, -1
    return total, largest


def forward_code() -> bool:
    """Test the two offsets at a local minimum of the path from 6471."""
    x, e = path(6471, 24)
    c, t = 4, 2
    if x[c - t : c + t + 1] != [14561, 10921, 8191, 12287, 18431]:
        return False
    length = (16 * x[c] - 1).bit_length()
    marks = [e[i + 1] - e[i] - 1 for i in range(c - t, c + length)]
    if set(marks) != {0, 1}:
        return False
    # At offset zero every mark is one, so the signed difference is the bit.
    carry = steps = letters = 0
    while e[c + steps] - e[c] < length:
        i = c + steps
        carry = 3 * carry + (marks[t + steps] << (e[i] - e[c]))
        steps += 1
        if e[i + 1] - e[i] > 1 or e[i + 1] - e[c] >= length:
            letters += 1
    modulus = 1 << (e[c + steps] - e[c])
    delta = (x[c + 1] << marks[t]) - x[c]
    return steps + letters <= length + 1 and (3**steps * delta + carry) % modulus == 0


def main() -> int:
    """Run exact rate and finite trajectory checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_rates(check)
    limit = 1024 if args.quick else 8192
    counts = local_checks(limit)
    check.check(
        f'past families through {limit - 1}',
        counts == ((282, 4) if args.quick else (2242, 5)),
        str(counts),
    )
    check.check('forward code', forward_code())
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
