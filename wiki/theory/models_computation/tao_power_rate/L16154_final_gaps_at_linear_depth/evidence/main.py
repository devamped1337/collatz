"""Enumerate a prescribed class of first visitors and check the two lifted paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16154_final_gaps_at_linear_depth/evidence/main.py
Use exact arithmetic and the repository tools. Allow a few seconds.
Quick mode checks two cases and the full run checks six.
These computations test the construction at finite sizes only.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def window(b: int, n: int, shift: int) -> tuple[int, int, int]:
    """Certify N and the inclusive integer endpoints in (5)."""
    scale = 100_000
    power = (3**scale).bit_length() - 1
    low = Fraction(power, scale)
    high = Fraction(power + 1, scale)
    count = int(2 * b / (2 - low))
    if count != int(2 * b / (2 - high)):
        raise ValueError('unresolved deadline')
    # L = shift + (n+2) log_2 3. Enclose the radius by its square.
    left, right = (shift + (n + 2) * v for v in (low, high))
    earliest = 2 * left / (2 - low)
    latest = 2 * right / (2 - high)
    first = int(earliest)
    last = int(latest)
    while (latest - first + 1) ** 2 < left:
        first -= 1
    while (last + 1 - earliest) ** 2 < left:
        last += 1
    if not (latest - first) ** 2 < left < right < (earliest - first + 1) ** 2:
        raise ValueError('unresolved lower endpoint')
    if not (last - earliest) ** 2 < left < right < (last + 1 - latest) ** 2:
        raise ValueError('unresolved upper endpoint')
    return count, first, last


def first_visit(t: int, first: int, last: int) -> int | None:
    """For a strict visit in the window, return its number of odd departures."""
    path = []
    odd = 0
    while t != 1 and len(path) < last:
        path.append(t)
        if t % 2:
            odd += 1
            t = 3 * t + 1
        t //= 2
    if t != 1 or len(path) < first:
        return None
    if any(y**16 <= 1 << j for j, y in enumerate(reversed(path), 1)):
        return None
    return odd


def endpoint(y: int, n: int) -> tuple[int, int, int]:
    """Read the date, endpoint and minimum slack by ordinary shortcut steps."""
    dates = []
    date = 0
    while len(dates) < n or not y % 2:
        if y % 2:
            dates.append(date)
            y = 3 * y + 1
        date += 1
        y //= 2
    slack = min(4 * (date - v) - 7 * j for j, v in enumerate(reversed(dates), 1))
    return date, y, slack


def lengths(y: int, count: int) -> tuple[list[int], list[int]]:
    """Follow R to get all odd parts and binary length bits."""
    sites = []
    bits = []
    for _ in range(count):
        low = y & -y
        sites.append(y // low)
        new = 3 * y + low
        bits.append(2 + y.bit_length() - new.bit_length())
        y = new
    return sites, bits


def examples(
    check: Checker, b: int, n: int, expected: tuple[int, int, int, int]
) -> None:
    """Test every eligible t using its actual adjacent starts and signed sum."""
    label = f'B={b}, n={n}'
    h = 2 * n - 2
    # Clear the denominator of the rational seed in L16048.
    prefix = 4 ** (n - 28) * 3185 * 3**28
    c, remainder = divmod((101 << h) - 47 * 3**n - prefix, 47)
    rho = c * pow(2, -h, 3**n) % 3**n
    a = (3 ** (n + 2) << (b - h - 1)).bit_length() - 1 - b // 4
    shift = b - h - a - 1
    y = 3 ** (n + 2) << shift
    count, first, last = window(b, n, shift)
    q = 3 ** (n + 1)
    residue = (1 + 3 * rho) * pow(2, -a, q) % q
    if not residue % 2:
        residue += q
    lower = 3 * y // 4 + 1
    candidates = range(lower + (residue - lower) % (2 * q), y + 1, 2 * q)
    check.check(
        f'seed and scale at {label}',
        remainder == 0
        and y.bit_length() - 1 == b // 4
        and len(candidates) == y // (8 * q),
    )

    ok = True
    gaps = []
    sums = []
    for t in candidates:
        d = first_visit(t, first, last)
        if d is None:
            continue
        z, rem = divmod((t << a) - 1, 3)
        x, rem_x = divmod((z << h) - c, 3**n)
        ok &= rem == rem_x == 0 and x.bit_length() == b + 1
        ok &= endpoint(x, n) == (h, z, 0)
        ok &= endpoint(x + 1, n) == (h, z - 2, 13)

        k = n + 1 + d
        end = n + a - 3
        sites, row = lengths(x, count)
        other, bits = lengths(x + 1, count)
        ok &= sites[n + 1] == t and sites.index(1) == k < end < count
        ok &= min(other[n : end + 1]) >= 1 << (a - 2)
        ok &= other[n + 1] == (t << (a - 1)) - 3
        ok &= all(
            other[n + j] == (3 ** (j - 1) * t << (a - j - 2)) - 1
            for j in range(2, a - 2)
        )
        v = [s - u for s, u in zip(row, bits, strict=True)]
        total = sum(v[i] * v[i + 2] for i in range(b // 8, count - 2))
        gaps.append(end - k)
        sums.append(total)
    check.check(f'paths and slacks at {label}', ok)
    data = len(candidates), len(gaps), min(gaps), min(sums)
    check.check(
        f'counts, minimum gap and least sum at {label}', data == expected, str(data)
    )
    check.check(
        f'bound (1) at {label}',
        1 <= Fraction(8 * n, b) <= Fraction(30, 29) and 6144 * min(sums) > 17 * count,
    )


def main() -> int:
    """Check the elementary logarithm bounds, then enumerate whole classes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check('logarithm bounds', 3**70 < 2**111 and 3**12 > 2**19 and 3**5 < 2**8)
    # Bound epsilon and g for 1/8 <= n/B <= 15/116 and a target scale B/4.
    low, high = Fraction(29, 70), Fraction(5, 12)
    upper = Fraction(15, 116)
    check.check(
        'parameters for the six cases',
        2 * low * (1 - high * upper) / (1 + high) - Fraction(1, 2) > 0
        and 2 * high * (1 - low / 8) / (1 + low) - Fraction(1, 2)
        < Fraction(1, 16)
        < (low - (2 + high) * upper) / (1 + high),
    )
    cases = [
        (224, 28, (192, 21, 15, 138)),
        (232, 30, (96, 12, 15, 163)),
        (232, 29, (192, 16, 19, 114)),
        (240, 30, (384, 49, 16, 125)),
        (240, 31, (96, 13, 17, 159)),
        (272, 35, (384, 40, 19, 164)),
    ]
    for b, n, expected in cases[: 2 if args.quick else 6]:
        examples(check, b, n, expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
