"""Check the cycle ceiling and word controls of L16196.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16196_roots_and_odd_range/evidence/main.py

Allow a few seconds for odd starts below 294912, the date sum,
all seven groups in scripts/collatz_controls.py and 222 edited chains.
Use --quick for odd starts below 4096. The paths do not certify escape.
Use Python integers, exact fractions, the repository checker and the
cycle_words helper from L16194.
"""

import importlib.util
from fractions import Fraction as F
from math import comb, gcd
import sys
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    "L16194_two_logarithms_and_reduced_period", "evidence", "util"
)
sys.path.insert(0, str(helpers))
from cycle_words import analyze, ceil_ratio, check, data, phase_check, step


def oracle_module():
    root = next(p for p in Path(__file__).resolve().parents
                if p.joinpath("tools", "__init__.py").is_file())
    path = root.joinpath("scripts", "collatz_controls.py")
    spec = importlib.util.spec_from_file_location("cycle_controls", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.verify_oracle()
    return mod


def edge_check(z, gaps, q, errors):
    p = len(gaps)
    check(len(z) == p+1 and len(errors) == p, "edge count")
    check(all(x > 0 and x % 2 and gcd(x, q) == 1 for x in z), "grid")
    A = 0
    total = 0
    for j, (g, e) in enumerate(zip(gaps, errors)):
        check((z[j+1] << g)-3*z[j]-1 == e, "primitive error")
        total = 3*total + ((e+1) << A)
        A += g
    check((z[-1] << A)-3**p*z[0] == total, "affine sum")
    return q == 1 and not any(errors)


def lap(label, z, gaps, q, errors, expected):
    native = edge_check(z+[z[0]], gaps, q, errors)
    check(native == (label == "native"), "native label")
    row = analyze(gaps)
    check(row[2] == expected, "word denominator")
    for i in range(len(gaps)):
        zz = z[i:] + z[:i]
        gg = gaps[i:] + gaps[:i]
        ee = errors[i:] + errors[:i]
        check(native == edge_check(zz+[zz[0]], gg, q, ee), "rotated edge")
        phase_check(gg)
        rr = analyze(gg)
        check(rr[:1]+rr[2:] == row[:1]+row[2:], "rotation invariants")
        if all(a == q-1 for a in ee):
            check(rr[1]*q == rr[0]*zz[0], "rational return")
    print(label, "p S", len(gaps), sum(gaps), "D N Q M gC gR r", *row)
    return len(gaps)


def controls(o):
    cs = o.L526_CONTROLS
    ds = o.L529_CONTROLS
    seq = cs["3x-1_cycles"] + [cs["3x+5_cycle"], cs["3x+7_cycle_mod6_match"]]
    seq += ds["5x+1_cycles_and_escape_candidate"]["cycles"]
    count = lap("native", [1], [2], 1, [0], 1)
    cases = [(s["a"], s["c"], s["start"], s["expected_gaps"]) for s in seq]
    cases += [(3, 5, 1, [3]), (3, 5, 23, [1, 2, 2]),
              (3, 5, 187, [1]*5+[2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5]),
              (3, 7, 7, [2])]
    for a, c, start, gaps in cases:
        x = start
        states = []
        for g in gaps:
            states.append(x)
            x, h = o.syracuse_step(x, a, c)
            check(g == h, "affine gaps")
        check(x == start and len(set(states)) == len(gaps), "primitive affine")
        exp = (23 if start == 1 else 101) if a == 5 else abs(c)//gcd(start, c)
        count += lap(f"{a}x{c:+d}@{start}", states, gaps, 1,
                     [(a-3)*x+c-1 for x in states], exp)
    for s in cs["Q_gt_1_cycles"]:
        start = x = s["start"]
        q = x.denominator
        states = []
        for g in s["expected_gaps"]:
            check(x.denominator == q, "fixed grid")
            states.append(x.numerator)
            x, h = o.rational_syracuse_step(x)
            check(h == g, "rational gap")
        check(x == start, "rational return")
        count += lap(f"rational@{start}", states, s["expected_gaps"], q, [q-1]*len(states), q)
    rel = ds["445_positive_gap_scc"]
    for dest, first, edit in zip(rel["relaxed_successors"], [668, 664, 656], [-2, -8, -24]):
        x = rel["anchor"]
        z, gg, ee = [], [], []
        for j in range(17):
            z.append(x)
            y = first if j == 0 else 250 if j == 1 and dest == 167 else step(x)
            ee.append(2*y-3*x-1)
            g = 1
            while y % 2 == 0:
                y //= 2
                g += 1
            gg.append(g)
            x = y
        check(x == 445 and z[1] == dest and sum(gg) == 27, "445 lap")
        check([a for a in ee if a] == [edit], "445 edit")
        count += lap(f"445to{dest}", z, gg, 1, ee, 5077565)
    M = ds["one_point_tampered_T_M"]["example_M"]
    check(o.tampered_step(M) == M, "trap")
    count += lap("trap", [M], [1], 1, [-M-1], 1)
    x = M
    for _ in range(162):
        check(x != 1, "premature hit")
        x = step(x)
    check(x == 1, "native M")
    z = [ds["5x+1_cycles_and_escape_candidate"]["empirical_escape_start"]]
    gg = []
    for _ in range(512):
        y, g = o.syracuse_step(z[-1], 5, 1)
        z.append(y)
        gg.append(g)
    check(len(set(z)) == 513 and not edge_check(z, gg, 1, [2*x for x in z[:-1]]), "open five")
    data(gg)
    return count, len(z)


def ready(o):
    def chain(x, Q, m):
        z = [x]
        errors = []
        for _ in range(64):
            check(x >= 5 and x % 3 and (x+1) % m == 0, "ready")
            change = Q*((x+1)//m % 2)
            y = o.shortcut_step(x)+change
            check(3*y >= 4*x and y % 3 and (y+1) % m == 0, "edited growth")
            errors.append(2*change)
            z.append(y)
            x = y
        check(not edge_check(z, [1]*64, 1, errors), "tail edit")
    starts = [5, 7, 11, 13, 17, 23]
    for x in starts:
        chain(x, -1, 2)
    links = 0
    for s in range(9):
        m = 2 << s
        for q in (3, 9, 15, 75):
            Q = q << s
            for x in starts:
                base = step(x)
                hits = []
                for k in range(m):
                    y = base+k*Q
                    for _ in range(s):
                        y = step(y)
                    if (y+1) % m == 0:
                        hits.append(y)
                check(len(hits) == 1, "unique link")
                y = hits[0]
                while y < 5:
                    y += 3*m
                chain(y, Q, m)
                links += 1
    D, N = data([1]*64)[6:8]
    check(N == -D, "all odd")
    return links, links+len(starts)


def dates_bound(bound):
    N = 9 << 15
    longest = 0
    for x in range(3, bound, 2):
        y = x
        for j in range(1, 1001):
            y = step(y)
            if y < x:
                break
        check(y < x, "finite descent")
        longest = max(longest, j)
        if x >= 9:
            n = (x//9).bit_length()-1
            a = (step(x)//9).bit_length()-1
            check(a-n == int(x >= 12 << n), "date width")
    check(2*sum(F(1, j*3**j) for j in range(1, 20, 2)) > F(693147, 10**6), "log two")
    check(1000*(3*N+1)**401 < 1001*(3*N)**401, "short drift")
    check(45-12*(F(4, 3)+F(1, N)) > F(2899, 100), "net weight")
    check(1732052**2*N > (3*N+1)*10**12 and 1414213**2 < 2*10**12
          and 2732052*1000 < 2*1414213*966, "tail tilt")
    K = F(10**8, 2079441*2899)
    total = 0
    for n in range(15, 401):
        den = 1001*3**n
        row = 0
        for j in range(1, n+1):
            z = (1000 << n)*3**(n-j)
            first = 266*max(0, 45*den-12*z)
            second = 195*(max(0, 45*den-36*z)+max(0, 45*den-20*z))
            row += comb(n-1, j-1)*(first+second)
        total += ceil_ratio(10**12*K.numerator*row, (K.denominator*1260*den) << n)
    tail = 90*K*F(966, 1000)**401*F(1000, 34)
    extra = ceil_ratio(10**12*tail.numerator, tail.denominator)
    check((total, extra) == (961919560568, 41533303) and total+extra < 10**12, "ceiling")
    return longest, total+extra


def main() -> int:
    """Run the finite checks in the selected ranges."""
    args = evidence_parser(__doc__ or "Check cycle bounds.").parse_args()
    chk = Checker()
    oracle = oracle_module()
    chk.check("Closed rotations and distinct sites from 7", controls(oracle) == (103, 513))
    chk.check("Positive links and edited paths of length 64", ready(oracle) == (216, 222))
    bound = 4096 if args.quick else 9 << 15
    longest, numerator = dates_bound(bound)
    chk.check(f"Odd first drops below {bound}", 0 < longest <= 164 if args.quick else longest == 164)
    chk.check("Date sum and tail in trillionths", numerator == 961961093871)
    return chk.finish()


if __name__ == "__main__":
    raise SystemExit(main())
