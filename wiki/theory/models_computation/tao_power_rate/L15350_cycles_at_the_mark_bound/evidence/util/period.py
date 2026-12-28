"""Bound the total logarithmic excess and exclude period vectors."""

from collections import Counter
from fractions import Fraction as F
from math import comb


def require(test, detail=None):
    if not test:
        raise ValueError(detail)


def log_interval():
    # ln(3/2), ln(4/3) via 2 atanh(1/d), d=5,7, respectively.
    def log_part(d):
        n = 145
        lo = sum(F(2, (2 * j + 1) * d ** (2 * j + 1)) for j in range(n))
        return lo, lo + F(2 * d * d, d ** (2 * n + 1) * (d * d - 1))

    l, u = log_part(5)
    a, b = log_part(7)
    require(l + a > F(69, 100) and u + b < F(7, 10))
    return (2 * l + a) / (u + b), (2 * u + b) / (l + a)


def certify_lattice(threshold, unit=False):
    """Find and verify the two columns for the indicated lattice."""
    low, high = log_interval()
    theta = (low + high) / 2

    def lengths(a, b):
        if unit:
            return 5 * a + 20 * b, 10 * a + 30 * b
        return 3 * a + 2 * b, 7 * a + 3 * b

    p, q, v, u = (1, 1, 0, 1) if unit else (1, 13, 1, 14)
    for _ in range(20000):
        a, b = p + v, q + u
        r, s = lengths(a, b)
        if s - r * theta >= threshold:
            p, q = a, b
        elif s - r * theta < 0:
            v, u = a, b
        else:
            break
    else:
        raise ValueError('no lattice basis')
    require(p * u - q * v == 1 and min(p, q, v, u) > 0)
    r0, s0 = lengths(p, q)
    r1, s1 = lengths(v, u)
    require(s0 - r0 * high >= threshold and s1 - r1 * low < 0)
    require(s0 + s1 > (r0 + r1) * high)
    return r0 + r1


def legal_past(depth, c):
    # Propagate each possible initial residue through depth steps
    # modulo 3^depth. The initial value is then irrelevant.
    M = 3**depth
    A = 9 * pow(8, -1, M)
    B = pow(128, -1, M)
    residues = {0}
    for _ in range(depth):
        residues = {A * x % M for x in residues} | {
            (27 * x + c) * B % M for x in residues
        }
    return M, residues


def spacing(h, modulus, residues):
    """Minimum distances to the next and second next keys on the circle."""
    multiplier = pow(2, -h, modulus)
    values = sorted(multiplier * x % modulus for x in residues)
    n = len(values)
    values += [values[0] + modulus, values[1] + modulus]
    return tuple(min(values[i + j] - values[i] for i in range(n)) for j in (1, 2))


def minimum_weights(n):
    """Count words by the long count and minimum prefix multiplier."""
    states = Counter({(0, F(1)): 1})
    for i in range(1, n + 1):
        nxt = Counter()
        for (k, t), count in states.items():
            for j in (k, k + 1):
                if j < 7:
                    slope = F(3 ** (2 * i + j), 2 ** (3 * i + 4 * j))
                    nxt[j, min(t, slope)] += count
        states = nxt
    for k in range(7):
        require(sum(c for (j, t), c in states.items() if j == k) == comb(n, k))
    return states


def upward(x):
    """Round towards positive infinity to a multiple of 2^(-450)."""
    return F(-(-(x.numerator << 450) // x.denominator), 1 << 450)


def mass_bound(with_past, c=11, quick=False):
    """Upper bound for the sum over all departures of type R."""
    require(c == 11 or (with_past and c == 1))
    correction = 1 + F(1, 2**200)
    require(F(128, 27) / correction - F(8, 9) > F(34, 9))
    require(F(11, 27) * 100 / (69 * 34) < F(1, 57))
    require(2 * (1 + 23 * F(7, 10)) < 35)
    require(48 * 9**108 > 2**345 + 5)
    if with_past:
        n, W, rho = 96, F(1 << 345, 48), F(2, 3)
        gaps = (
            [
                (74998778607, 7863696283842),
                (20420163247, 13754844169488),
                (11141243021, 4671371878058),
                (11067317792, 9565666628219),
                (691707362, 4367327496116),
                (5831184274, 8284599736776),
                (28617978186, 11510943578513),
            ]
            if c == 11
            else [
                (17811726413, 8586953364195),
                (1856378477, 10549153890747),
                (17099820909, 18075490334784),
                (8391322499, 1129718145924),
                (53448153316, 2877262168678),
                (15437939023, 847288609443),
                (16186756117, 4834080889574),
            ]
        )
        if not quick:
            modulus, residues = legal_past(44, c)
            require(len(residues) == 299426)
            require(
                gaps == [spacing(3 * n + 4 * k, modulus, residues) for k in range(7)]
            )

    else:
        n, W, rho = 87, F(1 << 275), F(1, 4)
    require((1 + 11 / (27 * W)) ** n < correction)
    require(F(9, 8) ** n * F(3, 16) ** 7 * correction < rho)
    value = F(0)
    for (k, t), cnt in minimum_weights(n).items():
        h = 3 * n + 4 * k
        lower = W / (correction * t)
        if with_past:
            first, second = gaps[k]
            cost = (
                1 / lower
                + 1 / (lower + (first << h))
                + (F(35, second) + F(4, 3 * 4**24)) / 2**h
            )
        else:
            cost = 1 / lower + F(4, 3 * 2**h)
        value += cnt * (1 - F(3, 16) ** (7 - k)) * upward(cost)
    return c * value / (11 * 57 * (1 - rho))
