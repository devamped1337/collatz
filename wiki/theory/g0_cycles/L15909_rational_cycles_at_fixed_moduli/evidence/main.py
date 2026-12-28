"""Check rational laps, local division and the effect of two changed gaps.

Run uv run --no-sync python wiki/theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/main.py
from the repository root. Allow a few seconds. Use --quick to skip
the larger moduli and the five-copy example. The proof establishes
the infinite families independently of this computation.
"""

from __future__ import annotations

from itertools import accumulate, pairwise
from math import gcd, lcm

from tools import Checker, evidence_parser


def log_interval(z: int) -> tuple[int, int]:
    """Bound twice atanh(1/z) in units of 2^-80."""
    lower = sum((1 << 81) // (i * z**i) for i in range(1, 161, 2))
    return lower, lower + 81


def numerator(gaps: list[int]) -> int:
    """Compose the affine steps with their powers of two cleared."""
    n = 0
    power = 1
    for gap in gaps:
        n = 3 * n + power
        power <<= gap
    return n


def example(
    checker: Checker,
    modulus: int,
    k: int,
    total: int,
    copies: int,
    *,
    coprime: bool = False,
    edit: bool = True,
) -> None:
    """Test the whole cycle, including the final transition back to its start."""
    label = f'Q={modulus}, k={k}, edit={edit}'
    core = modulus
    for prime in (2, 3):
        while core % prime == 0:
            core //= prime
    # The examples use only the trivial group and the units modulo five.
    if core not in (1, 5):
        raise ValueError(core)
    period = 2 if core == 1 else 4
    bound = 20 * period**4 if coprime else 12 * copies**2 * period * (period + 1)
    d = (1 << total) - 3**k
    a, b = log_interval(3)
    c, e = log_interval(2)
    checker.check(
        label + ' totals',
        k > 288
        and (k - 1) % period == (total - 2) % period == (copies - 1) % period == 0
        and k % copies == total % copies == 0
        and (not coprime or gcd(k, total) == 1)
        and d % (3 * core) == 1
        and gcd(d, 6 * modulus) == 1,
    )
    checker.check(
        label + ' drift',
        period**2 * b < k * (total * a - k * e)
        and k * (total * b - k * c) < bound * a
        and 2 * (total * b - k * c) < a
        and period**2 * b * (1 << total) < (2 * k * d << 80)
        and (k * d << 80) < bound * a * (1 << total),
    )

    gaps = [v - u for u, v in pairwise(i * total // k for i in range(k + 1))]
    base = numerator(gaps)
    if edit:
        first = gaps.index(2)
        second = gaps.index(2, first + 1)
        gaps[first], gaps[second] = 3, 1
    n = numerator(gaps)
    q = d // gcd(n, d)
    checker.check(
        label + ' numerator and gaps',
        n - base == (40 * 3 ** (k - 4) if edit else 0)
        and sum(gaps) == total
        and gaps.count(3) == int(edit)
        and sum(gap >= 2 for gap in gaps) == total - k - int(edit)
        and (not coprime or gcd(base, d) == 1),
    )
    if copies > 1:
        h, remainder = divmod(d, (1 << (total // copies)) - 3 ** (k // copies))
        checker.check(
            label + ' geometric divisor',
            remainder == base % h == q % h == 0
            and gcd(n, h) == 1
            and q > 1 << (total - total // copies),
        )

    values = []
    y = n // gcd(n, d)
    for gap in gaps:
        values.append(y)
        y, remainder = divmod(3 * y + q, 1 << gap)
        if remainder or y % 2 == 0:
            raise ArithmeticError(f'Wrong valuation in {label}')
    checker.check(
        label + ' exact cycle',
        y == values[0]
        and len(set(values)) == k
        and min(values) * 48 * bound > k * k * q
        and max(values) < 2 * k * k * q
        and all(gcd(v, 6 * q) == 1 for v in values),
    )
    lift = lcm(16, 8 * modulus)
    inverse = pow(q, -1, lift)
    sites = [v * inverse % lift for v in values]
    checker.check(
        label + ' divided returns',
        all(
            z % 2 == 1
            and (3 * z + 1) % (2 << gap) == 1 << gap
            and ((3 * z + 1) // (1 << gap) - sites[(i + 1) % k]) % modulus == 0
            for i, (z, gap) in enumerate(zip(sites, gaps, strict=True))
        ),
    )
    if k == 853 and modulus == 6:
        checker.check(
            label + ' mixed lift',
            sites[0] == 19 and sites[0] % 16 == 3 and q.bit_length() == 1347,
        )
        checker.check(
            label + ' reducing too early loses a step',
            any(
                (3 * (z % modulus) + 1) % (2 << gap) != 1 << gap
                for z, gap in zip(sites, gaps, strict=True)
            ),
        )

    t = (k - 4) // 2
    positions = list(accumulate(gaps, initial=0))
    blocks: dict[bytes, int] = {}
    for i in range(4, k - t + 1):
        block = bytes(gaps[i : i + t])
        if block in blocks:
            j = blocks[block]
            length = positions[i + t] - positions[i]
            checker.check(
                label + ' repeat',
                length >= t * total // k
                and (values[i] - values[j]) % (2 << length) == 0
                and q * k**2 > 1 << (t * total // k) > k**2,
            )
            break
        blocks[block] = i
    else:
        raise ArithmeticError(f'No repeat in {label}')


def main() -> int:
    """Use both signs of the rational approximation and two unit groups."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for modulus in (1, 6, 12):
        example(checker, modulus, 853, 1352, 1)
    example(checker, 6, 2559, 4056, 3)
    for edit in (False, True):
        example(checker, 6, 487, 772, 1, coprime=True, edit=edit)
    if not args.quick:
        for modulus in (30, 60):
            example(checker, modulus, 2901, 4598, 1)
        example(checker, 6, 4265, 6760, 5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
