"""Check the finite contraction cover and examples of high cycles in L16044.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16044_high_cycles_by_bounded_changes/evidence/main.py
Both modes certify every required anchor class, replay three cycles, and
construct one-octave examples. Full mode adds larger periods. Exact integer
arithmetic takes a few seconds or less. No asymptotic estimate is tested.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser


def step(x: int, b: int = 0) -> int:
    """Take one shortcut with optional increment on odds."""
    return (3 * x + 1) // 2 + b if x % 2 else x // 2


def cover(check: Checker) -> None:
    """Split each failed residue. Keep all reachable endpoint and count pairs."""
    pending = {3: {(3, 0)}}
    covered = skipped = 0
    for t in range(1, 25):
        next_classes = {}
        for start, states in pending.items():
            for bit in (0, 1):
                child = start + bit * 2 ** (t + 1)
                if t == 10 and child == 4095:
                    skipped += 2 ** (24 - t)
                    continue
                outputs = set()
                for x, count in states:
                    z = x + bit * 4 * 3**count
                    outputs.add((step(z), count + z % 2))
                    if z % 2:
                        outputs.add((step(z, 2), count + 1))
                if any(y % 4 == 3 and 3**k < 2**t for y, k in outputs):
                    covered += 2 ** (24 - t)
                else:
                    next_classes[child] = outputs
        pending = next_classes
    check.check('12 or more factors of two', skipped == 2**14)
    check.check('all other anchors', covered == 2**24 - 2**14 and not pending)


def single_changes(check: Checker) -> None:
    """Verify one exact closed lap with only one change for each increment."""
    for b, x, minimum, period in [
        (1, 433, 155, 46),
        (2, 167, 91, 27),
        (3, 233, 91, 27),
    ]:
        y = step(x, b)
        lap = {x}
        for _ in range(period - 1):
            lap.add(y)
            y = step(y)
        check.check(
            f'one change by {b}',
            x % 2 == 1
            and x % 3 != 0
            and y == x
            and len(lap) == period
            and min(lap) == minimum,
        )


def balanced(p: int, q: int, r: int, depth: int) -> tuple[list[int], dict[int, int]]:
    """Find an exact fixed point by bracketing on the initial progression."""
    if gcd(p, q) != 1 or not 3 ** (q * q) < 2 ** (p * q) < 2 * 3 ** (q * q):
        raise ValueError('not an upper approximation')
    base = 2 ** (3 * depth + 1) * 3 ** (2 * depth + 1)
    dates = [i * p // q for i in range(q + 1)]
    gaps = [dates[i + 1] - dates[i] for i in range(q)]
    den = 2**p - 3**q
    num = sum(3 ** (q - 1 - i) << dates[i] for i in range(q))
    residues = []
    for a in gaps:
        residues.append(num * pow(den, -1, base) % base)
        num, remainder = divmod(3 * num + den, 2**a)
        if remainder:
            raise ValueError('invalid rational cycle')
    residues.append(residues[0])
    blocks = []
    for k in range(r):
        i = k * q // r
        j = (k + 1) * q // r
        scale = 2 ** (dates[j] - dates[i])
        power = 3 ** (j - i - 1)
        offset = sum(3 ** (j - 1 - k1) << (dates[k1] - dates[i]) for k1 in range(i, j))
        blocks.append((i, j, scale, power, offset, pow(power, -1, scale)))

    def walk(x: int, edits: dict[int, int] | None = None) -> int:
        for i, j, scale, power, offset, inverse in blocks:
            raw = 3 * power * x + offset
            diff, rem = divmod(scale * residues[j] - raw, base)
            if rem:
                raise ValueError('wrong class')
            e = diff * inverse % scale or scale
            if edits is not None:
                edits[i] = base * e
            x, rem = divmod(raw + power * base * e, scale)
            if rem or x % base != residues[j]:
                raise ValueError('incorrect block landing')
        return x

    lo = residues[0]
    hi = lo + base
    while walk(hi) > hi:
        hi = lo + 2 * (hi - lo)
    while hi - lo > base:
        mid = lo + ((hi - lo) // (2 * base)) * base
        if walk(mid) > mid:
            lo = mid
        else:
            hi = mid
    x = lo if walk(lo) == lo else hi
    edits = {}
    if walk(x, edits) != x:
        raise ValueError('no fixed point at crossing')

    sites = []
    swaps = {}
    for i, a in enumerate(gaps):
        if x % base != residues[i] or x % 2 == 0:
            raise ValueError('prescribed site not attained')
        sites.append(x)
        change = edits.get(i, 0)
        if change:
            v = x + change // 3
            swaps[x], swaps[v] = v, x
        x, rem = divmod(3 * x + 1 + change, 2**a)
        if rem or x % 2 == 0:
            raise ValueError('gap not exact')
    if x != sites[0]:
        raise ValueError('not closed')
    return sites, swaps


def inverse(root: int, depth: int, swaps: dict[int, int]) -> None:
    """Check parity and short gap lists by matching actual predecessors."""
    for odd in (False, True):
        paths = [(root, root)]
        for j in range(depth):
            new = []
            for u, v in paths:
                if (u - v) % (2 ** (3 * depth) * 3 ** (2 * depth - j)):
                    raise ValueError('inverse label disagreement')
                if not odd:
                    new.append((2 * u, 2 * v))
                for a in range(1, 5 if odd else 2):
                    x, left = divmod((u << a) - 1, 3)
                    y, right = divmod((v << a) - 1, 3)
                    if (left == 0) != (right == 0):
                        raise ValueError('missing inverse edge')
                    if left:
                        continue
                    y = swaps.get(y, y)
                    if step(x) != u << (a - 1) or step(swaps.get(y, y)) != v << (a - 1):
                        raise ValueError('invalid parent')
                    new.append((x, y))
            paths = new


def replay(check: Checker, p: int, q: int, r: int, depth: int) -> None:
    """Check the site list against the resulting integer map."""
    sites, swaps = balanced(p, q, r, depth)
    if len(set(sites)) != q or max(sites) >= 2 * min(sites):
        raise ValueError('failed octave or simplicity')
    if len(swaps) != 2 * r or len(set(sites).intersection(swaps)) != r:
        raise ValueError('wrong pair count')
    base = 2 ** (3 * depth + 1) * 3 ** (2 * depth + 1)
    for i, x in enumerate(sites):
        v = swaps.get(x, x)
        if not 0 <= 3 * (v - x) <= 4 * base * 3 ** ((q + r - 1) // r):
            raise ValueError('invalid cap')
        if any(x < z <= v for z in sites):
            raise ValueError('partner collision')
        a = (i + 1) * p // q - i * p // q
        if step(v) != sites[(i + 1) % q] << (a - 1):
            raise ValueError('wrong cycle edge')
        if x != v:
            inverse(sites[(i + 1) % q], depth, swaps)
    for x, y in swaps.items():
        if swaps[y] != x or step(y) <= x:
            raise ValueError('invalid transposition')
        u = v = x
        for _ in range(2 * depth):
            u = step(u)
            v = step(swaps.get(v, v))
            if (u - v) % 6**depth:
                raise ValueError('forward congruence failed')
    length = 1
    while 3**length <= min(sites):
        length += 1
    check.check(f'period {q}, changes {r}, depth {depth}', q <= (r + 1) * length + 1)


def main() -> int:
    """Check the complete small-valuation cover and finite cycle examples."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    cover(check)
    single_changes(check)
    for r in range(1, 6):
        replay(check, 8, 5, r, 2)
    if not args.quick:
        for r in range(1, 42):
            replay(check, 65, 41, r, 3)
        for r in (1, 7, 31, 153, 306):
            replay(check, 485, 306, r, 4)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
