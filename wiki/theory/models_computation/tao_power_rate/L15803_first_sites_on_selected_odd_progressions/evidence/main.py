"""Check the covariance formula, adjusted counts and word recovery.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence/main.py
Run at the repository root. No external input. Full mode takes seconds.
Quick mode uses a smaller covariance table and fewer lattice examples.
These exact finite examples do not test limiting probabilities.
"""

from tools import Checker, evidence_parser

from fractions import Fraction
from itertools import combinations
from math import comb


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def walk(x, n):
    j = 0
    for _ in range(n):
        b = x & 1
        j += b
        x = (3 * x + 1) // 2 if b else x // 2
    return x, j


def ceiling(length):
    """Return the least integer at least length^(3/5)."""
    m = 1
    while m**5 < length**3:
        m += 1
    return m


def weighted_pairs(checker, quick):
    # Check every entry of the predictable covariance formula, including
    # the off-diagonal pairs with genuinely negative finite covariances.
    for l in (80,) if quick else (80, 160):
        h = 2 * (l // 40)
        rows = range(15)
        exponents = [ceiling(l) + i - 7 for i in rows]
        m = l // 2 + exponents[7]
        agg = [[0] * 15 for _ in rows]
        for r in range(h + 1):
            terminal = r == h
            for z in range(1 << r):
                terms = []
                for e in exponents:
                    y, j = walk(z * 3**e, r)
                    k = m - e - j
                    if terminal:
                        terms.append(choose(l - h, k))
                    else:
                        diff = choose(l - r - 1, k - 1) - choose(l - r - 1, k)
                        terms.append(diff if y % 2 else -diff)
                for i in rows:
                    for j in rows:
                        agg[i][j] += (
                            (-1 if terminal else 1) * (1 << r) * terms[i] * terms[j]
                        )
        mu = [choose(l, m - e) for e in exponents]
        checker.check(
            f'All 225 covariance identities at length {l}',
            all(agg[i][j] == -mu[i] * mu[j] for i in rows for j in rows),
        )
        vals = [
            [choose(l - h, m - e - walk(z * 3**e, h)[1]) for z in range(1 << h)]
            for e in exponents
        ]
        signs = [
            (
                (1 << h) * sum(u * v for u, v in zip(vals[i], vals[j], strict=True))
                - mu[i] * mu[j]
            )
            for i, j in combinations(rows, 2)
        ]
        checker.check(
            f'Individual covariances of both signs at length {l}',
            min(signs) < 0 < max(signs),
        )
        checker.check(
            f'Strict aggregate variance at length {l}',
            (1 << h) * sum(sum(row) ** 2 for row in zip(*vals, strict=True))
            > sum(mu) ** 2,
        )


def genuine_pinning(checker):
    identity = slope = True
    # At a real shortcut representative, condition on a fixed low prefix.
    # Count the last block by enumerating the surrogate low word and adding
    # the exact residual. Compare to enumerating the actual paths.
    t, k, init, offset, target = 15, 2, 2, -5, 9
    l1, h1, m1 = 10, 3, 8
    l2, h2, m2 = 5, 2, 4
    base = (1 << t) + 1

    def state(v, u):
        y, j = walk(3**init * v + offset, u)
        return y, j + init

    def statistic(z, l, h, m):
        return sum(choose(l - h, m - i - walk(3**i * z, h)[1]) for i in range(m + 1))

    def word(v, l, m):
        return (3 ** (target - m) * v) >> (t - l)

    direct = exact = changed = valid = 0
    for v in range(base, base + (1 << t), 1 << k):
        if state(v, t)[1] != target:
            continue
        if not 0 <= m1 - target + state(v, t - l1)[1] <= m1:
            continue
        if not 0 <= m2 - target + state(v, t - l2)[1] <= m2:
            continue
        direct += statistic(word(v, l1, m1), l1, h1, m1) * statistic(
            word(v, l2, m2), l2, h2, m2
        )
        valid += 1

    for v in range(base, base + (1 << (t - l2)), 1 << k):
        if not 0 <= m1 - target + state(v, t - l1)[1] <= m1:
            continue
        y, k1 = state(v, t - l2)
        i2 = m2 - target + k1
        if not 0 <= i2 <= m2:
            continue
        weight = statistic(word(v, l1, m1), l1, h1, m1)
        z = word(v, l2, m2)
        residual = y - 3**i2 * z
        y0, k0 = state(v, k)
        w0 = y0 - Fraction(3**k0 * v, 1 << k)
        factor = Fraction(3 ** (k1 - k0), 1 << (t - l2 - k))
        corr = y - factor * y0
        frac = Fraction(3 ** (target - m2) * v, 1 << (t - l2)) - z
        identity &= residual == 3**i2 * frac + factor * w0 + corr
        w = v + (1 << (t - l2))
        slope &= state(w, t - l2)[0] - 3**i2 * word(w, l2, m2) == residual
        for zz in range(1 << h2):
            value = weight * statistic(zz, l2, h2, m2)
            j2 = walk(3**i2 * zz + residual, h2)[1]
            j_wrong = walk(3**i2 * zz, h2)[1]
            exact += value * choose(l2 - h2, target - k1 - j2)
            changed += value * choose(l2 - h2, target - k1 - j_wrong)
    checker.check(
        f'Residual identity with {valid} counted paths', identity and valid > 0
    )
    checker.check('Residual independent of the remaining quotient', slope)
    checker.check('Direct and sequential conditional counts agree', direct == exact > 0)
    checker.check('Dropping the residual changes the exact count', changed != direct)


def clock(n):
    # Largest multiple t of four with 2^t / 3^(t/2) <= 2^n.
    t = 0
    y = 1 << n
    while (1 << (t + 4)) <= 9 * y:
        t += 4
        y *= 9
    return t


def readout(q, h, c, t, m_guard, data):
    # The actual departures repeat 1100. Each four-step image is
    # (9x+5)/16, and 5/7 is the fixed point of that affine branch.
    path = word = True
    Q = q * h
    j = t // 2
    top, low = t + m_guard, j - m_guard
    n = ((5 - 7 * h * c) * pow(7 * Q, -1, 1 << t)) % (1 << t) + (1 << t)
    x = h * (q * n + c)
    y = x
    for _ in range(t // 4):
        path &= y % 16 == 3
        prev = y
        # In the 1100 block all three earlier images exceed its starting value.
        path &= (3 * y + 1) > 2 * y and (9 * y + 5) > 8 * y
        y = (9 * y + 5) // 16
        path &= prev > y
    path &= walk(x, t) == (y, j)
    path &= y == ((3**j * x + 5 * ((1 << t) - 3**j) // 7) >> t)
    path &= n <= y
    inner = (y << top) // (Q * 3**low)
    mismatch = tested = 0
    for l, H, m in data:
        outer = (Q * 3 ** (low - m) * inner) >> (top - l)
        den = 1 << (t - l)
        raw = 3 ** (j - m) * x
        if min(raw % den, (-raw) % den) * (1 << (4 * m_guard)) <= den:
            continue
        r = 4 * ((t - l) // 8)
        V = (3 ** (r // 2) * x) >> r
        fair = (3 ** (j - m - r // 2) * V) >> (t - l - r)
        word &= raw // den == fair
        mismatch += (outer - fair) % (1 << H) != 0
        tested += 1
    return tested, mismatch, path, word


def nested(checker, quick):
    # Two exact lengths with a short guard for the finite examples.
    n, guard = 2100, 8
    t = clock(n)
    top, low = t + guard, t // 2 - guard
    lo, hi = 5 << (n - 2), 7 << (n - 2)
    data = []
    nested_ok = True
    for length in (1024, 4096):
        h = 2 * (length // 40)
        m = length // 2 + ceiling(length)
        coeff = 3 ** (low - m)
        grid = 1 << (top - length + h)
        tol = 1 << (top - length - 10 * guard)
        center = ((lo + hi) * coeff + grid) // (2 * grid)
        left = (center * grid - tol + coeff - 1) // coeff
        right = (center * grid + tol) // coeff
        nested_ok &= lo <= left < right <= hi
        lo, hi = left, right
        data.append((length, h, m))
    checker.check('Two complete nested intervals of moduli', nested_ok)
    eligible = errors = mutated = 0
    good = read = True
    for i in range(1, 3 if quick else 8):
        q = (lo + i * (hi - lo) // 8) | 1
        checked, failed, path, word = readout(q, 1, 0, t, guard, data)
        good &= lo < q < hi and path
        read &= word
        eligible += checked
        errors += failed
        mutated += readout(q + (1 << (n - 9)), 1, 0, t, guard, data)[1]
    checker.check('Actual descending four-step blocks enter at the final date', good)
    checker.check('The intermediate quotient gives the same guarded words', read)
    checker.check(
        f'Exact site formula in {eligible} guarded cases', errors == 0 and eligible > 0
    )
    checker.check('Changing the modulus breaks at least one equality', mutated > 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    weighted_pairs(checker, args.quick)
    genuine_pinning(checker)
    nested(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
