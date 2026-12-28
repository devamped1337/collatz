"""Certify the two optima in L15732 and test the parity cube construction.

Run uv run --no-sync python wiki/theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence/main.py
from the repository root. Uses python-flint and the repository tools.
Allow ten seconds on an idle host. Both modes check the price bounds and
the common-width estimate with Arb, then test small cubes by exact enumeration. Full mode
uses larger finite cubes. Convexity and truncation are proved on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import accumulate, pairwise, product
from math import comb, prod

from flint import arb, ctx

from tools import Checker, evidence_parser

# Approximate graph prices in trillionths, used only to locate sign changes.
SCALAR = (
    908066105456,
    843244738465,
    764828996904,
    692542453621,
    647088211133,
    637336311468,
    653616367094,
    677605195455,
)
MIXED = (
    908066105456,
    838800875888,
    742635500099,
    630853217924,
    530525522995,
    462342898244,
    422634253439,
)


def require(test: bool, what: str) -> None:
    """Refuse uncertified signs under both Python execution modes."""
    if not test:
        raise ArithmeticError(what)


def masses(prices: list[arb], mixed: bool) -> list[arb]:
    """Return layer masses from the prices, retaining exact zeros."""
    t = len(prices)
    if not t:
        return [arb(1)]
    if not mixed:
        mean = sum(prices) / t
        require(0 < mean < 1, 'scalar mean')
        return [1 - mean] + [arb(0)] * (t - 1) + [mean]
    require(prices[0] < 1 and prices[-1] > 0, 'mixed endpoints')
    require(all(a > b for a, b in pairwise(prices)), 'mixed order')
    v = prices if t < 5 else [arb(1), prices[0] + prices[1] - 1, *prices[2:]]
    require(all(a > b for a, b in pairwise(v)), 'adjusted order')
    return [1 - v[0], *(a - b for a, b in pairwise(v)), v[-1]]


def minimize(
    prices: list[arb], mixed: bool, *, tangent: bool = False
) -> tuple[arb, list[arb]]:
    """Enclose the minimum and the F values at its argument by derivative signs."""
    t = len(prices)
    weights = masses(prices, mixed)
    log_two = arb(2).log()
    p = log_two / arb(3).log()

    def derivative(u: arb) -> arb:
        total = -p
        for i, w in enumerate(weights):
            if tangent and i == t:
                total += w / 2
            else:
                total += w / (1 + (-log_two * u / 2**i).exp())
        return total

    lo, hi = arb(0), arb(2**t)
    require(derivative(lo) < 0 < derivative(hi), 'initial bracket')
    for _ in range(140):
        mid = (lo + hi) / 2
        slope = derivative(mid)
        if slope > 0:
            hi = mid
        elif slope < 0:
            lo = mid
        else:
            break
    require(derivative(lo) < 0 < derivative(hi), 'final bracket')
    u = lo.union(hi)
    values = []
    for i in range(t + 1):
        if tangent and i == t:
            values.append(1 + (arb(1) / 2 - p) * u)
        else:
            z = (log_two * u / 2**i).exp()
            values.append(1 + 2**i * ((1 + z).log() / log_two - 1) - p * u)
    return sum(w * f for w, f in zip(weights, values, strict=True)), values


def equality_orders(values: list[arb], mixed: bool) -> list[arb]:
    """Check the active layers at the proposed optimum."""
    t = len(values) - 1
    if t == 0:
        return []
    diff = [a - b for a, b in pairwise(values)]
    if mixed and t == 5:
        require(diff[0] < diff[1], 'first mixed layer is larger than layer zero')
        require(
            all(a > b for a, b in pairwise(diff[1:])),
            'mixed remaining order',
        )
        out = [diff[1], *diff[1:]]
    else:
        require(
            all(a > b for a, b in pairwise(diff)),
            'difference order',
        )
        out = diff if mixed else [sum(diff) / t] * t
    require(all(0 < r < 1 for r in out), 'interior reciprocal orders')
    return out


def widths(matches: list[list[arb]], graph: list[arb]) -> None:
    """Solve the tight budget equations backwards."""
    d = len(graph)
    width = 1 / (1 + graph[-1])
    require(0 < width < 1, 'graph width')
    later = [(width / 2 ** (d - 1), graph)]
    for i in reversed(range(d - 1)):
        cost = sum(b * r[i] for b, r in later)
        b = 1 - 2 ** (i + 1) * cost
        require(0 < b < 1, 'matched width')
        later.append((b / 2 ** (i + 1), matches[i]))


def price_check(checker: Checker, mixed: bool) -> None:
    """Check every depth at or before the constant tail, including primal attainment."""
    name = 'mixed' if mixed else 'scalar'
    if mixed:
        hints, winner = MIXED, 5
        low, high = arb('0.88333394104'), arb('0.88333394106')
    else:
        hints, winner = SCALAR, 4
        low, high = arb('0.89167514866'), arb('0.89167514870')
    separation = high if mixed else arb('0.89198')
    prices, orders = [], []
    prefix = arb(0)
    for d, hint in enumerate(hints, 1):
        a, b = arb(hint - 2) / 10**12, arb(hint + 2) / 10**12
        require(minimize([*prices, a], mixed)[0] > a, 'lower graph price')
        require(minimize([*prices, b], mixed)[0] < b, 'upper graph price')
        mu = a.union(b)
        total = prefix + mu / 2 ** (d - 1)
        print(f'{name} depth {d}: {total}')
        if d == winner:
            graph = equality_orders(minimize([*prices, mu], mixed)[1], mixed)
            widths(orders, graph)
            checker.check(f'{name} optimum', low < total < high)
        else:
            checker.check(f'{name} depth {d}', total > separation)
        k, values = minimize(prices, mixed)
        require(0 < k < 1, 'positive match price')
        if d < winner:
            orders.append(equality_orders(values, mixed))
        prefix += k / 2**d
        prices.append(k)

    if mixed:
        tail = arb(7) / 20
        require(prices[-1] > tail, 'split seventh layer')
        value, _ = minimize([*prices, tail], mixed, tangent=True)
        require(value > tail, 'mixed tail')
    else:
        tail = arb(3) / 5
        p = arb(2).log() / arb(3).log()
        require(minimize(prices, mixed)[0] > tail, 'eighth match')
        require(
            (sum(prices) + tail) / 9 < 2 * (1 - p) and 2 * (1 - p) > tail, 'scalar tail'
        )
    total = prefix + tail / 2 ** len(hints)
    print(f'{name} remaining depths: {total}')
    checker.check(f'{name} remaining depths', total > separation)


def common_width(checker: Checker) -> None:
    """Certify the two coefficients at scalar depth four before multiplying by width."""
    log_two = arb(2).log()
    p = log_two / arb(3).log()

    def entropy(x: arb) -> arb:
        require(0 < x < 1, 'interior bias')
        return -(x * x.log() + (1 - x) * (1 - x).log()) / log_two

    constant = entropy(p) / 2
    slope = Fraction(0)
    for t, denominator, mass, bias in ((1, 4, 100, 70), (2, 8, 92, 85), (4, 8, 83, 95)):
        w, y = arb(mass) / 100, arb(bias) / 100
        x = (p - (1 - w) * y) / w
        constant += (
            (1 - w) * entropy(y) + w * (1 - 2**t * (1 - entropy(x)))
        ) / denominator
        slope += Fraction(t * mass, 100 * denominator)
    print(f'common width at depth four: {constant} + {slope} r')
    checker.check('common width constant', constant > arb('0.89347692'))
    checker.check('common width slope', slope == Fraction(179, 200))


def marks(x: int, n: int) -> int:
    """Count odd departures in n shortcut steps."""
    k = 0
    for _ in range(n):
        k += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return k


def reversals(checker: Checker) -> None:
    """Test equality in the one-bit Minkowski comparison after clearing 100^28."""
    w = [151**k * 100 ** (7 - k) for k in (marks(x, 7) for x in range(128))]
    strict = set()
    for a, b in product(range(32), repeat=2):
        for e in range(2):
            rows = []
            for j in range(2):
                y = a + 32 * e + 64 * j
                values = [w[x] * w[(x + y) % 128] for x in range(128)]
                row = []
                for bit in range(2):
                    total = 0
                    for high in range(2):
                        z = b + 32 * bit + 64 * high
                        total += (
                            sum(v * values[(x + z) % 128] for x, v in enumerate(values))
                            ** 8
                        )
                    row.append(total)
                rows.append(row)
            (u, v), (r, s) = rows
            if u * s != v * r:
                strict.add((a, b))
    checker.check('strict classes', len(strict) == 992)
    checker.check(
        'exceptional inner offsets',
        strict == {(a, b) for a in range(32) for b in range(32) if b != 16},
    )


def layers(checker: Checker, n: int) -> None:
    """Check all exact counts in three small layers with two shifts."""
    instances = 0
    for i in range(n + 1):
        for j in range(n - i + 1):
            sizes = (i, j, n - i - j)
            denominator = 2 ** (i + 2 * j + 4 * (n - i - j))
            starts = 2 ** (3 * n - 2 * i - j)
            offsets = (0, i, i + j)
            table = {}
            for x in range(2**n):
                y = x
                counts = []
                for length in sizes:
                    counts.append(marks(y, length))
                    for _ in range(length):
                        y = (3 * y + 1) // 2 if y % 2 else y // 2
                table[x] = tuple(counts)
            hits = {}
            for x in range(2**n):
                for a in range(0, 2**n, 2 ** offsets[1]):
                    for b in range(0, 2**n, 2 ** offsets[2]):
                        key = table[x]
                        if all(table[(x + e) % 2**n] == key for e in (a, b, a + b)):
                            hits[key] = hits.get(key, 0) + 1
            for ks in product(*(range(length + 1) for length in sizes)):
                numerator = prod(
                    comb(length, k) ** (2**level)
                    for level, (length, k) in enumerate(zip(sizes, ks, strict=True))
                )
                require(
                    hits.get(ks, 0) * denominator >= starts * numerator,
                    'layer lower bound',
                )
                instances += 1
    checker.check('all layer counts', instances == comb(n + 5, 5))


def thinnings(checker: Checker, n: int, t: int, expected: int) -> None:
    """Enumerate every nonempty subset in each fiber of the layer counts."""
    size = 2**n
    words = []
    for x in range(size):
        bits = []
        for _ in range(n):
            bits.append(x % 2)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        words.append(tuple(bits))

    cases = 0
    for lengths in product(range(n + 1), repeat=t + 1):
        if sum(lengths) != n:
            continue
        ends = list(accumulate(lengths, initial=0))
        parts = [[w[i:j] for i, j in pairwise(ends)] for w in words]
        fibers = {}
        for x, segments in enumerate(parts):
            fibers.setdefault(tuple(map(sum, segments)), []).append(x)
        axes = [range(0, size, 2**i) for i in ends[1:-1]]
        trials = size * prod(map(len, axes))
        for fiber in fibers.values():
            for mask in range(1, 2 ** len(fiber)):
                kept = {x for i, x in enumerate(fiber) if mask >> i & 1}
                counts = [len({parts[x][j] for x in kept}) for j in range(t + 1)]
                lower = Fraction(len(kept), prod(counts)) ** (2**t)
                for j, length in enumerate(lengths):
                    lower *= Fraction(counts[j], 2**length) ** (2**j)
                hits = 0
                for shifts in product(*axes):
                    bases = kept
                    for v in shifts:
                        bases = {x for x in bases if (x + v) % size in bases}
                        if not bases:
                            break
                    hits += len(bases)
                require(hits >= trials * lower, 'thinned cube density')
                cases += 1
    checker.check(f'thinned layers at length {n}, dimension {t}', cases == expected)


def rounding(checker: Checker) -> None:
    """Test common cells and rounded lifts by iterating from all four starts."""
    block = 163
    prefix = 2 * block
    length = prefix + 5
    modulus = 2**length
    inverse = pow(9, -1, modulus)
    suffixes = [y for y in range(32) if marks(y, 5) == 3]
    boxes = (((0, 1), (0, 1)), ((17, 41), (32, 96)), ((0, 162), (1, 162)))
    scales = (
        Fraction(1, 2 ** (prefix + 6)),
        Fraction(1, 2 ** (prefix - 2)),
        Fraction(243, 2),
    )

    def nearest(x: Fraction) -> int:
        return -((Fraction(1, 2) - x) // 1)

    def iterate(x: int, steps: int) -> int:
        for _ in range(steps):
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        return x

    ties = cubes = nonzero = 0
    for scale, box in product(scales, boxes):
        cells = {}
        vertices = {}
        for y in suffixes:
            correction = Fraction(32 * iterate(y, 5), 27) - y
            base = nearest(scale * 2**prefix * correction / 9)
            colors = set()
            row = []
            for a, b in product(*box):
                c, d = 2**a, 2 ** (block + b)
                x = ((2**prefix * y - 3 * c - d) * inverse) % modulus
                require(marks(x, length) == 5, 'lift count')
                require(iterate(x, prefix) % 32 == y, 'lift suffix')
                value = scale * (Fraction(modulus * iterate(x, length), 243) - x)
                z = nearest(value)
                if value.denominator == 2:
                    require(z == value // 1, 'tie down')
                    ties += 1
                colors.add(z - base - scale * c // 3 - scale * d // 9)
                row.append((x, z))
            require(colors <= {0, 1, 2}, 'rounding range')
            if len(colors) == 1:
                cells.setdefault((base, colors.pop()), set()).add(y)
                vertices[y] = row
        for cell in cells.values():
            for y, u, v in product(cell, repeat=3):
                w = (u + v - y) % 32
                if w not in cell:
                    continue
                square = [vertices[r][i] for i, r in enumerate((y, u, v, w))]
                (x0, z0), (x1, z1), (x2, z2), (x3, z3) = square
                require((x0 + x3 - x1 - x2) % modulus == 0, 'binary square')
                require(z0 + z3 == z1 + z2, 'rounded square')
                require(
                    len({x % 2**prefix for x, _ in square}) == 4, 'distinct residues'
                )
                cubes += 1
                nonzero += int(z0 != z1 and z0 != z2)
    print(
        f'rounded squares: {cubes}, two nonzero integer shifts: {nonzero}, ties: {ties}'
    )
    checker.check('rounded squares', cubes == 1683 and nonzero == 30)
    checker.check('ties down', ties == 40)


def main() -> int:
    """Use strict ball comparisons in both modes."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    ctx.prec = 320
    for mixed in (False, True):
        price_check(checker, mixed)
    common_width(checker)
    layers(checker, 3 if args.quick else 5)
    thinnings(checker, 3, 2, 116)
    if not args.quick:
        thinnings(checker, 4, 2, 630)
        thinnings(checker, 3, 3, 216)
    rounding(checker)
    reversals(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
