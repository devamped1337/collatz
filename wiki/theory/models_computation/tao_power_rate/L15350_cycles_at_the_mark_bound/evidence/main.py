"""Check the finite exclusions for cycles at equality in L15335.

From the root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence/main.py
Use only tools and exact standard-library arithmetic. Allow a few
minutes for both searches through 2^345 and a few seconds for quick
mode, which assumes the full minima and ternary spacings. Check the
pair maps, minimum searches, mass and period inequalities, small
adjacent exchanges and 511 energy bounds. These finite checks do
not decide whether any positive start has an infinite legal path.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

from util.energy import verify_exponent, verify_rows
from util.minimum import search, ternary_keys
from util.period import certify_lattice, legal_past, mass_bound


def gap(x: int) -> tuple[int, int]:
    y = 3 * x + 1
    g = (y & -y).bit_length() - 1
    return g, y >> g


def coordinates(checker: Checker) -> None:
    exact = first = second = True
    for w in range(1, 128 * 27 + 1):
        g, x = gap(48 * w - 5)
        h, y = gap(x)
        exact &= (g, h) == (1, 2)
        first &= ((y + 5) % 48 == 0) == (w % 8 == 0)
        if w % 8 == 0:
            first &= (y + 5) // 48 == 9 * w // 8 and ((y + 5) // 48) % 9 == 0
        i, z = gap(y)
        second &= (i == 4 and (z + 5) % 48 == 0) == (w % 128 == 47)
        if w % 128 == 47:
            second &= (z + 5) // 48 == (27 * w + 11) // 128 and (
                (z + 5) // 48
            ) % 27 == 10
    checker.check('Opening gaps at a pair coordinate', exact)
    checker.check('Short step and image', first)
    checker.check('Long step and image', second)


def balanced(checker: Checker) -> None:
    ok = True
    for n in range(2, 13):
        for w in product((0, 1), repeat=n):
            k = sum(w)
            if gcd(n, k) != 1:
                continue
            h = pow(k, -1, n)
            counts = [sum((w + w)[i : i + h]) for i in range(n)]
            if max(counts) - min(counts) > 1:
                continue
            i = counts.index(max(counts))
            delta = {j for j in range(n) if w[j] != w[(j + h) % n]}
            ok &= delta == {i, (i - 1) % n}
            difference = 2 ** (3 * n + 4 * k) - 3 ** (2 * n + k)
            ok &= difference % 8 in (5, 7) and 11 % abs(difference) != 0
    checker.check('Adjacent exchanges through twelve pairs', ok)


def samples(checker: Checker) -> None:
    """Exercise the two basis orders and the pullback of a translated sample."""

    def omissions(rows, order):
        pivots = {}
        rejected = []
        for i in order:
            x, y, z = rows[i]
            v = [F(x), F(y), F(z)]
            for j in range(3):
                if not v[j]:
                    continue
                if j not in pivots:
                    pivots[j] = tuple(e / v[j] for e in v)
                    break
                v = [a - v[j] * b for a, b in zip(v, pivots[j], strict=True)]
            else:
                rejected.append(i)
        return sorted(rejected)

    alphabet = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 1)]
    pairs = True
    for rows in product(alphabet, repeat=5):
        left = omissions(rows, range(4, -1, -1))
        right = omissions(rows, range(5))
        pairs &= all(i < j for i, j in zip(left, right, strict=True))
    checker.check('Strict pairing of omissions in 1024 ordered lists', pairs)

    # The actual odd sites in a block are obtained by the empty word,
    # the gap one, and the gaps one then two.
    valid = True
    for slope in (F(1), F(256), F(7, 3), F(25, 8), F(16, 9)):
        for b in (F(-7, 4), F(2**98) + F(1, 3)):
            for j, h, c in [(0, 0, 0), (1, 1, 1), (2, 3, 5)]:
                for n in range(1, 33):
                    residue = (n - 1) % 3**j + 1
                    idx = (n - residue) // 3**j
                    center = b + slope * n
                    shift = (2**h * (b + slope * residue) - c) / 3**j
                    lift = shift + 2**h * slope * idx

                    for m in (-2, 0, 2):
                        y = int(center // 1) + m
                        x = F(2**h * y - c, 3**j)
                        valid &= x - lift == F(2**h, 3**j) * (y - center)
                        valid &= abs(x - lift) <= abs(y - center)
    checker.check('Translated samples under all three block prefixes', valid)


def main() -> int:
    args = evidence_parser('Test L15350 on cyclic 12 and 412 tilings.').parse_args()
    checker = Checker()
    if args.quick:
        print('Quick mode assumes the cut-275 exclusions and depth-44 spacings.')
    coordinates(checker)
    balanced(checker)
    samples(checker)
    consistent = True
    for c in (11, 1):
        for d in range(1, 23):
            mod, inv, keys = ternary_keys(d, 17, c)
            m, residues = legal_past(d, c)
            consistent &= mod == m and keys == sorted(inv * x % mod for x in residues)
    checker.check('Two constructions of the ternary past through depth 22', consistent)
    checker.check(
        'Binary cut 156 and minimum through 2^200',
        search(156, 30, 200, 11) == (5842, 3750, 2388, 4, 1396, 902, 4),
    )
    checker.check(
        'Divided coordinate at cut 156',
        search(156, 30, 200, 1) == (5842, 3750, 0, 0, 1449, 910, 4),
    )
    if not args.quick:
        checker.check(
            'Binary cut 275 and minimum through 2^345',
            search(275, 51, 345, 11)
            == (2143648, 7947554, 5934817, 8, 7206357, 5382494, 8),
        )
        checker.check(
            'Divided coordinate at cut 275',
            search(275, 51, 345, 1) == (2143648, 7947554, 0, 0, 7208971, 5384177, 8),
        )
    t0 = F(1, 2**253)
    t1 = F(3, 2**317)
    checker.check('One-sided mass from the first minimum bound', mass_bound(False) < t0)
    checker.check(
        'Mass with a past from the second minimum bound',
        mass_bound(True, quick=args.quick) < t1,
    )
    t2 = F(1, 2**318)
    checker.check(
        'Divided mass with a past', mass_bound(True, 1, quick=args.quick) < t2
    )
    checker.check(
        'Pair multipliers modulo eleven',
        (9 * pow(8, -1, 11) - 2**3) % 11 == (27 * pow(128, -1, 11) - 2**7) % 11 == 0
        and {j for j in range(1, 11) if pow(2, j, 11) == 1} == {10},
    )
    checker.check('First length threshold', certify_lattice(t0) > 2**255)
    period = certify_lattice(t1)
    checker.check(
        'Order threshold with a past',
        period
        == 482983273179498927982681703031076909865589417233966417187918928369506088653784606039941226744158,
    )
    checker.check(
        'Period away from multiples of eleven', certify_lattice(t1, unit=True) > 2**322
    )
    checker.check(
        'Period on multiples of eleven',
        certify_lattice(t2)
        == 1717645647828702053555309570998754557261278808813935203370169040719867979213655119806750131533083
        > 2**319,
    )
    checker.check(
        'Energy states, terms and minimum slack', verify_rows() == (511, 2190, 161802)
    )
    checker.check('Exponent from the energy bound', verify_exponent())
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
