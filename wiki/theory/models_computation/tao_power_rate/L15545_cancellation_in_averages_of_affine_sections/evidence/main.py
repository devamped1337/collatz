"""Check the two block identities before any limit by exact arithmetic.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15545_cancellation_in_averages_of_affine_sections/evidence/main.py
Both modes take a few seconds or less. The full run uses dates 0 through 6
before the extra step, lengths 1, 2, 5, and orders 1 through 3. The quick
run stops at date 3 and order 2. No asymptotic or integer mark law is tested.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from math import comb

from tools import Checker, evidence_parser


@cache
def count(n: int, x: int) -> int:
    """Count odd departures, reading only the needed low bits."""
    total = 0
    for _ in range(n):
        total += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return total


def row(
    n: int, x: int, j: int, h: int, s: int, step: int = 1, offset: int = 0
) -> Fraction:
    """Average one threshold on a full block or one residue in it."""
    width = 3**j * h
    base = 3**j * x
    mask = (1 << n) - 1
    hits = sum(j + count(n, (base + i) & mask) >= s for i in range(offset, width, step))
    return Fraction(hits * step, width)


def endpoint(n: int, x: int, j: int, h: int, s: int) -> Fraction:
    """Change twice the longer block average by sliding its base one."""
    width = 3**j
    base = 2 * width * x
    after = base + 2 * width * h
    return Fraction(
        sum(
            (j + count(n + 1, after + v) >= s) - (j + count(n + 1, base + v) >= s)
            for v in range(width)
        ),
        width * h,
    )


def difference(values: list[Fraction], k: int) -> Fraction:
    """Take the forward difference of order k at the first degree."""
    return sum((-1) ** (k - j) * comb(k, j) * values[j] for j in range(k + 1))


def variance(n: int, x: int, h: int) -> Fraction:
    """Half the mean pair distance on the translation list."""
    counts = [count(n, x + v) for v in range(h)]
    return Fraction(sum(abs(a - b) for a in counts for b in counts), 2 * h * h)


def blocks(check: Checker, n: int, h: int, order: int) -> None:
    """Keep every class and endpoint term in the two identities."""
    # Sum over x modulo 2^n. The longer block uses both lifts 2x and 2x+1.
    first = second = 0
    left = [0] * (order + 1)
    right = [0] * (order + 1)
    parity = True
    for x in range(1 << n):
        first += (variance(n + 1, 2 * x, 2 * h) + variance(n + 1, 2 * x + 1, 2 * h)) / 2
        second += (variance(n, x, h) + variance(n, x, 3 * h)) / 2
        for s in range(1, n + order + 2):
            full = [row(n, x, j, h, s) for j in range(order + 2)]
            triple = [row(n, x, j, 3 * h, s) for j in range(order + 1)]
            even = [row(n + 1, 2 * x, j, 2 * h, s) for j in range(order + 1)]
            odd = [row(n + 1, 2 * x + 1, j, 2 * h, s) for j in range(order + 1)]
            edge = [endpoint(n, x, j, h, s) for j in range(order + 1)]
            image = [row(n, x, j + 1, h, s, 3, 2) for j in range(order + 1)]
            parity = parity and all(
                2 * even[j] == full[j] + image[j] == 2 * odd[j] - edge[j]
                for j in range(order + 1)
            )

            # Order zero. Replace the class variance by the full variance
            # less the variance of its three class means.
            classes = [row(n, x, 1, h, s, 3, r) for r in range(3)]
            second -= sum((u - full[1]) ** 2 for u in classes) / 6
            second += (
                sum((u - classes[2]) ** 2 for u in (full[0], row(n, x + 1, 0, h, s)))
                / 8
            )

            # Positive orders. Keep the class and endpoint errors in the
            # squared midpoint identity, including the mixed terms.
            for k in range(1, order + 1):
                left[k] += 2 * (difference(even, k) ** 2 + difference(odd, k) ** 2)
                d = difference(full, k)
                shifted = difference(full[1:], k)
                r = difference(image, k) - shifted
                errors = (r, r + difference(edge, k))
                correction = sum(2 * (d + shifted) * e + e * e for e in errors) / 2
                right[k] += (
                    2 * d**2
                    + 2 * difference(triple, k) ** 2
                    - difference(full, k + 1) ** 2
                    + correction
                )

    label = f'date {n}, length {h}'
    check.check(f'{label}, both parities and the endpoint correction', parity)
    check.check(f'{label}, pair distances and the variance identity', first == second)
    for k in range(1, order + 1):
        check.check(f'{label}, midpoint identity of order {k}', left[k] == right[k])


def main() -> int:
    """Run every case of the selected grid."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    last, order = (3, 2) if args.quick else (6, 3)
    for n in range(last + 1):
        for h in (1, 2, 5):
            blocks(check, n, h, order)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
