"""Check signed depth rows, phase selection, extrapolation, and masks in L15389.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/evidence/main.py

Allow a few seconds using Python integers and tools. Both modes use laps
of lengths 3001 and 3002, with four slopes in full mode and two in quick mode.
The phase selection uses a shorter horizon than the contradiction.
Synthetic rows and finite prime masks do not test the asymptotic bounds.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, pairwise
from math import gcd, lcm

from tools import Checker, evidence_parser, log2_enclosure, v2

PERIODS = (2, 3, 1, 1)
DISTINCT = sorted(set(PERIODS))
ORDER = sum(DISTINCT)
WIDTH = [max(ORDER, a * max(DISTINCT)) for a in PERIODS]


def lap(total: int, step: int, depth: list[int]) -> tuple[list[int], list[int], int]:
    """Read gaps from the residue grid and solve the affine closing equation."""
    p = len(depth)
    g = gcd(p, total)
    residues = [-i * step % p for i in range(p)]
    heights = [p * depth[u] + g * (u % (p // g)) for u in residues]
    gaps = [(total + b - a) // p for a, b in pairwise([*heights, 0])]
    if min(gaps) < 1 or sum(gaps) != total or len(set(residues)) != p:
        raise ArithmeticError(f'invalid phase data at {total}')
    if any(gaps == gaps[:j] * (p // j) for j in range(p // g, p, p // g)):
        raise ArithmeticError(f'imprimitive lap at {total}')

    source, power = 0, 1
    for gap in gaps:
        source = 3 * source + power
        power <<= gap
    d = power - 3**p
    q = abs(d) // gcd(source, d)
    x = start = q * source // d
    weights = [1 << h for h in depth]
    values = [0] * p
    maximum = 0
    for u, gap in zip(residues, gaps):
        values[u] = weights[u] * x
        maximum = max(maximum, abs(x))
        if v2(3 * x + q) != gap:
            raise ArithmeticError(f'wrong gap at {total}, {u}')
        x = (3 * x + q) >> gap
    height = max(depth)
    length = (maximum - 1).bit_length() + height + len(DISTINCT) + 5
    if (
        x != start
        or gcd(x, q) != 1
        or set(depth) != set(range(height + 1))
        or height >= sum(PERIODS)
        or maximum * abs(d) > q * p * (1 << (height + 1)) * max(power, 3**p)
        or p > 4 * len(PERIODS) * length * sum(WIDTH)
    ):
        raise ArithmeticError(f'closing or size bound at {total}')
    return weights, values, q


def modular(filtered: list[int], step: int, shift: int, g: int, q: int) -> bool:
    """Return whether all filtered values vanish modulo the odd denominator."""
    p = len(filtered)
    for u, value in enumerate(filtered):
        wraps, following = divmod(u - step, p)
        factor = 3 * pow(2, shift + g * wraps, q)
        if (filtered[following] - factor * value) % q:
            raise ArithmeticError(f'modular transition at {p}, {u}')
    zeros = sum(value % q == 0 for value in filtered)
    if zeros not in (0, p):
        raise ArithmeticError(f'partial vanishing at {p}')
    return zeros == p


def divisible() -> bool:
    """Use the lap from 2773/5 with piece periods 4, 4, 4, 4, 1."""
    p, total, q = 17, 27, 5
    x, elapsed = 2773, 0
    values = [0] * p
    for i in range(p):
        height, u = divmod(p * elapsed - i * total, p)
        values[u] = x << height
        gap = v2(3 * x + q)
        elapsed += gap
        x = (3 * x + q) >> gap
    lifted = [2 * x for x in values] + values[:5]
    diff = [b - a for a, b in pairwise(lifted)]
    filtered = [b - a for a, b in zip(diff, diff[4:])]
    return (
        (x, elapsed) == (2773, total)
        and filtered.count(0) == 1
        and modular(filtered, total, 0, 1, q)
    )


def phases(p: int, total: int, shift: int) -> tuple[int, int, int]:
    """Count exclusions on the lifted grid and propagate across each seam."""
    g = gcd(p, total)
    base = p // g
    step = total // g + shift * base
    cuts = (0, base // 4, base // 2, min(base, 3 * p // 4), p)
    pieces = [
        j for j, (left, right) in enumerate(pairwise(cuts)) for _ in range(left, right)
    ]
    periods = [PERIODS[j] for j in pieces]
    depth = [int(u % a != 0) for u, a in enumerate(periods)]
    weights, values, q = lap(total, step, depth)
    horizon = 2
    m = len(PERIODS)
    limit = 2 * m * horizon - 1
    _, n, r = min(
        (abs(r), n, r)
        for n in range(1, limit + 1)
        for r in [(n * step + p // 2) % p - p // 2]
    )
    b = (n * step - r) // p
    gain = b * g - n * shift
    if gain < n or not 0 < abs(r) * (limit + 1) <= p or n * total != gain * p + g * r:
        raise ArithmeticError(f'phase return at {total}')

    def piece(u: int) -> tuple[int, int]:
        return u // p, pieces[u % p]

    def lifted(row: list[int], i: int, u: int) -> int:
        # Multiply by 2^g to clear denominators even one strip beyond p.
        z = u - i * step
        return row[z % p] << (g - z // base - i * shift)

    low, high = min(0, -r), ORDER - 1 + max(0, -r)
    excluded = set()
    for i in range(limit + 1):
        rejected = set()
        for u in range(p):
            z = u - i * step
            right = WIDTH[pieces[z % p]] - 1
            left = 0
            if i < horizon:
                left = low
                right = max(right, high)
            if piece(z + left) != piece(z + right):
                rejected.add(u)
        if len(rejected) > sum(WIDTH) - m + (m * abs(r) if i < horizon else 0):
            raise ArithmeticError(f'row cost at {total}, {i}')
        excluded.update(rejected)
    cost = (limit + 1) * (sum(WIDTH) - m) + m * horizon * abs(r)
    if not len(excluded) <= cost < p or 4 * m * horizon * sum(WIDTH) >= p:
        raise ArithmeticError(f'combined cost at {total}')

    # Apply successive forward differences without forming the polynomial.
    size = max(map(abs, values)) << (g + len(DISTINCT))

    def stencil(i: int, u: int) -> int:
        row = [lifted(values, i, u + t) for t in range(ORDER + 1)]
        for a in DISTINCT:
            row = [right - left for left, right in zip(row, row[a:])]
        return row[0]

    filtered = [stencil(0, u) for u in range(p)]
    if modular(filtered, step, shift, g, q):
        raise ArithmeticError(f'unexpected divisibility at {total}')
    overlaps = set()
    nonzero = 0
    for u in range(p):
        # Propagate the numerator by the source equation, even across cuts.
        value = lifted(values, 0, u)
        for i in range(n):
            z = u - i * step
            value = 3 * value + q * lifted(weights, i, u)
            if u in excluded:
                continue
            a, c = periods[z % p], periods[(z - step) % p]
            overlaps.add((a, c))
            if lcm(a, c) > min(
                WIDTH[pieces[z % p]], WIDTH[pieces[(z - step) % p]]
            ) or any(
                lifted(weights, i, u + t) >= lifted(weights, i + 1, u + t)
                for t in range(lcm(a, c))
            ):
                raise ArithmeticError(f'period overlap at {total}, {u}, {i}')
        if value != lifted(values, 0, u - r) << gain:
            raise ArithmeticError(f'signed seam at {total}, {u}')
        if u in excluded:
            continue
        # Test the seam on the periodic continuations, away from the seed.
        a, c = periods[u], periods[(u - n * step) % p]
        for t in range(-ORDER, 0):
            if (
                lifted(weights, n, u + t % c)
                != lifted(weights, 0, u + (t - r) % a) << gain
            ):
                raise ArithmeticError(f'weight seam at {total}, {u}, {t}')
        v = u + low
        initial = filtered[v]
        terminal = stencil(horizon, v)
        if terminal != 3**horizon * initial:
            raise ArithmeticError(f'filtered transition at {total}, {u}')
        if initial:
            nonzero += 1
            if p * (v2(initial) - g) <= horizon * total - g * v - p:
                raise ArithmeticError(f'dyadic lower bound at {total}, {u}')
            if abs(initial) > size >> (v // base):
                raise ArithmeticError(f'real upper bound at {total}, {u}')
    if not {(2, 3), (3, 2)} & overlaps or not nonzero:
        raise ArithmeticError(f'missing mixed periods or nonzero stencil at {total}')
    return r, p - len(excluded), nonzero


def extrapolate(seed: list[int], width: int) -> dict[int, int]:
    """Continue a stencil in both directions using its two unit coefficients."""
    coefficients = [0] * (ORDER + 1)
    for size in range(len(DISTINCT) + 1):
        for subset in combinations(DISTINCT, size):
            coefficients[sum(subset)] += (-1) ** (len(DISTINCT) - size)
    row = dict(enumerate(seed))
    for i in range(width):
        row[i + ORDER] = -sum(c * row[i + j] for j, c in enumerate(coefficients[:-1]))
        row[-1 - i] = -coefficients[0] * sum(
            c * row[j - i] for j, c in enumerate(coefficients[1:])
        )
    return row


def joined(b: int, r: int) -> bool:
    """Close six synthetic blocks with one common odd source coefficient."""
    patterns = ((1, 2), (4, 8, 8), (16,), (32,), (64,))
    n = len(patterns)
    period = lcm(*DISTINCT)
    d = 2 ** (period * b) - 3 ** (period * n)
    q = abs(d)

    def weights(t: int) -> list[int]:
        return [pattern[t % len(pattern)] for pattern in patterns]

    def closed(t: int) -> int:
        value = 0
        for j in range(period):
            for weight in weights(t - j * r):
                value = 3 * value + (weight << (b * j))
        return value if d > 0 else -value

    row = extrapolate([closed(i) for i in range(ORDER)], 4 * period)
    for t in range(-3 * period, 3 * period):
        value = row[t]
        if value != closed(t):
            return False
        block = [*weights(t), weights(t - r)[0] << b]
        for weight, following in pairwise(block):
            x, rem = divmod(value, weight)
            if rem or x % 2 != 1 or weight << v2(3 * x + q) != following:
                return False
            value = 3 * value + q * weight
        if value != row[t - r] << b:
            return False
    return True


def prime_masks(p: int, count: int) -> int:
    """Check the finite mask construction and find its fewest disagreements."""
    low, high = log2_enclosure(p, 24)
    if not high ** (count - 1) < p**8 <= low**count:
        raise ArithmeticError('incorrect number of mask primes')
    primes = [
        q for q in range(5, int(32 * low) + 1, 2) if all(q % j for j in range(3, q, 2))
    ][:count]
    if len(primes) != count or primes[0] ** 2 < high or primes[-1] > 32 * low:
        raise ArithmeticError('invalid mask primes')
    masks = {q: {i * i % q for i in range(1, q)} for q in primes}
    for q, mask in masks.items():
        chi = [0] + [1 if i in mask else -1 for i in range(1, q)]
        for r in range(1, q):
            products = [v * chi[(i + r) % q] for i, v in enumerate(chi)]
            if sum(products) != -1 or 2 * products.count(-1) != q - 1:
                raise ArithmeticError(f'character at {q}, {r}')
    for q, other in combinations(primes, 2):
        differences = sum(
            (i % q in masks[q]) != ((i - 1) % other in masks[other])
            for i in range(q * other)
        )
        if 2 * differences != q * other - 1:
            raise ArithmeticError(f'product period at {q}, {other}')

    cuts = [(p * (count + j) + 8 * count - 1) // (8 * count) for j in range(count + 1)]
    raised = {
        u
        for j, q in enumerate(primes)
        for u in range(cuts[j], cuts[j + 1])
        if u % q in masks[q]
    }
    # A bit at each exponent makes the number of agreements a popcount.
    support = sum(1 << (u + p * (u in raised)) for u in range(p))
    pairs = sum(u - i for i, u in enumerate(sorted(raised)))
    if pairs < len(raised) * cuts[0]:
        raise ArithmeticError(f'initial interval at {p}')
    minimum = p
    top = (3**p).bit_length()
    for total in (top - 1, top):
        a = [
            (i * total + p - 1) // p + (-i * total % p in raised) for i in range(2 * p)
        ]
        if gcd(total, p) != 1 or {y - x for x, y in pairwise(a)} != {1, 2}:
            raise ArithmeticError(f'gap alphabet at {p}, {total}')
        excess = -p * (p - 1) // 2
        for lag in range(1, p):
            counts = Counter(a[i + lag] - a[i] for i in range(p))
            base = lag * total // p
            excess += p - counts[base]
            # All exponent differences have modulus below 2p.
            for b in range(base - 1, base + 3):
                distance = abs(lag * total - p * b)
                common = (support & (support >> distance)).bit_count()
                if counts.pop(b, 0) != common:
                    raise ArithmeticError(f'overlap at {p}, {total}, {lag}, {b}')
                minimum = min(minimum, p - common)
            if counts:
                raise ArithmeticError(f'offset out of range at {p}, {total}, {lag}')
        if excess != pairs:
            raise ArithmeticError(f'lag excess at {p}, {total}')
    return minimum


def main() -> int:
    """Test both signs of the displacement and the closing divisor."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('one exact zero and all 17 values divisible by five', divisible())
    cases = [(3001, 4805, 0, 2543), (3002, 4714, -2, 2508)]
    if not args.quick:
        cases.extend([(3001, 4712, -3, 2463), (3002, 4806, 2, 2633)])
    for p, total, shift, expected in cases:
        r, good, nonzero = phases(p, total, shift)
        checker.check(
            f'p={p}, S={total}, r={r}, {good} phases retained, {nonzero} nonzero stencils',
            nonzero == good == expected,
        )
    for b in (7, 8):
        for r in (-1, 1):
            checker.check(f'joined blocks with b={b}, r={r}', joined(b, r))

    def model(t: int) -> int:
        return t**2 + (-1) ** (t % 2) + t % 3

    row = extrapolate([model(i) for i in range(ORDER)], 30)
    checker.check(
        'nonperiodic continuation', all(model(t) == v for t, v in row.items())
    )
    masks = [(257, 22, 15)]
    if not args.quick:
        masks.append((1021, 25, 64))
    for p, count, expected in masks:
        minimum = prime_masks(p, count)
        checker.check(
            f'p={p}, minimum {minimum} disagreements',
            minimum == expected and 100 * minimum >= p,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
