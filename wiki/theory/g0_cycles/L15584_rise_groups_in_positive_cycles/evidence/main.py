"""Check the numerical bounds and decompositions of L15584.

Run uv run --no-sync python wiki/theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/main.py
from the root. Quick mode shortens the orbit examples. Both modes
test the complete finite part of the numerical proof.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import factorial

from tools import Checker, evidence_parser


def log_ceiling(n: int) -> int:
    """Return ceil(log2 n) on positive integers."""
    return (n - 1).bit_length()


def charge(k: int, *, four: bool = False) -> int:
    """Integer upper bound for the lost length at each group threshold."""
    if k == 1:
        return 20
    ell = log_ceiling(2 * k)
    m = 15 * k**2 if four else (29 * k**2 + 4) // 5
    s = (9 * m + 4) // 5
    n = s * k
    margin = Q(1102 if four else 432, 1000) * k
    width = Q(72, 5) if four else Q(21, 2)
    v = max(2, -(-4 * width // margin))
    b = 4 * v * ((k - 1) * m * log_ceiling(4 * v * m) + 12)
    tau_inv = 2000 * (n + 1) * b
    a = (3600 if four else 4500) * (m + 6 + 2 * ell) + 16 * (1 + ell) + 2
    d = n * (log_ceiling(n + 1) + log_ceiling(tau_inv))
    c = 1 + d + n * log_ceiling((3 * a + 1) // 2)
    start = c + log_ceiling(1 + 4 * s * a // margin)
    gap = -(-2 * d // (s - m))
    return start + (s - 1) * gap + 2 * s + 20


def exp_lower(x: Q) -> Q:
    """Use the first thirty positive terms for exp(x)."""
    return sum((x**i / factorial(i) for i in range(30)), Q())


def check_local(checker: Checker) -> None:
    """Verify local ranges, both threshold choices and order rounding."""
    alpha = Q(1585, 1000)
    checker.check('log 3', 2**1584 < 3**1000 < 2**1585)
    checker.check('few groups', Q(5, 2) * 13 < 56 * Q(584, 1000))
    checker.check('lap height', 52 + Q(98, 19) * 4 < 13 * 6)
    checker.check('initial height', Q(1, 300) + alpha - 1 < Q(589, 1000))
    checker.check(
        'finite range',
        alpha * Q(259, 100) / (2 - alpha) + Q(59, 100) < Q(21, 2),
    )
    checker.check(
        'real range',
        Q(1, 300) + 3 * (alpha - 1) + Q(2, 3900) < Q(177, 100),
    )
    checker.check('total weight', 2 - Q(589, 1000) - Q(2, 10000) > Q(7, 5))
    c = Q(39, 100)
    u = Q(14, 5)
    d = Q(21, 2)
    losses = sum(d**2 / (4 * x * exp_lower(2 * x**2 / d**2)) for x in (Q(16), 16 - c))
    real = 1 / exp_lower(2 * u**2 / Q(177, 100) ** 2)
    checker.check('probability slack', (c - losses) / 32 - real > Q(1, 250))
    checker.check(
        'score surplus',
        Q(7, 5) ** 2 * Q(29, 5) > (u + c + Q(18, 100)) ** 2
        and Q(29, 5) > Q(24, 10) ** 2,
    )
    checker.check('general thresholds', 3 / exp_lower(Q(2)) < Q(249, 250))
    checker.check('three quarters', Q(3, 4) > 1 - 1 / alpha + (alpha - 1) / (3 * alpha))
    checker.check('order grid power', exp_lower(Q(7, 5)) > 4)
    tail = Q(1, 4096)
    checker.check(
        'order grid slack',
        (1 - Q(7, 5000) - tail) * (1 - tail) > Q(249, 250) + Q(1, 750),
    )


def check_envelope(checker: Checker) -> int:
    """Bound all terms for k at least 49 and compute the smaller rows."""
    s = Q(1046, 100)
    m = Q(581, 100)
    checker.check('v stabilizes', Q(432, 1000) * 49 >= 21)
    checker.check(
        'block counts',
        Q(29, 5) + Q(1, 49**2) <= m
        and Q(9, 5) * m + Q(1, 49**2) + Q(1, 49**3) <= s < 16,
    )
    checker.check('gap coefficient', 2 * s**2 / Q(116, 25) <= Q(472, 10))
    a = 4500 * m + Q(9016 * 7 + 27018, 49**2)
    checker.check('height coefficient', Q(3, 2) * a + Q(1, 49**2) < 2**16)
    checker.check('initial scale', 4 * s * a / Q(432, 1000) < 2**22)
    checker.check('grid multiplier', 8 * m < 64 and 2000 * s * 8 * m / 64 < 30387)
    checker.check(
        'grid log induction',
        all(30387 * (2 * ell + 4) <= 2 ** (20 + ell // 16) for ell in range(1, 48))
        and 2 * (2 * 32 + 4) >= 2 * 48 + 4,
    )
    checker.check(
        'log coefficient',
        s * (11 + Q(1, 16)) + Q(472, 10) * (9 + Q(1, 16)) < 544,
    )
    checker.check(
        'additive coefficient',
        s * 35 + Q(472, 10) * 21 + 3 * s / 49 + Q(60, 49**3) < 1360,
    )
    small = max(-(-charge(k) // k**3) - 544 * log_ceiling(2 * k) for k in range(1, 49))
    extra = max(1360, small)
    print(f'Uniform additive coefficient {extra}')
    return extra


def loss(k: int) -> int:
    """Use the exact early charges and the envelope beyond them."""
    if k < 49:
        return charge(k)
    return (544 * log_ceiling(2 * k) + 1360) * k**3


def check_counts(checker: Checker, extra: int) -> None:
    """Check all endpoints and the two large-parameter inductions."""
    alpha = Q(1585, 1000)
    slope = Q(999, 1000)
    checker.check(
        'window floor',
        3900 * 65539 < 2**28 and Q(65536, 1000) > 36 and Q(65540, 65539) ** 1000 < 2,
    )
    checker.check(
        'linear bound from 200',
        56 * 203 * alpha**270 < 2**200 and Q(204, 203) ** 100 * alpha**135 < 2**100,
    )
    checker.check(
        'linear bound from 65536',
        2 * alpha**1503 < 2**1000
        and 56 * 65539 < 2**22
        and Q(65540, 65539) ** 1000 < 2,
    )
    minimum = Q(1)
    for k in range(5, 49):
        t = 512 * k**3 * log_ceiling(2 * k)
        total = sum(max(0, slope * t - loss(i)) for i in range(1, k + 1))
        minimum = min(minimum, total / (alpha * k * t))
    checker.check('group thresholds through 48', minimum > Q(1, 3))
    checker.check(
        'group thresholds from 49',
        slope - (544 + Q(extra, 7)) * Q(50**2, 4 * 49**2 * 512) > alpha / 3,
    )
    minimum_slack = 1 << 30
    for t in range(1, 200):
        m = 1
        while 56 * (t + 3) * alpha**m <= 2**t:
            m += 1
        minimum_slack = min(minimum_slack, (14 * m) ** 3 * log_ceiling(2 * t) - t**4)
    checker.check('small integer t', minimum_slack > 0)
    checker.check(
        'intermediate t',
        all((14 * Q(135, 100)) ** 3 * (r + 1) > 2**r for r in range(8, 17)),
    )
    check_slices(checker, slope, shifted=False)
    check_slices(checker, Q(1), shifted=True)
    c = 544 + Q(3 * extra, 47)
    checker.check('large t scale', 3 * slope * 2**45 > 400**3 * c * 47 and c > 600)
    checker.check(
        'large t floor',
        Q(749, 1000) - Q(1, 800) - Q(1, 640000) > Q(747, 1000),
    )
    checker.check(
        'large t coefficient', 3 * slope * (13 * Q(747, 1000) / alpha) ** 3 > c
    )
    checker.check(
        'shifted large scale',
        192 * Q(401, 400) ** 3 < c * 47
        and 1 - Q(1, 400) - Q(402, 400) ** 4 / 4 > Q(742, 1000)
        and 3 * (13 * Q(742, 1000) / alpha) ** 3 > c,
    )


def check_slices(checker: Checker, slope: Q, *, shifted: bool) -> None:
    """Test the lap and segment estimates at the two ends of each slice."""
    alpha = Q(1585, 1000)
    slices = 0
    for r in range(17, 46):
        d = 13 if r >= 20 else 14
        if shifted:
            d = 13 if r >= 26 else 14 if r >= 24 else 19
        left = 2 ** (r - 1)
        for j in range(16):
            start = left + j * (left // 16)
            end = start + left // 16
            if (d * Q(1503, 1000)) ** 3 * (r + 1) > end:
                continue
            n = penalty = 0
            cost = loss(1)
            while cost < slope * start:
                penalty += cost
                n += 1
                cost = loss(n + 1 + int(shifted))
            for v in (start, end):
                count = (slope * n * v - penalty) / alpha
                if (d * count) ** 3 * (r + 1) <= v**4:
                    raise ValueError(f'dyadic interval at {r}, slice {j}')
            slices += 1
    label = 'long groups' if shifted else 'lap'
    checker.check(f'{label}, {slices} slices using the window bound', slices > 0)


def check_segments(checker: Checker) -> None:
    """Check the clipped windows, threshold sums and fourfold envelope."""
    alpha = Q(1585, 1000)
    checker.check('group growth', 3**306 < 2**485 and 485**1504 < 2**1000 * 306**1504)
    checker.check('linear comparison', 1504 * 199 > 1350 * 200 and 65536 > 1504)
    checker.check('log corrections', 400001 < 2**40 and 400000 < 2**40)
    for rho, omitted, gain, real, finite in (
        (3, Q(1, 500), Q(7, 5), Q(177, 100), Q(21, 2)),
        (4, Q(3, 4), Q(122, 100), Q(236, 100), Q(72, 5)),
    ):
        checker.check(
            f'window at ratio {rho}',
            rho - 1 - Q(589, 1000) - alpha * omitted - Q(2, 10000) > gain
            and Q(1, 300) + rho * (alpha - 1) + Q(1, 1000) + Q(1, 20000) < real
            and alpha * (rho - 1 + Q(59, 100)) / (2 - alpha) + Q(59, 100) < finite,
        )
    minimum = Q(1)
    for k in range(5, 49):
        t = 1024 * k**3 * log_ceiling(2 * k)
        total = t - 20 + sum(max(0, t - loss(i + 1)) for i in range(2, k + 1))
        minimum = min(minimum, Q(total, k * t) / alpha)
    checker.check('shifted thresholds through 48', minimum > Q(1, 3))
    checker.check(
        'shifted thresholds from 49',
        1 - Q(8 * 544 + 1519, 7 * 1024) * Q(50**2 * 51**2, 4 * 49**4) > alpha / 3,
    )
    c = Q(55, 100)
    u = Q(38, 10)
    d = Q(72, 5)
    losses = sum(d**2 / (4 * x * exp_lower(2 * x**2 / d**2)) for x in (Q(21), 21 - c))
    tail = Q(1, 4096)
    checker.check(
        'fourfold margins',
        (c - losses) / 42 - 1 / exp_lower(2 * u**2 / Q(236, 100) ** 2) > Q(1, 200)
        and Q(6, 5) ** 2 * 15 > (u + c + Q(29, 100)) ** 2
        and 15 * 290**2 > 1102**2
        and (1 - Q(7, 5000) - tail) * (1 - tail) > Q(199, 200) + Q(1, 600),
    )
    checker.check(
        'fourfold charges through 26',
        all(
            charge(k, four=True) <= (1400 * log_ceiling(2 * k) + 4231) * k**3
            for k in range(2, 27)
        ),
    )
    checker.check(
        'fourfold grid',
        Q(1102, 1000) * 27 >= 2 * d
        and 3600 * (15 * 27**2 + 6 + 2 * 27) + 16 * 28 + 2 < 2**16 * 27**2
        and 2000 * 28 * 8 * 15 <= 105000 * 64
        and all(
            105000 * (2 * ell + 6) <= 2 ** (22 + ell // 16) for ell in range(6, 48)
        ),
    )
    checker.check(
        'fourfold coefficients',
        27 * (11 + Q(1, 16)) + Q(243, 2) * (9 + Q(1, 16)) < 1400
        and 27 * 39 + Q(243, 2) * 24 + 20 < 4000
        and 81 * 27**2 + 47 + 3 * 27 < 20 * 27**3,
    )


def lift(gaps: tuple[int, ...]) -> list[int]:
    """Realize a prescribed list on a positive path with odd last site."""
    scale = slope = 1
    offset = 0
    for a in gaps:
        slope *= 3
        offset = 3 * offset + scale
        scale <<= a
    first = (scale - offset) * pow(slope, -1, 2 * scale) % (2 * scale)
    sites = [first + 2 * scale]
    for a in gaps:
        x, rem = divmod(3 * sites[-1] + 1, 1 << a)
        if rem or x % 2 == 0 or x <= 1:
            raise ValueError('prescribed positive gap failed')
        sites.append(x)
    return sites


def unit_part(x: int, prime: int) -> int:
    """Remove all powers of one prime from a positive integer."""
    if x <= 0:
        raise ValueError('a positive coordinate is required')
    while x % prime == 0:
        x //= prime
    return x


def check_paths(checker: Checker, length: int) -> None:
    """Select each nonempty subset of rise groups and check the score."""
    selections = boundary = interior = skipped = 0
    for middle in product(range(1, 5), repeat=length - 2):
        gaps = (1, *middle, 1)
        sites = lift(gaps)
        groups = [
            i for i, a in enumerate(gaps) if a == 1 and (not i or gaps[i - 1] > 1)
        ]
        ends = [
            next((j for j in range(i, length) if gaps[j] > 1), length) for i in groups
        ]
        powers = [1]
        for a in gaps:
            powers.append(powers[-1] << a)
        scaled = [powers[i] * (x + 1) * 3 ** (length - i) for i, x in enumerate(sites)]
        for mask in range(1, 1 << len(groups)):
            selected = [i for i in range(len(groups)) if mask & (1 << i)]
            left = [0] + [ends[i] for i in selected]
            right = [groups[i] for i in selected] + [length]
            vector = [scaled[0]]
            omitted = 0
            for i, j in zip(left, right, strict=True):
                if i == j:
                    continue
                piece = gaps[i:j]
                r = piece.count(1)
                b = sum(piece)
                correction = 0
                scale = 1
                for gap in piece:
                    correction = 3 * correction + ((1 << gap) - 2) * scale
                    scale <<= gap
                if 2 * correction < 2**b or correction * 2**r > 4 * 3**r * 2**b:
                    raise ValueError('composite increment')
                z = scaled[j] - scaled[i]
                if z != powers[i] * correction * 3 ** (length - j):
                    raise ValueError('scaling a piece')
                if 2 * z * (sites[j] + 1) < scaled[j]:
                    raise ValueError('pointwise comparison')
                vector.append(z)
                boundary += i == 0 or j == length
                interior += i != 0 and j != length
                skipped += r > 0
                omitted += r
            dimension = len(selected) + 2 - (right[0] == 0) - (left[-1] == length)
            if sum(vector) != scaled[-1] or len(vector) != dimension:
                raise ValueError('sum basis')
            value = unit_part(vector[0], 3)
            for z in vector[1:]:
                value *= unit_part(unit_part(z, 3), 2)
            divisor = scaled[-1] // unit_part(scaled[-1], 2)
            bound = (sites[0] + 1) * 3**omitted * 4 ** (len(vector) - 1)
            if value * 2 ** gaps.count(1) > divisor * bound:
                raise ValueError('three-place product')
            selections += 1
    checker.check(f'{selections} group selections', selections >= 4 ** (length - 2))
    checker.check(
        f'{boundary} boundary pieces and {interior} interior',
        min(boundary, interior) > 0,
    )
    checker.check(f'{skipped} pieces with omitted rises', skipped > 0)


def main() -> int:
    """Run the exact certificate and finite examples."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_local(checker)
    extra = check_envelope(checker)
    checker.check('uniform additive coefficient', extra <= 1519)
    check_counts(checker, 1519)
    check_segments(checker)
    check_paths(checker, 5 if args.quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
