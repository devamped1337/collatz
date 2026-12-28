"""Check time differences and the localized exponent inequalities.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15893_witness_times_near_the_largest_odd_site/evidence/main.py
Both modes take a few seconds or less using Python integers and fractions
and the repository tools. Use --quick to stop the rotation checks at 23
instead of 65. No nontrivial positive cycle is known. The checks test
the transfer of the cost bounds and the rotation, not the asymptotics.
"""

from fractions import Fraction as Q
from math import gcd

from tools import Checker, evidence_parser


# Upper bounds on the three costs divided by log_2(3) from L15892.
ROWS = """
4.20  .80  .306388512 .659307570 .863476843 .005   .006   .1908 .0053
4.22  .90  .311314531 .660078169 .868629124 .003   .004   .1882 .0021
4.24  .80  .311376934 .663654483 .871434357 .001   .002   .1892 .0060
4.26  .80  .313853524 .665812585 .875385007 .0003  .0005  .1859 .00015
4.264 .792 .314168394 .666347649 .876087512 .00003 .00005 .1857 .00008
"""


def check_rows(check):
    seen = set()
    for line in ROWS.strip().splitlines():
        spread, mix, d, e, c, mu, eta, g, a = map(Q, line.split())
        name = f'{spread} {mix}'
        seen.add(spread)
        w = 1 - mu - eta
        check.check(f'group powers {name}', 0 < mu < eta < 1 and w > 0)
        check.check(f'diagonal {name}', w > (3 - eta) * d)
        check.check(f'first moment {name}', 2 * w - (3 - eta) * e > Q('.0005'))
        for beta in (Q(7, 3), Q(3)):
            f = 4 * w + eta - (beta - eta) * c
            check.check(f'diameter {name} {beta}', beta - eta > 1)
            check.check(f'translates {name} {beta}', f > max(Q(48, 35), 4 - beta) + a)
            check.check(
                f'gaps {name} {beta}', min((f - 1 + mu) / 2, f - 4 + mu + beta) > g
            )
    check.check('spread rows', len(seen) == 5)


def rotation(k, step):
    """Invert the rotation on all pairs in a short symmetric time window."""
    t = (k - 1) // 4
    by_time, by_gap = {}, {}
    inverse = pow(step, -1, k)
    for i in range(-t, t):
        for j in range(i + 1, t + 1):
            delta = abs(i * step % k - j * step % k)
            h = min(delta, k - delta)
            k1 = h * inverse % k
            if min(k1, k - k1) != j - i:
                return False
            if (
                by_time.setdefault(j - i, h) != h
                or by_gap.setdefault(h, j - i) != j - i
            ):
                return False
    return len(by_time) == len(by_gap) == 2 * t


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_rows(check)
    for k in range(5, 24 if args.quick else 66):
        for step in range(1, k):
            if gcd(k, step) == 1:
                check.check(f'rotation {step} mod {k}', rotation(k, step))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
