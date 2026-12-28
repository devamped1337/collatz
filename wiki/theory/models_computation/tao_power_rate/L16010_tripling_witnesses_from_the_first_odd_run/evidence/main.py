"""Check local tripling transfers, negative offsets and six residue counts.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence/main.py
Use exact Python integers, fractions and the shared evidence tools.
Scan odd starts below 100000, k through 79 and lift valuations through 10.
Quick mode uses 4096, 25 and 5. Allow a few seconds. The finite scans do not detect a least miss.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def run(x, t):
    for _ in range(t):
        x = step(x)
    return x


def split(n):
    h = (n & -n).bit_length() - 1
    return h, n >> h


def lift(x):
    h, v = split(x + 1)
    return 3**h * v % 4 == 3


def check_lift(x, check):
    """Follow the two paths to the claimed meeting, including failed lifts."""
    h, _ = split(x + 1)
    if lift(x):
        meets = run(x, h + 2) == run(2 * x + 1, h + 3)
    elif h >= 2:
        meets = run(x, h + 2) == run((x - 1) // 2, h + 1)
    else:
        meets = x % 8 == 5 and run(x, 3) == step((x - 1) // 4)
    check.check(f'lift {x}', meets)


def rows(q):
    """Return each eligible row and its lift argument, or zero for no test."""
    if q % 3 == 0:
        u = q // 3
        if u % 3 and u % 8 == 7 and u % 9 != 8:
            yield 1, (9 * u - 1) // 2
    if q % 9 == 0:
        u = q // 9
        if u % 3 and u % 4 == 1 and u % 9 != 4:
            yield 2, (27 * u - 1) // 2
        if u % 3 and u % 16 == 3 and u % 9 != 2:
            yield 3, 0
    if q % 27 == 0 and q % 8 != 7:
        yield 4, 0
    if (4 * q + 1) % 27 == 0 and ((4 * q + 1) % 81 == 0 or 3 * q % 4 == 3):
        yield 5, 3 * q
    if (8 * q + 1) % 243 == 0:
        yield 6, 0


def check_local(limit, check):
    counts = [0] * 6
    short = choices = 0
    for x in range(1, limit, 2):
        check_lift(x, check)
    for m in range(11, limit, 4):
        if m % 3 == 2:
            check.check(f'one predecessor {m}', step((2 * m - 1) // 3) == m)
            continue
        if m % 9 == 4:
            check.check(f'three steps {m}', run((8 * m - 5) // 9, 3) == m)
            continue
        if not lift(m):
            continue
        k, u = split(m + 1)
        p = m // 3 if m % 3 == 0 else (2 * m + 1) // 3
        y = run(m, k + 1)
        check.check(
            f'first witness {m}',
            p < m
            and p % 4 == 1
            and split(3 * p + 1)[1] == u
            and y == (3**k * u - 1) // 2
            and y % 2 == 1,
        )
        if m % 3:
            check.check(f'nine times p {m}', run(9 * p, 3) == run(m, 2))
        if k == 2:
            if y % 4 == 1:
                check.check(f'short descent {m}', run(y, 2) < m)
                continue
            v = (y - 1) // 2
            check.check(
                f'short return {m}', v % 2 and v < m and run(3 * m, 5) == step(v)
            )
            short += 1
        for b in range(k - 2):
            t = k - b
            x = run(m, b)
            check.check(
                f'reverse {m}, {b}',
                x % 8 == 7
                and run(3 * x, 3) == run((x - 1) // 2, 2)
                and run(3 * x, t) == 3 ** (k - 1) * u - 1,
            )
        check_lift(y, check)
        candidates = []
        if lift(y):
            for j in range(2, k + 1):
                choices += 1
                q = 3 ** (j - 1) * u
                check.check(
                    f'left of q {m}, {j}', run((u << (j - 1)) - 1, j - 1) == q - 1
                )
                check_lift(3 * q, check)
                if j == k:
                    check.check(f'endpoint {m}', not lift(3 * q) and 3 * q == 2 * y + 1)
                elif not lift(3 * q):
                    check.check(
                        f'left of triple {m}, {j}', run((u << j) - 1, j) == 3 * q - 1
                    )
                    continue
                if q % 8 == 7:
                    check.check(f'return {q}', run(3 * q, 3) == run(q - 1, 3))
                    continue
                if min(run(3 * q, i) for i in range(4)) >= m:
                    candidates.append((q, 1 if j == 2 else k - 1 if j == 3 else 4))
        else:
            a, x = split(y - 1)
            q = x // 3
            check.check(
                f'deleted factors {m}',
                a in (1, 2) and 3 * q == x and run((m - 1) // 2, k - 1) == q << (a + 1),
            )
            if min(x, step(x), run(x, 2)) >= m:
                candidates.append((q, 4 + a))
        for q, row in candidates:
            actual = [r for r, z in rows(q) if not z or lift(z)]
            check.check(
                f'second witness {m}, {q}',
                actual == [row]
                and q % 2
                and q != p
                and m <= 3 * q <= 3**k * u
                and step(3 * q + 1) == step(q),
            )
            counts[row - 1] += 1
    return short, choices, counts


def check_offsets(top, check):
    for z, h, e in (
        (1, 0, 0),
        (3, 3, 2),
        (57, 20, 11),
        (171, 9, 8),
        (409, 34, 18),
        (1227, 15, 12),
    ):
        x, even = -z, 0
        for _ in range(h):
            check.check(f'first visit {z}', x != -1)
            even += x % 2 == 0
            x = step(x)
        check.check(f'offset clock {z}', x == -1 and even == e)
    total = 0
    for k in range(2, top + 1):
        u = 5 if k % 2 else 7
        seen = set()
        for z, h, gap, offset, loss in ((57, 20, 4, 7, 23), (409, 34, 7, 11, 43)):
            before = len(seen)
            for s in (0, 1):
                for t in range(h, k + offset + s + 1):
                    b = k + offset + s - t
                    x = (3**b * u << t) - z
                    check.check(
                        f'transfer {z}, {k}, {s}, {t}',
                        x > (u << k) - 1
                        and (x + z) % (1 << h) == 0
                        and 1 <= k + s - gap < k
                        and run(x, t) == 3 ** (k + s - gap) * u - 1
                        and run(3 * x, t) == 3 ** (k + s) * u - 1,
                    )
                    seen.add(x)
            check.check(
                f'distinct {k}, {z}', len(seen) - before == max(0, 2 * k - loss)
            )
        total += len(seen)
    return total


def check_density(h, check):
    modulus = 243 << (h + 3)
    counts = [0] * 6
    tails = [0] * 6
    overlaps = 0
    for q in range(1, modulus, 2):
        eligible = list(rows(q))
        overlaps += len(eligible) > 1
        for r, z in eligible:
            if z and split(z + 1)[0] > h:
                tails[r - 1] += 1
            elif not z or lift(z):
                counts[r - 1] += 1
    check.check('disjoint rows', overlaps == 0)
    # Half the unresolved odd cofactors pass at each remaining valuation.
    densities = [
        Fraction(2 * n + t, modulus) for n, t in zip(counts, tails, strict=True)
    ]
    expected = [
        Fraction(5, 216),
        Fraction(5, 324),
        Fraction(5, 648),
        Fraction(1, 36),
        Fraction(1, 81),
        Fraction(1, 243),
    ]
    check.check('row densities', densities == expected)
    check.check('union density', sum(densities) == Fraction(22, 243))
    return counts, tails


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, top, h = (4096, 25, 5) if args.quick else (100000, 79, 10)
    print('Exclusive start limit, last k, valuation cutoff', limit, top, h)
    local = check_local(limit, check)
    print('Short returns, first branch choices, survivors by row', local)
    print('Offset transfers', check_offsets(top, check))
    print('Truncated counts and unresolved tails', check_density(h, check))
    expected = (
        (71, 234, [36, 35, 8, 47, 13, 5])
        if args.quick
        else (1736, 6059, [870, 868, 217, 1262, 323, 110])
    )
    check.check('both branches and all rows', local == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
