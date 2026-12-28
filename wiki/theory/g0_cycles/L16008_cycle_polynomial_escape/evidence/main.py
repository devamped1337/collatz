"""Check the cycle polynomial, power gap, control paths and two-place potentials.

uv run --no-sync python wiki/theory/g0_cycles/L16008_cycle_polynomial_escape/evidence/main.py
Run from the repository root with the standard library and tools, without
external inputs. Allow seconds for exact integer and rational arithmetic.
Quick mode samples shorter words and fewer schedules, retaining the full
power gap certificate. Finite paths do not decide escape or rule out cycles.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm

from tools import Checker, evidence_parser


def require(test, message):
    if not test:
        raise RuntimeError(message)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def odd_step(x, a=3, c=1):
    z = a * x + c
    g = val(z, 2)
    return z >> g, g


def trap(x, m):
    return m if x == m else T(x)


def val(n, p):
    require(n != 0, 'valuation of zero')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vq(x, p):
    return val(x.numerator, p) - val(x.denominator, p)


def trim(f):
    a = list(f)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def dense(d):
    return trim(d.get(i, 0) for i in range(1 + max(d, default=-1)))


def mul(f, h):
    a = [0] * (len(f) + len(h) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(h):
                a[i + j] += x * y
    return trim(a)


def monic_div(f, h):
    require(h and h[-1] == 1, 'monic division')
    a = list(f)
    b = [0] * max(0, len(f) - len(h) + 1)
    for i in reversed(range(len(b))):
        x = a.pop()
        b[i] = x
        if x:
            for j, y in enumerate(h[:-1]):
                a[i + j] -= x * y
    return trim(b), trim(a)


@lru_cache(None)
def phi_poly(m):
    f = (-1,) + (0,) * (m - 1) + (1,)
    for j in range(1, m):
        if m % j == 0:
            f, rem = monic_div(f, phi_poly(j))
            require(not rem, 'cyclotomic division')
    return f


def evaluate(f, x, mod=0):
    b = 0
    for a in reversed(f):
        b = b * x + a
        if mod:
            b %= mod
    return b


@lru_cache(None)
def possible_orders(n):
    bound = 2 * n * n
    ph = list(range(bound + 1))
    for i in range(2, bound + 1):
        if ph[i] == i:
            for j in range(i, bound + 1, i):
                ph[j] -= ph[j] // i
    return tuple((m, ph[m]) for m in range(1, bound + 1) if ph[m] <= n)


@lru_cache(None)
def factor_torsion(f):
    require(f and f[0], 'nonzero polynomial')
    r, orders = f, []
    for m, h in possible_orders(len(f) - 1):
        if len(r) <= h:
            continue
        phi = phi_poly(m)
        require(len(phi) == h + 1, 'totient')
        while len(r) > h:
            q, rem = monic_div(r, phi)
            if rem:
                break
            r = q
            orders.append(m)
    rebuilt = r
    for m in orders:
        rebuilt = mul(rebuilt, phi_poly(m))
    require(rebuilt == f, 'factor reconstruction')
    return tuple(orders), r


def determinant(matrix):
    a = [row[:] for row in matrix]
    k = len(a)
    if not k:
        return 1
    last = sign = 1
    for j in range(k - 1):
        i = next((i for i in range(j, k) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[j][j]
        for u in range(j + 1, k):
            for v in range(j + 1, k):
                q, r = divmod(a[u][v] * pivot - a[u][j] * a[j][v], last)
                require(not r, 'Bareiss division')
                a[u][v] = q
        last = pivot
    return sign * a[-1][-1]


def resultant(f, h):
    n, m = len(f) - 1, len(h) - 1
    rows = [[0] * i + list(f[::-1]) + [0] * (m - i - 1) for i in range(m)]
    rows += [[0] * i + list(h[::-1]) + [0] * (n - i - 1) for i in range(n)]
    return determinant(rows)


def binom_poly(n, a, b=1):
    return (-a,) + (0,) * (n - 1) + (b,)


def cyclo_bound(t, mod, ell, m, p0, s0, u, v):
    b = gcd(mod, evaluate(phi_poly(m), t, mod))
    h = isqrt(m * ell)
    seen = {}
    for i, j in product(range(h + 1), repeat=2):
        index = ((i * p0 + j * s0) % m, (i * v - j * u) % ell)
        z = (1 << i) * 3**j
        if index in seen:
            diff = abs(z - seen[index])
            require(0 < diff < 6**h and diff % b == 0, 'two-generator collision')
            return b
        seen[index] = z
    raise RuntimeError('missing collision')


def bezout(p0, s0):
    u = pow(p0, -1, s0)
    v = (1 - u * p0) // s0
    require(u * p0 + v * s0 == 1, 'Bezout')
    return u, v


def norm_poly(terms, ell):
    # Terms are pairs of exponents. Multiply over primitive phases.
    acc = {(0, 0): 1}
    for a in range(1, ell + 1):
        if gcd(a, ell) == 1:
            tmp = {}
            for (i, j), c in acc.items():
                for k, h in terms:
                    key = (i + k, (j + a * h) % ell)
                    tmp[key] = tmp.get(key, 0) + c
            acc = tmp
    rows = {}
    for (i, j), c in acc.items():
        rows.setdefault(i, {})[j] = c
    out = {}
    for i, row in rows.items():
        rem = monic_div(dense(row), phi_poly(ell))[1]
        require(len(rem) <= 1, 'integral phase norm')
        if rem:
            out[i] = rem[0]
    if not out:
        return ()
    return dense({i - min(out): c for i, c in out.items()})


def primitive(gaps):
    n = len(gaps)
    return not any(n % i == 0 and gaps == gaps[i:] + gaps[:i] for i in range(1, n))


def projection(gaps, pos, num, delta, full):
    p, s = len(gaps), sum(gaps)
    d = gcd(p, s)
    p0, s0 = p // d, s // d
    u, v = bezout(p0, s0)
    es = [p0 * i - s0 * j for j, i in enumerate(pos)]
    terms = [
        (e - min(es), (v * i + u * j) % d) for j, (i, e) in enumerate(zip(pos, es))
    ]
    D = abs(delta)
    t = pow(2, u, D) * pow(3, v, D) % D
    y = pow(2, s0, D) * pow(3, -p0, D) % D
    require(pow(t, p, D) == pow(2, d, D) and pow(t, s, D) == pow(3, d, D), 'powers')
    z = sum(pow(t, e, D) * pow(y, h, D) for e, h in terms)
    require(
        (z * pow(t, min(es), D) * pow(3, p - 1, D) - num) % D == 0, 'torus evaluation'
    )
    if d == 1:
        require(len(set(e % p for e in es)) == p, 'complete residue system')
    if not full:
        if s == p:
            require(gcd(D, num) == D and all(e == 0 for e in es), 'all odd')
            require({h for e, h in terms} == set(range(p)), 'all phases')
        return None
    answer, prod = [], 1
    for ell in range(1, d + 1):
        if d % ell:
            continue
        phi = phi_poly(ell)
        k = len(phi) - 1
        mod = abs(
            sum(c * (1 << (s0 * i)) * 3 ** (p0 * (k - i)) for i, c in enumerate(phi))
        )
        prod *= mod
        require(D % mod == 0 and evaluate(phi, y, mod) == 0, 'component')
        f = norm_poly(terms, ell)
        g = gcd(num, mod)
        if (
            ell == d
            and d > 1
            and sum(
                d % r == 0 and all(r % j for j in range(2, r)) for r in range(2, d + 1)
            )
            == 1
        ):
            require(bool(f) == primitive(gaps), 'prime power vanishing')
        if not f:
            require(g == mod, 'zero component')
            answer.append((ell, mod, g, (), (), ()))
            continue
        require(
            sum(map(abs, f)) <= p**k and len(f) - 1 <= k * (max(es) - min(es)),
            'norm bounds',
        )
        require(evaluate(f, t, g) == 0, 'norm divisibility')
        require(max(abs(f[0]), abs(f[-1])) <= d**k, 'extreme coefficient')
        if ell == 1:
            require(gcd(evaluate(f, t, mod), mod) == g, 'exact gcd')
            require(
                not monic_div(f, (1,) * p0)[1]
                and gcd(evaluate((1,) * p0, t, mod), mod) == 1,
                'mechanical divisor',
            )
        orders, r = factor_torsion(f)
        paid = 1
        for m in orders:
            paid *= cyclo_bound(t, mod, ell, m, p0, s0, u, v)
        b = gcd(evaluate(r, t, mod), mod)
        require((paid * b) % g == 0, 'factor budget')
        if len(r) > 1:
            for a, h in ((1, 0), (0, 1), (2, -1), (3, -2)):
                n = ell * (a * p0 + h * s0)
                if not n:
                    continue
                if n < 0:
                    a, h, n = -a, -h, -n
                A = (1 << (ell * max(a, 0))) * 3 ** (ell * max(h, 0))
                B = (1 << (ell * max(-a, 0))) * 3 ** (ell * max(-h, 0))
                res = abs(resultant(r, binom_poly(n, A, B)))
                require(res % b == 0, 'residual resultant')
                if ell == 1 or abs(r[-1]) == abs(r[0]) == 1:
                    require(res > 0, 'unit exclusion')
                require(
                    res <= (A + B) ** (len(r) - 1) * sum(map(abs, f)) ** n,
                    'Mahler upper',
                )
        answer.append((ell, mod, g, f, orders, r))
    require(prod == D, 'component product')
    return answer


@lru_cache(None)
def word(gaps, full=True):
    p, s, pos, n = len(gaps), sum(gaps), [], 0
    for g in gaps:
        require(g > 0, 'positive gap')
        pos.append(n)
        n += g
    D = (1 << s) - 3**p
    f = dense({i: 3 ** (p - 1 - j) for j, i in enumerate(pos)})
    num = evaluate(f, 2)
    require(
        f[-1] == 1 and f[0] > sum(f[1:]) and f[0] == 3 ** (p - 1), 'Mahler equality'
    )
    dual = tuple(1 << i for i in reversed(pos))
    require(dual[0] > sum(dual[1:]) and evaluate(dual, 3) == num, 'dual')
    if full:
        require(resultant((-2, 1), f) == num, 'linear evaluation')
        require(resultant(f, binom_poly(s, 3**p)) % gcd(num, D) == 0, 'word resultant')
    elif p == s:
        require(
            mul((-3, 1), f) == binom_poly(s, 3**p) and num == -D, 'geometric resultant'
        )
    spec = projection(gaps, pos, num, D, full)
    return num, D, abs(D) // gcd(num, D), spec


def height_gap(error, time):
    if not error:
        return 1
    b = max(1, Q(2) ** (time - vq(error, 2)))
    t = max(1, Q(3) ** (-vq(error, 3)))
    real = max(1, abs(error) * Q(1, 1 << (time - 1)))
    require(b * t * real >= 2, 'one-bit height gap')
    return b * t * real


def ledger(zs, gaps, q=1, full=True):
    n = len(gaps)
    require(
        n + 1 == len(zs) and all(x > 0 and x % 2 and gcd(x, q) == 1 for x in zs), 'grid'
    )
    N, D, price, spec = word(tuple(gaps), full)
    if not full:
        word(tuple(gaps[:4]))
    P, A, bill, error = Q(1), 0, Q(0), Q(0)
    errs = []
    for i, g in enumerate(gaps):
        x, y = zs[i : i + 2]
        e = (y << g) - 3 * x - 1
        errs.append(e)
        if e:
            require(e > 0 or e % 5 != 0, 'weaker filter on edited examples')
        require((height_gap(Q(e, 3), g) == 1) == (e == 0), 'local height')
        require(Q(max(x, q), q) == max(1, Q(x, q)), 'rational height')
        if e == 0:
            require(y <= x << g, 'native height upper')
        a = P * Q(1, 3)
        L = P * Q(1 << g, 3)
        require(P == L * Q(3, 1 << g) and L * Q(1, 1 << g) == a, 'adjoint')
        require(vq(a, 2) == A and vq(a, 3) == -1 - i, 'local norms')
        require(P == Q(1 << A, 3**i), 'place product')
        require(P * x - bill == zs[0] + error, 'compensated Hamiltonian')
        for u in (0, 1):
            h = L * Q(3 * x + u, 1 << g) - bill
            require(h == P * x - bill + a * u and h <= P * x - bill + a, 'switching')
        if e:
            j, k = vq(a * e, 2), vq(a * e, 3)
            cofactor = abs(e) // ((1 << val(e, 2)) * 3 ** val(e, 3))
            require(
                abs(a * e) * Q(2) ** (-j) * Q(3) ** (-k) == cofactor >= 1,
                'defect product',
            )
        bill += a
        error += a * e
        A += g
        P = L
    require(P * zs[-1] - zs[0] == bill + error and bill == Q(N, 3**n), 'open action')
    require(D == (1 << A) - 3**n, 'slope')
    require(
        P * zs[-1] - zs[0] - bill * q
        == sum(
            (
                Q(1 << sum(gaps[:i]), 3 ** (i + 1)) * (e + 1 - q)
                for i, e in enumerate(errs)
            ),
            Q(0),
        ),
        'rational action',
    )
    if zs[0] == zs[-1]:
        require(error * 3**n == D * zs[0] - N, 'cycle equation')
    if error:
        require(
            abs(error) * Q(2) ** (-vq(error, 2)) * Q(3) ** (-vq(error, 3)) >= 1,
            'global gap',
        )
    require((height_gap(error, A) == 1) == (error == 0), 'endpoint height')
    require(P * Q(2) ** (-vq(P, 2)) * Q(3) ** (-vq(P, 3)) == 1, 'capacity frame change')
    require(
        Q(sum(g << (n - i - 1) for i, g in enumerate(gaps)), 1 << n) > 0, 'input energy'
    )
    return price, errs, error, spec


def cube(gaps):
    n = len(gaps)
    A = [sum(gaps[:i]) for i in range(n + 1)]
    c = [Q(1 << A[i], 3 ** (i + 1)) for i in range(n)]
    P = Q(1 << A[-1], 3**n)
    actions = {
        bits: sum(a * x for a, x in zip(c, bits))
        for bits in product(range(2), repeat=n)
    }
    m = 1 << n
    require(
        len(set(actions.values())) == m and max(actions.values()) == sum(c), 'maximum'
    )
    want = sum(g << (n - 1 - i) for i, g in enumerate(gaps))
    # Raise capacities to the leaf count to clear all exponents.
    real = sum(c) * Q(1, 4)
    raw = Q(2) ** (-want) * Q(3) ** (m * n - m + 1) * real**m
    terminal = (
        Q(2) ** (m * A[-1] - want)
        * Q(3) ** (1 - m)
        * (real * Q(P.denominator, P.numerator)) ** m
    )
    require(raw == terminal, 'adelic capacity product')
    for bits, x in actions.items():
        E2, E3 = A[-1], n
        for other, y in actions.items():
            if other == bits:
                continue
            indices = [k for k, (a, b) in enumerate(zip(bits, other)) if a != b]
            j, k = vq(x - y, 2), vq((x - y) * Q(P.denominator, P.numerator), 3)
            require(
                j == A[min(indices)] and k == n - 1 - max(indices), 'first and last'
            )
            E2 += j
            E3 += k
        require((E2, E3) == (want, m - 1), 'equilibrium potential')
    return m


def long_orbit(start, a, n):
    zs, gaps = [start], []
    for _ in range(n):
        y, g = odd_step(zs[-1], a, 1)
        zs.append(y)
        gaps.append(g)
    return zs, gaps


def controls(checker, quick):
    # Multiplier, offset, start, gaps, denominator for the native word.
    rows = (
        (3, 1, 1, [2], 1),
        (3, -1, 1, [1], 1),
        (3, -1, 5, [1, 2], 1),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4], 1),
        (3, 5, 19, [1, 1, 3], 5),
        (3, 7, 5, [1, 3], 7),
        (3, 7, 7, [2], 1),
        (3, 1, Q(1, 17), [2, 5], 17),
        (3, 1, Q(19, 5), [1, 1, 3], 5),
        (5, 1, 1, [1, 4], 23),
        (5, 1, 13, [1, 1, 5], 101),
        (5, 1, 17, [1, 3, 3], 101),
    )
    rotations = 0
    for a, c, x, gaps, target in rows:
        q, zs = x.denominator, [x.numerator]
        for g in gaps:
            z, h = odd_step(zs[-1], a, q * c)
            require(g == h, 'prescribed gap')
            zs.append(z)
        require(zs[0] == zs[-1], 'cycle')
        for j in range(len(gaps)):
            seq = zs[j:-1] + zs[: j + 1]
            w = gaps[j:] + gaps[:j]
            price, errs, cost, _ = ledger(seq, w, q)
            require(
                price == target and errs == [(a - 3) * s + q * c - 1 for s in seq[:-1]],
                'cycle gate',
            )
            require(bool(cost) == (a != 3 or q * c != 1), 'action gate')
            rotations += 1
        cube(gaps)
    checker.check('Twelve laps with affine and rational controls', rotations == 30)
    zs, gaps = long_orbit(7, 5, 512)
    _, errors, cost, _ = ledger(zs, gaps, full=False)
    checker.check(
        'Finite multiplier-five sample from seven',
        len(set(zs)) == 513
        and all(e == 2 * x for e, x in zip(errors, zs))
        and cost > 0
        and sum(gaps) == 1031
        and zs[-1].bit_length() == 161,
    )
    cube(gaps[:5])
    x = 445
    require(odd_step(x) == (167, 3), 'native exit')
    for branch, first, edit, numerator in (
        (167, 668, -2, 2489098937),
        (83, 664, -8, 2603890193),
        (41, 656, -24, 3292637729),
    ):
        seq = [x]
        for _ in range(27):
            t = seq[-1]
            seq.append(first if t == x else 250 if t == 167 else T(t))
        ix = [i for i, t in enumerate(seq) if t % 2]
        zs = [seq[i] for i in ix]
        gaps = [b - a for a, b in zip(ix, ix[1:])]
        require(
            zs[1] == branch
            and zs[-1] == x
            and len(gaps) == 17
            and sum(gaps) - len(gaps) == 10,
            '445 realization',
        )
        price, errors, cost, _ = ledger(zs, gaps)
        require(
            price == 5077565 and cost < 0 and [e for e in errors if e] == [edit],
            '445 ledger',
        )
        cube(gaps[:5])
        checker.check(
            f'One edit on the lap from 445 via {branch}',
            ix[-1] == 27 and word(tuple(gaps))[0] == numerator,
        )
    m = 10**12 + 3
    require(trap(m, m) == m and all(trap(i, m) == T(i) for i in range(1, 4097)), 'trap')
    require(ledger([m, m], [1])[1] == [-m - 1], 'trap price')
    cube([1])
    zs, gaps = long_orbit(m, 3, 77)
    require(zs[-1] == 1 and 1 not in zs[:-1] and sum(gaps) == 162, 'native trap site')
    require(ledger(zs, gaps, full=False)[2] == 0, 'native M')
    checker.check('Native and edited departures at the trap', T(m) != trap(m, m))
    # A weaker filter accepts the spurious gap-one edge from five to three.
    err = 2 * 3 - 3 * 5 - 1
    checker.check(
        'A negative multiple of five can pass the weaker filter',
        err < 0 and err % 5 == 0,
    )
    ready_paths(checker, quick)


def ready(z, q, n):
    m = 2 * (q & -q)
    zs = [z]
    for _ in range(n):
        x = zs[-1]
        require(x % 3 and (x + 1) % m == 0, 'ready input')
        y = T(x)
        if (y + 1) % m:
            y += q
        require(y % 3 and (y + 1) % m == 0 and 3 * y >= 4 * x, 'ready output')
        zs.append(y)
    price, errors, cost, _ = ledger(zs, [1] * n, full=False)
    require(price == 1 and set(errors) == {0, 2 * q} and cost * q > 0, 'ready gate')
    return errors.count(2 * q)


def ready_paths(checker, quick):
    links = paths = changes = 0
    for s, odd, x in product(
        range(3 if quick else 9), (3, 9, 15, 75), (5, 7, 11, 13, 17, 23)
    ):
        q, m = odd << s, 2 << s
        if (x + 1) % m:
            candidates = []
            for k in range(m):
                y = T(x) + k * q
                for _ in range(s):
                    y = T(y)
                if (y + 1) % m == 0:
                    candidates.append(y)
            require(len(candidates) == 1, 'link uniqueness')
            x = candidates[0]
            links += 1
        paths += 1
        changes += ready(x, q, 32)
    checker.check(
        f'{paths} ready paths of length 32 with {links} preliminary links',
        paths == (72 if quick else 216) and (quick or (links, changes) == (172, 3261)),
    )
    cube([1] * 6)
    samples = ((-1, 275), (3, 275), (6, 275), (12, 23), (96, 191), (768, 1535))
    checker.check(
        'Edited departures in six 128-step samples',
        [ready(z, q, 128) for q, z in samples] == [60, 65, 61, 66, 66, 66],
    )


def examples(checker, quick):
    num, delta, price, spec = word((1, 1, 2, 3))
    f = spec[0][-1]
    require(
        (num, delta, price) == (73, 47, 47)
        and f == (1, 0, -1, 1)
        and spec[0][4] == (2, 4),
        'plastic factor',
    )
    require(
        evaluate((-1, -1, 0, 1), Q(1324, 1000))
        < 0
        < evaluate((-1, -1, 0, 1), Q(1325, 1000)),
        'plastic bounds',
    )
    powers = [3, 1, 1]
    while len(powers) <= 26:
        powers.append(powers[-1] - powers[-3])
    pair, rem = divmod(powers[13] ** 2 - powers[26], 2)
    raised = (1, pair, -powers[13], 1)
    res = resultant(f, raised)
    require(
        not rem and raised == (1, 39, 12, 1),
        'power resultant',
    )
    checker.check('Cubic and its thirteenth powers', res == -35 * 13**3)
    _, _, _, sp = word((2, 5))
    require(
        sp[0][4] == (2, 6) and gcd(119, evaluate(phi_poly(6), 45)) == 7, 'sixth root'
    )
    g = (1, 1, 1, 2, 1, 1, 4)
    a, b = word(g), word(g[::-1])
    require((a[0], b[0], a[2], b[2]) == (2363, 13801, 1, 139), 'reversal')
    require(a[3][0][4] == b[3][0][4] == (7,), 'torsion')
    r = a[3][0][-1]
    require(r[::-1] == b[3][0][-1] and evaluate(r, 88, 139) == 0, 'reciprocal')
    require(next(i for i in range(1, 139) if pow(88, i, 139) == 1) == 138, 'order')
    values = tuple(
        abs(resultant(r, h))
        for h in (binom_poly(7, 2), binom_poly(11, 3), binom_poly(3, 4, 3))
    )
    checker.check(
        'Three residual resultants for the lap from seventeen',
        values == (54905, 104389, 3768151),
    )
    gs = []
    for j in range(6):
        a, b = 1 + j % 2, 3 + int(j % 3 == 0)
        gs.extend((a, b - a, 5 - b))
    num, delta, price, components = word(tuple(gs))
    require(
        primitive(gs)
        and components[-1][:3] == (6, 889, 889)
        and (num, delta, price) == (3909662869, 686321335, 772015),
        'mixed periods',
    )
    checker.check('Null sixth component of a primitive word', not components[-1][3])
    total = small = zero = mixed = 0
    limit = 5 if quick else 10
    for s in range(1, limit + 1):
        for p in range(1, s + 1):
            for tail in combinations(range(1, s), p - 1):
                ix = (0,) + tail + (s,)
                gaps = tuple(b - a for a, b in zip(ix, ix[1:]))
                N, D, q, sp = word(gaps)
                require(q * gcd(N, D) == abs(D), 'denominator')
                for ell, mod, g0, f, orders, r in sp:
                    zero += int(not f)
                    mixed += int(bool(orders) and len(r) > 1)
                small += int(q == 1 and D > 0)
                if q == 1 and D > 0:
                    require(set(gaps) == {2}, 'small returns')
                total += 1
    checker.check(
        f'{total} words starting with one through length {limit}',
        total == (1 << limit) - 1
        and small == limit // 2
        and (quick or (zero, mixed) == (53, 510)),
    )


def power_gap(checker):
    h = 1806
    ds = (2, 3, 7, 43, h)
    require(
        sum(h // d for d in ds) == h and all(h % d == 0 for d in ds), 'Egyptian sum'
    )
    c = 3
    for d in ds:
        c *= d ** (h // d)
    require(c * 101**h < 300**h and 10000**4 * 100**10000 < 101**10000, 'lcm induction')
    a = b = 1
    for n in range(1, 10001):
        a = lcm(a, n)
        b *= 3
        require(a < b, 'lcm base')
    roots = ((1, 2, 30), (1, 3, 47), (1, 4, 32), (5, 12, 12), (11, 24, 2))
    m0 = 144 * 10**37
    mesh = 10000
    for j in range(2 * mesh, 4 * mesh):
        num = m0
        for a, b, h0 in roots:
            f = a * j - b * mesh
            num *= max(abs(f), abs(f + a)) ** h0
        require(num < mesh**62 * j**61, 'integral mesh')
    u = Q(m0, 3**62)
    f = Q(5, 14) ** 61
    for a, b, h0 in roots:
        f *= Q(a * 14 + 5 * b, 5) ** h0
    checker.check(
        'Power gap with 10,000 lcm values and 20,000 interval cells',
        u > 1 and (3**62 * f) ** 4 < u**45 and 17**4 * (12 * u**2) ** 45 < 2**3200,
    )


def free_bits(checker, quick):
    require(
        3**3 * 32**5 < 63**5 and Q(5, 4) ** 5 < Q(63, 64) ** 5 * Q(3, 2) ** 3,
        'simple orbit constants',
    )
    r = Q(2, 3)
    require(1 + r + r * r == Q(19, 9) and r * r + r**7 > Q(1, 2), 'free density')
    count = cases = 0
    alphabet = (1, 2) if quick else (1, 2, 3)
    for gaps in product(alphabet, repeat=6):
        # After the displayed gaps continue with gap one forever.
        c = [Q(1, 3)]
        for g in gaps:
            c.append(c[-1] * Q(1 << g, 3))
        for j in range(3):
            # Free sites j, j+3, ... . Sum the infinite tail exactly.
            tail = 3 * c[-1]
            free = c[-1] * r**j * Q(27, 19)
            for i in range(5, -1, -1):
                if i % 3 != j:
                    require(c[i] <= tail - free, 'retained weight')
                else:
                    free += c[i]
                tail += c[i]
                require(19 * free <= 9 * tail, 'free weight')
            for bits in product(range(2), repeat=2):
                y = tail * Q(1, 2)
                f = free
                for i in range(6):
                    if i % 3 == j:
                        f -= c[i]
                        y -= c[i] * bits[i // 3]
                # Set later free bits to zero. Fill the retained sites.
                left = tail - free
                require(0 <= y <= left, 'center feasible')
                for i in range(6):
                    if i % 3 != j:
                        left -= c[i]
                        if c[i] <= y:
                            y -= c[i]
                        require(0 <= y <= left, 'greedy interval')
                require(left == 3 * c[-1] - f, 'tail bookkeeping')
                cases += 1
            count += 1
    checker.check(
        f'{count} deletion schedules and {cases} center assignments',
        count == 3 * len(alphabet) ** 6 and cases == count * 4,
    )
    vertices = sum(cube(gs) for gs in product(alphabet, repeat=4))
    checker.check(
        f'Two-place potentials at {vertices} vertices',
        vertices == 16 * len(alphabet) ** 4,
    )
    # Test nonzero multipliers and real place bounds on every prefix through 27's first hit.
    zs, gs = long_orbit(27, 3, 41)
    require(
        zs[-1] == 1 and 1 not in zs[:-1] and not ledger(zs, gs, full=False)[2],
        'native 27',
    )
    H = 0
    for i, g in enumerate(gs):
        w = Q(1 << H, 3 ** (i + 1))
        require(3 * w == Q(2, 3) ** H * 3 ** (H - i), 'corner identity')
        H += g
    checker.check('Corner identities along the native path from 27', H == 70)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls(checker, args.quick)
    examples(checker, args.quick)
    power_gap(checker)
    free_bits(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
