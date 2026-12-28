"""Check final gap inequalities, lifts, the inverse tree weights, and signed sums.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence/main.py
Use the repository tools and exact Python integers. Allow a few seconds.
Quick mode reduces the neighbor grid and the examples. Both modes check
all residue inequalities in (6). No grid proves an asymptotic count.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def odd_sites(y: int, depth: int) -> list[tuple[int, int, int]]:
    """List date, odd site, and minimum slack at each positive odd depth."""
    dates = []
    sites = []
    while len(sites) < depth:
        date = (y & -y).bit_length() - 1
        if dates:
            slack = min(
                4 * (date - prior) - 7 * j for j, prior in enumerate(reversed(dates), 1)
            )
            sites.append((date, y >> date, slack))
        dates.append(date)
        y = 3 * y + (1 << date)
    return sites


def neighbors(check: Checker, quick: bool) -> None:
    """Test (1) and count synchronized and differing outcomes separately."""
    limit, depth = (512, 7) if quick else (4096, 14)
    same = strict = unequal = 0
    ok = True
    prior = odd_sites(1, depth)
    for y in range(2, limit + 2):
        current = odd_sites(y, depth)
        for (h, v, s), (k, w, t) in zip(prior, current, strict=True):
            if h != k:
                continue
            same += 1
            strict += v == w and min(s, t) > 0
            if v != w:
                unequal += 1
                ok &= (s if v > w else t) <= 0
        prior = current
    counts = same, strict, unequal
    expected = (1056, 398, 37) if quick else (20333, 7383, 865)
    check.check(
        'larger endpoint and common dates', ok and counts == expected, str(counts)
    )


def weights(check: Checker) -> None:
    """Recompute the thirteen rows and test every lift in the final step."""
    q = 10**6
    m = 3**6
    units = [u for u in range(m) if u % 3]
    prices = {}
    exact = True
    for g in range(1, 33):
        bound = q**25 >> (12 * g - 7)
        a = 0
        for bit in reversed(range(q.bit_length())):
            if (a + (1 << bit)) ** 25 <= bound:
                a += 1 << bit
        prices[g] = a
        exact &= a**25 << (12 * g - 7) <= q**25 < (a + 1) ** 25 << (12 * g - 7)
    check.check('round each cost down', exact and len(prices) == 32)
    rules = {}
    for w in range(3 * m):
        if not w % 3:
            continue
        children = []
        for g, a in prices.items():
            child, rem = divmod((w << g) - 1, 3)
            if rem == 0 and child % 3:
                children.append((a, child % m))
        rules[w] = children
    row = dict.fromkeys(units, q)
    for _ in range(13):
        old = row
        sums = {
            w: sum(a * old[v] for a, v in children) for w, children in rules.items()
        }
        row = {u: min(sums[w] for w in range(u, 3 * m, m)) // q for u in units}
    data = min(old.values()), max(old.values()), min(row[v] - old[v] for v in units)
    check.check(
        'extrema and minimum gain in (6)', data == (516906, 2261009, 4314), str(data)
    )
    check.check(
        'every actual residue has sufficient outgoing weight',
        len(sums) == 1458 and all(total >= q * old[w % m] for w, total in sums.items()),
    )
    check.check('short depth entropy bound', 604**604 < 2**455 * 130**130 * 474**474)


def lengths(y: int, count: int) -> tuple[int, list[int]]:
    """Read the first index at one and the length increments directly."""
    first = count
    bits = []
    for i in range(count):
        low = y & -y
        if y == low:
            first = min(first, i)
        new = 3 * y + low
        bits.append(2 + y.bit_length() - new.bit_length())
        y = new
    return first, bits


def lifts(check: Checker, quick: bool) -> None:
    """Compare direct shortcut words, lifted odd sites, and octave sums."""
    dates = []
    for start, end, slack in ((3232, 101, 0), (3279, 7, 13)):
        p = start
        word = []
        for i in range(54):
            if p % 2:
                word.append(i)
                p = 3 * p + 47
            p //= 2
        margins = [4 * (54 - v) - 7 * j for j, v in enumerate(reversed(word), 1)]
        check.check(
            f'seed from {start}/47', (p, len(word), min(margins)) == (end, 28, slack)
        )
        dates.append(word)

    # (odd depth, gap from z, octave, N, first indices at one, signed sum)
    cases = [
        (28, 256, 310, 1493, 135, 1342, 294),
        (29, 512, 568, 2737, 149, 2713, 627),
        (40, 512, 588, 2833, 191, 2644, 600),
        (52, 1024, 1126, 5426, 228, 5377, 1261),
    ]
    for n, a, b, count, first, second, signed in cases[: 2 if quick else 4]:
        h = 2 * n - 2
        prefix = h - 54
        words = [
            [*range(i, prefix, 2), *(prefix + t for t in word)]
            for i, word in enumerate(dates)
        ]
        c = sum(3**j << t for j, t in enumerate(reversed(words[0])))
        rho = c * pow(2, -h, 3**n) % 3**n
        # Set a long gap by choosing an odd site after z in the required class.
        modulus = 3 ** (n + 1)
        target = (3 * rho + 1) * pow(2, -a, modulus) % modulus
        if not target % 2:
            target += modulus
        z, rem = divmod((target << a) - 1, 3)
        x, residue = divmod((z << h) - c, 3**n)
        ok = rem == residue == 0 and x.bit_length() == b + 1
        for i, word in enumerate(words):
            v = x + i
            actual = []
            for j in range(h):
                if v % 2:
                    actual.append(j)
                    v = 3 * v + 1
                v //= 2
            ok &= actual == word and v == z - 2 * i
            sites = odd_sites(x + i, n)
            ok &= sites[-1] == (h, z - 2 * i, 13 * i)
        check.check(f'word, date, endpoint and minimum at depth {n}', ok)

        # Verify the floor defining N by integer comparisons on both sides.
        check.check(
            f'deadline in octave {b}',
            4**count <= 3**count << (2 * b)
            and 4 ** (count + 1) > 3 ** (count + 1) << (2 * b),
        )
        left, row = lengths(x, count)
        right, other = lengths(x + 1, count)
        v = [s - t for s, t in zip(row, other, strict=True)]
        total = sum(v[i] * v[i + 2] for i in range(b // 8, count - 2))
        check.check(
            f'visits and signed sum at depth {n}',
            (left, right, total) == (first, second, signed),
            str((left, right, total)),
        )


def main() -> int:
    """Keep the full weight certificate in both modes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    neighbors(check, args.quick)
    weights(check)
    lifts(check, args.quick)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
