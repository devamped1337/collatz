"""Check duration lists, local lifting, tangent maps and translated overlap.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/evidence/main.py
Uses the shared tools, integers and the standard library.
No input files. Quick mode goes through four trits in the averaging
test and full mode through six. Both take seconds or less. These tests
of finite identities do not establish the statements about limits.
"""

from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def prefix(gaps, mod):
    h = x = 0
    for j, g in enumerate(gaps):
        h += g
        x += 3**j * pow(2, -h, mod)
    return x % mod, h


def durations(n):
    mod = 3**n
    least = {}
    for bound in range(n, 2 * n + 1):
        seen = set()
        for times in combinations(range(1, bound + 1), n):
            x = sum(3**j * pow(2, -h, mod) for j, h in enumerate(times)) % mod
            if x in least and least[x] > times[-1]:
                return False
            least[x] = min(times[-1], least.get(x, times[-1]))
            seen.add(x)
        if set(least) != seen or len(seen) > comb(bound, n):
            return False
    return all(x % 3 and h >= n for x, h in least.items())


def lifts(n):
    mod = 3**n
    for r in range((n - 2) // 2 + 1):
        for u, v, w in ((1, 1, 2), (3, -2, 5), (0, 1, 0), (3, 0, -1)):
            rows = {}
            counts = {}
            for x in range(mod):
                if (3 * u * x * x + 2 * v * x + w) % 3 ** (r + 1) == 0:
                    continue
                y = (u * x**3 + v * x * x + w * x) % mod
                key = (y, x % 3 ** (r + 1))
                if rows.setdefault(key, x % 3 ** (n - r)) != x % 3 ** (n - r):
                    return False
                counts[y] = counts.get(y, 0) + 1
            if max(counts.values(), default=0) > 3 ** (2 * r + 1):
                return False
    return True


def tangents(m):
    mod = 3 ** (2 * m)
    words = [
        tuple(1 + ((i + 2) * a + b * i * i) % 7 for i in range(2 * m))
        for a in range(1, 5)
        for b in range(1, 4)
    ]
    signs = set()
    for u in words:
        x, _ = prefix(u, mod)
        for v in words:
            y, _ = prefix(v, mod)
            for rx in range(m - 1):
                for ry in range(m - 1):
                    r = max(rx, ry)
                    lx, ly = m + r - rx, m + r - ry
                    t = 3 ** (m - r)
                    bu, hu = prefix(u[:lx], mod)
                    bv, hv = prefix(v[:ly], mod)
                    tx, _ = prefix(u[lx:], t)
                    ty, _ = prefix(v[ly:], t)
                    value = 3**rx * (bu * bu - x * x) + 3**ry * (bv - y)
                    if value % 3 ** (m + r) or bu % 3 == 0:
                        return False
                    w = (-2 * bu) % t
                    a = (pow(2, hv - hu, t) * w) % t
                    b = -pow(2, hv, t) * (value // 3 ** (m + r))
                    if (ty - a * tx - b) % t:
                        return False
                    if (
                        3 ** (r - rx) * 3**rx * 2 * x + w * 3 ** (r - ry) * 3**ry
                    ) % 3**m:
                        return False
                    signs.add((rx > ry, rx < ry, hv > hu, hv < hu))
    return len(signs) >= 6


def trits(n):
    """Unnormalized trit probabilities at bias two thirds."""
    weights = {0: 1}
    for k in range(1, n + 1):
        t = 2 * 3 ** (k - 1)
        mod = 3**k
        nxt = [0] * mod
        for g in range(1, t + 1):
            factor = 2 * 3 ** (t - g)
            mul = pow(2, -g, mod)
            for x, w in weights.items():
                nxt[((3 * x + 1) * mul) % mod] += w * factor
        if sum(nxt) != (3**t - 1) * sum(weights.values()):
            raise ArithmeticError('incorrect geometric normalization')
        weights = {x: w for x, w in enumerate(nxt) if w}
    return weights


def averaging(n):
    mod = 3**n
    f = [(x + 3 * x * x) % mod for x in range(mod)]
    weights = trits(n)
    if sorted(f) != list(range(mod)) or set(weights) != {
        x for x in range(mod) if x % 3
    }:
        return False
    cap = 2 * sum(weights.values()) // len(weights)
    for r in (1, 2):
        step = 3**r
        for b0 in range(0, step, 3):
            left = {
                f[x]: w for x, w in weights.items() if f[x] % step == 1 and w <= cap
            }
            right = {
                y: w for y, w in weights.items() if y % step == 1 + b0 and w <= cap
            }
            direct = sum(
                min(w, right.get((z + b) % mod, 0))
                for b in range(b0, mod, step)
                for z, w in left.items()
            )
            pairs = sum(min(w, v) for w in left.values() for v in right.values())
            if direct != pairs or cap * direct < sum(left.values()) * sum(
                right.values()
            ):
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    top = 4 if args.quick else 6
    checker.check(
        'Duration lists and least durations',
        all(durations(n) for n in range(1, top + 2)),
    )
    checker.check(
        'Lifts with bounded derivative valuations',
        all(lifts(n) for n in range(2, top + 2)),
    )
    checker.check('Two cuts at unequal derivative valuations', tangents(top))
    checker.check(
        'Translated quadratic and truncated atoms',
        all(averaging(n) for n in range(2, top + 1)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
