"""Check the two shift rules at actual first count gaps.

Run uv run --no-sync python and this file from the repository root.
Use at most seven block bits, five with --quick, and integer weights.
Both modes take a few seconds or less with the repository harness.
Finite record and distribution checks do not test limiting laws.
"""

from __future__ import annotations

from itertools import pairwise, product

from tools import Checker, evidence_parser


def word(y: int, steps: int) -> tuple[int, int]:
    """Return the departure bits, earliest first from the low end, and site."""
    bits = 0
    for i in range(steps):
        e = y % 2
        bits += e << i
        y = (3**e * y + e) // 2
    return bits, y


def starts(d: int, quotient: int) -> tuple[int, int]:
    """Follow the last input in a dyadic block and its neighbor."""
    x = (quotient << d) - 1
    first, y = word(x, d)
    second, z = word(x + 1, d)
    if (first, second, z, y) != (2**d - 1, 0, quotient, 3**d * quotient - 1):
        raise ValueError('wrong first gap')
    return z, y


def record(y: int, tag: int, steps: int) -> tuple[int, int]:
    """Compute the adjusted record directly."""
    bits, site = word(y, steps)
    return tag + bits.bit_count(), site


def block_rule(d: int, m: int, u: int) -> bool:
    """Exhaust the upper shift with mean count bias minus d."""
    size = 1 << m
    choices = 1 << u
    stride = size // choices
    extra = 8
    weight = (2 * u) ** u
    columns = [0] * choices
    flagged = [0] * choices
    other = [0] * choices
    count_gap = live = 0
    for w in range(size):
        # The flag is determined after m+3 steps beyond the first gap.
        survivors = 0
        for high in range(extra):
            z, y = starts(d, (extra + high) * size + w)
            survivors += record(z, 0, m + 3) != record(y, d, m + 3)
        live += survivors
        z, y = starts(d, size + w)
        low = word(y, m)[0] % stride
        unshifted = word(z, m)[0].bit_count()
        suffixes = []
        total = 0
        for j in range(choices):
            bits, _ = word(y + j * stride, m)
            if bits % stride != low:
                return False
            suffix = bits // stride
            suffixes.append(suffix)
            ones = suffix.bit_count()
            mass = (u - 2 * d) ** ones * (u + 2 * d) ** (u - ones)
            total += mass
            columns[j] += mass
            flagged[j] += mass * survivors
            other[j] += mass * (extra - survivors)
            count_gap += mass * (d + bits.bit_count() - unshifted)
        if sorted(suffixes) != list(range(choices)) or total != weight:
            return False
    if columns != [stride * weight] * choices or count_gap:
        return False

    # Compare the complement law obtained by subtraction with the
    # direct mixture over continuations that agreed by the deadline.
    residual = [extra * stride * weight - value for value in flagged]
    if residual != other or min(residual) < 0:
        return False
    return sum(residual) == weight * (size * extra - live) and 0 < live < size * extra


def windows(d: int, steps: int) -> tuple[int, int]:
    """Test mixed search against one-sided search on single-cut samples."""
    tested = 0
    matches = 0
    for quotient in range(1 << steps, 2 << steps):
        z, y = starts(d, 3 ** (8 * steps) * quotient)
        if record(z, 0, 8 * steps) == record(y, d, 8 * steps):
            continue

        rows = []
        for tag, center in ((0, z), (d, y)):
            for shift in range(-2, 3):
                site = center + shift
                rows.append(
                    (
                        record(site, tag, steps)[0],
                        tag,
                        shift,
                        record(site, tag, 8 * steps),
                    )
                )
        rows.sort()
        colors = [row[-1] for row in rows]
        if sum(a != b for a, b in pairwise(colors)) != 1:
            continue
        lower = {k: c for _, j, k, c in rows if j == 0}
        upper = {k: c for _, j, k, c in rows if j == d}
        for i, j in product(range(3), repeat=2):
            left = {c for k, c in lower.items() if abs(k) <= i}
            right = {c for k, c in upper.items() if abs(k) <= j}
            found = bool(left & right)
            if found != (lower[0] in right or upper[0] in left):
                raise ValueError('inconsistent mixed search')
            tested += 1
            matches += found
    return tested, matches


def main() -> int:
    """Check all admissible strides and a two-sided search grid."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 5 if args.quick else 7
    steps = 7 if args.quick else 10
    expected = (
        [(27, 20), (9, 8)] if args.quick else [(405, 303), (414, 224), (261, 126)]
    )
    failures = []
    for d in range(1, limit // 2 + 1):
        for m in range(2 * d, limit + 1):
            for u in range(2 * d, m + 1):
                if not block_rule(d, m, u):
                    failures.append((d, m, u))
        tested, matches = windows(d, steps)
        check.check(
            f'mixed searches at gap {d}',
            (tested, matches) == expected[d - 1],
            str((tested, matches)),
        )
    check.check('progression, bias, and flag marginal', not failures, str(failures))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
