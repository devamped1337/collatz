"""Check one generation by word inversion, direct descent, and signed sources.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15873_dyck_representatives_at_one_depth/evidence/main.py
Use integers through depth 8 and odd roots through 511 (5 and 63 in
--quick mode). Both runs take a few seconds or less. No limit is tested.
"""

from collections import Counter
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def descend(x):
    depth = 0
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
        depth += 1
    return x, depth


def representatives(m, check):
    modulus = 3**m
    residues = Counter()
    for positions in combinations(range(2 * m), m):
        if any(h < 2 * i + 1 for i, h in enumerate(positions)):
            continue
        shift = sum(3 ** (m - 1 - i) * 2**h for i, h in enumerate(positions))
        residue = shift * pow(4, -m, modulus) % modulus
        v = residue if residue % 2 else residue + modulus
        x, rem = divmod(4**m * v - shift, modulus)
        check.check(
            f'least representative {positions}',
            v % 3 == 2 and rem == 0 and x > 0 and descend(x) == (v, m),
        )
        residues[residue] += 1
    return residues


def reflected(t, a):
    if a > t or (t - a) % 2:
        return 0
    k = (t - a) // 2
    return comb(t, k) - (comb(t, k - 1) if k else 0)


def compare(m, bound, check):
    residues = representatives(m, check)
    catalan = comb(2 * m, m) // (m + 1)
    check.check(f'Catalan at depth {m}', residues.total() == catalan)
    direct = Counter()
    source = Counter()
    for x in range(1, bound * 4**m // 3**m + 1):
        v, depth = descend(x)
        if v % 2 and depth == m:
            direct[v] += 1
        sign = 3 * (x % 3 == 2) - 1
        v = x
        odds = peak = 0
        for k in range(2 * m):
            if v % 2:
                if 2 * odds - k == peak and v <= bound:
                    paths = reflected(2 * m - 1 - k, peak + 1)
                    source[v] += sign * 3**odds * paths
                odds += 1
                peak = max(peak, 2 * odds - k - 1)
                v = (3 * v + 1) // 2
            else:
                v //= 2
    for v in range(1, bound + 1, 2):
        check.check(f'word count {m}, {v}', direct[v] == residues[v % 3**m])
        check.check(f'signed sum {m}, {v}', 3**m * direct[v] == catalan + source[v])
    return catalan


def main():
    args = evidence_parser(__doc__).parse_args()
    depth, bound = (5, 63) if args.quick else (8, 511)
    check = Checker(quiet=True)
    words = sum(compare(m, bound, check) for m in range(1, depth + 1))
    print('Depth, largest root, words', (depth, bound, words))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
