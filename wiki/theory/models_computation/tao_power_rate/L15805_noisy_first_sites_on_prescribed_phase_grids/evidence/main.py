"""Check the weighted count columns and the readout after entry.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence/main.py
Only the shared tools and standard library are needed. No external inputs.
All arithmetic is integral or rational. Both modes take a few seconds.
Quick mode uses length 40 and three first entries. Full mode adds lengths
80 and 160 and three more entries. Both modes include a short exhaustive
transition, an excluded phase, and a near-boundary word. These finite
checks do not establish any asymptotic estimates or modulus selection.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import comb, isqrt

from tools import Checker, evidence_parser


def walk(x: int, steps: int) -> tuple[int, int]:
    """Run the positive shortcut and count odd departures."""
    count = 0
    for _ in range(steps):
        odd = x % 2
        count += odd
        x = (3 * x + 1) // 2 if odd else x // 2
    return x, count


def choose(n: int, k: int) -> int:
    """Extend the binomial coefficient by zero."""
    return comb(n, k) if 0 <= k <= n else 0


def columns(length: int) -> bool:
    """Keep the powers of two as common denominators."""
    h = 2 * (length // 40)
    i0 = 1
    while i0**5 < length**3:
        i0 += 1
    radius = isqrt(length)
    rows = range(-radius, radius + 1)
    if i0 < radius:
        return False
    words = range(1 << h)
    counts = {
        u: [walk(3 ** (i0 + u) * (z + (1 << h)), h)[1] for z in words] for u in rows
    }
    score = [
        sum(choose(length - h, length // 2 - u - counts[u][z]) for u in rows)
        for z in words
    ]
    if len(set(score)) < 2:
        return False
    mean_num = sum(choose(length, length // 2 - u) for u in rows)
    if sum(score) != mean_num:
        return False

    # Check (18), the bound after (19), and both column moments.
    for after in (0, 2, length // 2):
        gap = length - after
        for v in [0] if after == 0 else range(-3, 4):
            column = 0
            moments = [0, 0, 0]
            for u in range(v - gap // 2, v + gap // 2 + 1):
                mass = choose(gap, gap // 2 + v - u)
                for j in range(3):
                    moments[j] += (u - v) ** j * mass
            if moments != [1 << gap, 0, gap * (1 << (gap - 2))]:
                return False
            for u in rows:
                wanted = gap // 2 + v - u
                ways = [choose(gap - h, wanted - j) for j in counts[u]]
                mass = choose(gap, wanted)
                if sum(ways) != mass:
                    return False
                weighted = sum(score[z] * ways[z] for z in words)
                if not 0 <= weighted <= max(score) * mass:
                    return False
                column += weighted
            if after == 0 and column != sum(w * w for w in score):
                return False

    # In (21), averaging the nonterminal columns over the missing
    # binomial restores the second moment with its exact normalization.
    after = 4
    gap = length - after
    restored = sum(
        choose(after, w)
        * score[z]
        * choose(gap - h, length // 2 - w - u - counts[u][z])
        for w in range(after + 1)
        for u in rows
        for z in words
    )
    if restored != sum(w * w for w in score):
        return False
    if length != 40:
        return True

    # Use a short gap to enumerate every continuation independently of
    # the convolution. Only this finite identity uses such a short gap.
    gap = 8
    changed = False

    def predicted(u: int, v: int, row: int) -> int:
        return sum(
            score[z] * choose(gap - h, gap // 2 + v - row - counts[u][z]) for z in words
        )

    for u in rows:
        by_state = {}
        for x in range(1 << gap, 2 << gap):
            j = walk(3 ** (i0 + u) * x, gap)[1]
            v = u + j - gap // 2
            by_state[v] = by_state.get(v, 0) + score[x % (1 << h)]
        for v in range(-radius - gap, radius + gap + 1):
            actual = by_state.get(v, 0)

            if predicted(u, v, u) != actual:
                return False
            changed |= predicted(u, v, -u) != actual
    return changed


def distance(x: F) -> F:
    """Return distance to the nearest integer."""
    return abs(x - round(x))


def entry(index: int, steps: int, n: int, expected: int, word: int | None) -> bool:
    """Test a synthetic lattice on three centers and genuine first entries."""
    q = (24 << 16) + 1
    y_max = 1 << 30
    length, h, m = 40, 2, 30
    delta = F(q * 3**30, 1 << 56)
    scale = delta * (1 << length) / 3**m
    if scale != (1 << h) * 6 + F(1, 1 << 16):
        return False
    # Centers 1/6+i/3, i=0,1,2. The excluded control uses 1/9.
    c = round(F(index * q, 6)) if index else q // 9
    x = q * n + c
    y, count = walk(x, steps)
    if y != expected or not y_max < 2 * y <= 2 * y_max:
        return False
    if any(walk(x, t)[0] <= y_max for t in range(steps)):
        return False
    if not 30 <= count <= 31 or steps not in (55, 56):
        return False
    a = 3 ** (count - 30) * (1 << (56 - steps))
    if a != (1 if steps == 56 else 6):
        return False
    phase = F(c, q)
    correction = y - F(x * 3**count, 1 << steps)
    shift = (a * phase + correction / delta) // 1
    if y // delta != a * n + shift or not 0 <= correction <= 100:
        return False
    target = F(x * 3 ** (count - m), 1 << (steps - length))
    if target != scale * a * (n + phase):
        return False
    # The base at r=2 drops a nonintegral fraction whenever x is odd.
    slope = F(3 ** (count - m), 1 << (steps - length - 2))
    proxy = slope * (x // 4)
    if not 0 <= target - proxy < slope:
        return False
    true_word = int(proxy) % (1 << h)
    read = int(scale * (y // delta)) % (1 << h)
    if not index:
        return distance(6 * phase) > F(1, 4) and (true_word, read) == (0, 1)
    if distance(6 * phase) > F(1, 1 << 19) or true_word != read:
        return False
    guard = F(1, 64)
    if word is None:
        return 0 < distance(proxy) < guard
    if distance(proxy) <= guard or true_word != word:
        return False
    residual = scale - (1 << h) * 6
    allowance = residual * (shift + a) + (1 << h) * a * distance(6 * phase)
    if (1 << h) * distance((scale * (y // delta) - target) / (1 << h)) > allowance:
        return False

    crossing = False
    for delay in range(4):
        site, j = walk(y, delay)
        intervals = []
        for i in range(delay + 1):
            upper = F(3**i * y_max, 1 << delay)
            pad = 3**delay + 8
            intervals.append((upper / 2 - pad, upper + pad))
        if any(intervals[i][1] >= intervals[i + 1][0] for i in range(delay)):
            return False
        left, right = intervals[j]
        if not left <= site - 8 <= site + 8 <= right:
            return False
        multiplier = F(1 << delay, 3**j)
        lo = multiplier * (site - 8) // delta
        hi = multiplier * (site + 8) // delta
        drift = residual * (F(6**delay + 8 * (1 << delay), 1) / delta + 1)
        if allowance + drift + slope >= guard:
            return False
        crossing |= lo != hi
        # Every real error in [-8,8] gives an inner floor in this range.
        for inner in range(lo, hi + 1):
            if residual * abs(inner - y // delta) > drift:
                return False
            if int(scale * inner) % (1 << h) != word:
                return False
    return crossing == (a == 6)


def main() -> int:
    """Run the exact checks at the selected sizes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    lo = 1 - F(1539, 2 * 971)
    hi = 1 - F(1054, 2 * 665)
    check.check(
        'integer bracket and positive room for either stage length',
        2**1054 < 3**665
        and 3**971 < 2**1539
        and F(3, 20) < lo - F(1, 20) - 9 * hi / 400 - F(1, 1000)
        and hi - F(1, 20) < F(4, 25)
        and F(3, 20) * F(9, 4) - F(3, 50) > F(6, 25)
        and F(13, 100) > F(9, 80),
    )
    for length in (40,) if args.quick else (40, 80, 160):
        check.check(
            f'count transitions and column moments at {length}', columns(length)
        )
    # Each tuple gives the phase numerator, date, progression index,
    # exact first site, and guarded two-bit word.
    cases = [
        (1, 56, 120035, 539458243, 1),
        (3, 56, 210081, 944141620, 3),
        (5, 56, 164012, 737101279, 2),
        (1, 55, 20198, 544643764, 1),
        (3, 55, 27435, 739798529, 2),
        (5, 55, 35036, 944768557, 3),
    ]
    for case in cases[:3] if args.quick else cases:
        check.check(f'four noisy delay bands at entry {case[3]}', entry(*case))
    check.check(
        'boundary exclusion is exercised', entry(5, 56, 131226, 589755476, None)
    )
    check.check('off-grid class breaks the readout', entry(0, 56, 120026, 539417545, 0))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
