"""Test the prefix averages and signed packets of L15358.

Run uv run --no-sync python wiki/theory/g2_divergence/L15358_prefix_ceiling_and_signed_packets/evidence/main.py
from the repository root. Both modes use integers and python-flint balls
on two schedules at lengths 6 and 7. Allow a few seconds. The universal
bounds and the induction on the logarithm tree are proved on paper.
"""

from __future__ import annotations

from collections import defaultdict

from flint import acb, arb, ctx

from tools import Checker, evidence_parser


def chart(n: int, translated: bool) -> list[int]:
    """Invert each word and lift the exponent by modular powering."""
    modulus = 8**n
    inverse = pow(9, -1, modulus)
    offsets = [0]
    x = 9
    for _ in range(1, n):
        x += x // 8
        offsets.append(x % 8 & 6 if translated else 0)

    points = []
    for word in range(2 ** (n - 1)):
        x = 0
        for i in range(n - 1, 0, -1):
            digit = offsets[i] + ((word >> (i - 1)) & 1)
            x = ((8 * x + digit) * inverse) % modulus
        x = ((8 * x + 1) * inverse) % modulus
        a = 0
        for i in range(3 * (n - 1)):
            q = 2 ** (i + 4)
            if pow(9, a, q) != x % q:
                a += 2**i
        if pow(9, a, modulus) != x:
            raise ArithmeticError('failed logarithm lift')
        points.append(a)
    return points


def check_prefixes(checker: Checker, points: list[int], n: int, label: str) -> None:
    """Average the whole frequency class for each prefix at the third split."""
    m = (n + 2) // 3
    k = n - m
    step = 2 ** (m - 1)
    scale = 8 ** (m - 1)
    q = 8**k
    roots = [acb(arb(2 * i) / q).exp_pi_i() for i in range(q)]
    lower = (arb(1) / 8).cos_pi() * ((arb(1) / 16).cot_pi() / 8) ** (k - 1)
    for p in range(step):
        diffs = [a - points[p] for a in points[p::step]]
        if not checker.check(
            f'{label} prefix {p} scale', all(d % scale == 0 for d in diffs)
        ):
            return
        residues = [d // scale for d in diffs]
        total = sum(
            abs(sum(roots[t * a % q] for a in residues)) for t in range(3, q, 8)
        )
        checker.check(f'{label} prefix {p} mean', total > (q // 8) * 2**k * lower)


def check_packets(checker: Checker, points: list[int], n: int, label: str) -> None:
    """Compare direct length-16 sums to the signed poles with an adverse alias."""
    period = 8 ** (n - 1)
    size = 16
    classes = period // size
    for shift in (-1, 0, 1):
        # The last-bit partner lies on the opposite side of zero after centering.
        anchor = points[-1] if shift < 0 else points[0]
        target = anchor - shift
        exact = defaultdict(acb)
        poles = defaultdict(arb)
        adverse = False
        local = True
        for point in points:
            d = (point - target + period // 2) % period - period // 2
            c = d % classes
            value = (
                sum(acb(arb(2 * t * d) / period).exp_pi_i() for t in range(size)) / size
            )
            if c == 0:
                pole = arb(int(d == 0))
            else:
                pole = classes * (arb(c) / classes).sin_pi() / (arb.pi() * d)
            rotation = acb(arb(-c) / classes).exp_pi_i()
            local = local and abs(rotation * value - pole) < (1 + 2 / arb.pi()) / size
            exact[c] += value
            poles[c] += pole
            if c == shift % classes and d * shift < 0:
                adverse = True

        error = arb(0)
        for c, value in exact.items():
            phase = acb(arb(-c) / classes).exp_pi_i()
            error += abs(phase * value - poles[c]) ** 2
        key = f'{label} shift {shift}'
        checker.check(f'{key} single-pair errors', local)
        bound = (1 + 2 / arb.pi()) * len(points) / size
        checker.check(f'{key} vector error', error < bound**2)
        c = shift % classes
        checker.check(
            f'{key} close pair',
            abs(exact[c]) > arb(7) / 8 and abs(poles[c]) > arb(7) / 8,
        )
        if shift:
            checker.check(f'{key} adverse alias', adverse)
        else:
            checker.check(f'{key} zero class', abs(exact[0] - 1) < arb(2) ** -100)


def main() -> int:
    """Check the exponent enclosure and both finite examples in each length."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    ctx.dps = 50
    gamma = (arb(1) / 16).cot_pi() / 8
    ceiling = -2 * gamma.log() / (3 * arb(8).log())
    checker.check('exponent', arb('0.14893441859') < ceiling < arb('0.14893441860'))
    for n in (6, 7):
        for translated in (False, True):
            label = f'n={n}, translated={translated}'
            points = chart(n, translated)
            checker.check(f'{label} injection', len(set(points)) == 2 ** (n - 1))
            check_prefixes(checker, points, n, label)
            check_packets(checker, points, n, label)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
