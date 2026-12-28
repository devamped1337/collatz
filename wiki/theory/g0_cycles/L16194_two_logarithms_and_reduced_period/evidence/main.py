"""Check the two-logarithm constants of L16194.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence/main.py

Allow a few seconds for the least common multiples through 100000.
Use --quick to stop at 1000. Both modes enclose the cubic and compare
the rational bases. These checks do not give an eventual period cutoff.
Use Python integers, exact fractions, the repository checker and the
cycle_words helper from L16194.
"""

from fractions import Fraction as F
from math import lcm, prod
import sys
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    "L16194_two_logarithms_and_reduced_period", "evidence", "util"
)
sys.path.insert(0, str(helpers))
from cycle_words import check


def integral(bound):
    h = 1806
    ds = (2, 3, 7, 43, h)
    check(sum(h//d for d in ds) == h, "floor weights")
    w = prod(d**(h//d) for d in ds)
    check(w**1000 * 2**1564 < 2**(1563*h), "multinomial cost")
    check(100000**4 < 2**100, "tail absorption")
    acc = 1
    for n in range(1, bound+1):
        acc = lcm(acc, n)
        check(acc.bit_length() <= (1564*n)//1000, "lcm induction base")
    A = 58800
    b, c, d = 1225, 1200, 1176
    check(2*b*c*d == A*A and 2*(b*c+b*d+c*d) % A == 0 and A == 70*840, "Laurent ring")
    limit = F(397448, 10**8)
    def f(t):
        return t*(t-25)*(t-49)*(F(1, 1225-t)**2)
    def cell(x, y, sign, depth):
        def value(t):
            return (limit-sign*f(t))*(1225-t)**2
        def deriv(t):
            return -2*limit*(1225-t) - sign*(3*t*t-148*t+1225)
        if min(value(x), value(y), 3*value(x)+(y-x)*deriv(x),
               3*value(y)-(y-x)*deriv(y)) > 0:
            return 1, depth
        check(depth < 32, "cubic enclosure")
        m = (x+y)*F(1, 2)
        a, u = cell(x, m, sign, depth+1)
        b, v = cell(m, y, sign, depth+1)
        return a+b, max(u, v)
    leaves = [cell(F(0), F(25), 1, 0), cell(F(25), F(49), -1, 0)]
    v = F(2648, 10000)
    t = 1225*(1+v)**2*(F(1, 1-v)**2)
    check(1225 < t < 3700 and 0 < f(t) < 8102, "residue")
    a = 2**516
    check(limit**125*a < 1 and 8102**125*a < 2**(18*125), "scale")
    check((8102**125*a)**20*(limit**125*a)**89 < 1, "effective exponent")
    check(25*20+36*20+22*89 < 160*20, "effective constant")
    e = F(271829, 100000)
    term = total = F(1)
    for i in range(1, 13):
        term *= F(1, i)
        total += term
    check(total+term*F(1, 12) < e, "exponential bound")
    x = 2*e*e
    check(limit*x < 1 and (8102*x)**8*(limit*x)**33 < 1, "asymptotic exponent")
    return acc, leaves


def main() -> int:
    """Run the finite checks in the selected ranges."""
    args = evidence_parser(__doc__ or "Check cycle bounds.").parse_args()
    chk = Checker()
    bound = 1000 if args.quick else 100000
    acc, leaves = integral(bound)
    chk.check(f"Least common multiple bounds through {bound}", acc.bit_length()*250 <= 391*bound)
    chk.check("Cubic subdivision sizes and depths", leaves == [(11, 10), (4, 3)])
    return chk.finish()


if __name__ == "__main__":
    raise SystemExit(main())
