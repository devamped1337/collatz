"""Check the balanced suffix tests and first drops by exact integer arithmetic.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/main.py
from the repository root. Allow a few seconds. Use --quick for shorter rows.
These checks concern finite paths and do not verify the limiting laws.
"""

from __future__ import annotations

from functools import cache
from itertools import combinations
from math import comb, isqrt

from tools import Checker, evidence_parser


def trajectory(x: int, n: int) -> tuple[list[int], list[int]]:
    """Compute sites and imbalances at dates zero through n."""
    sites, walk = [x], [0]
    for _ in range(n):
        walk.append(walk[-1] + 2 * (x % 2) - 1)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    return sites, walk


def earliest(sites: list[int]) -> int:
    """Compare tilted values by their sixteenth powers, preferring early ties."""
    return min(range(len(sites)), key=lambda i: sites[i] ** 16 << i)


def check_cut(sites: list[int], walk: list[int], m: int) -> None:
    """Verify the record and count identities on a retained path."""
    n = len(walk) - 1
    t = earliest(sites)
    s = n - t
    j = (s - walk[t]) // 2
    if 1 in sites[:-1] or (3**j << s) > sites[t] * 10**j:
        raise ArithmeticError(f'odd multiplier bound at {n}, {sites[0]}')
    if s <= m:
        if any(w >= walk[n] for w in walk[t:n]):
            raise ArithmeticError(f'missing strict maximum at {n}, {sites[0]}')
        for r in range(s + 1, m + 1):
            b = sum(2 * (y % 2) - 1 for y in sites[n - r : t])
            if -walk[n - r] != 2 * j - s + b:
                raise ArithmeticError(f'suffix cut at {n}, {sites[0]}, {r}')


def decode(n: int, m: int) -> dict[int, int]:
    """Return the starts with positive reverse sums, indexed by the start."""
    modulus = 1 << n
    inverse = pow(3, -n // 2, modulus)
    output = {}
    for dates in combinations(range(n), n // 2):
        bits = sum(1 << i for i in dates)
        d = 0
        for i in range(n - 1, n - m - 1, -1):
            d += 2 * ((bits >> i) & 1) - 1
            if d <= 0:
                break
        else:
            offset = 0
            for i in dates:
                offset = 3 * offset + (1 << i)
            x = (-offset * inverse) % modulus or modulus
            output[x] = d
    return output


def suffixes(checker: Checker, n: int) -> None:
    """Compare the forward scan, affine decoding, and reflection count."""
    m = max(i for i in range(n + 1) if i**3 <= n**2)
    k = max(i for i in range(n + 1) if i**3 <= n)
    period = 1 << n
    positive = 0
    observed = {}
    for x in range(1, period + 1):
        sites, walk = trajectory(x, n)
        positive += max(walk[n - k : n]) < walk[n]
        if walk[n] == 0 and max(walk[n - m : n]) < 0:
            check_cut(sites, walk, m)
            observed[x] = -walk[n - m]
    checker.check(
        f'{n} reverse partial sums',
        positive == (1 << (n - k)) * comb(k - 1, (k - 1) // 2),
    )
    decoded = decode(n, m)
    checker.check(f'{n} balanced suffixes', observed == decoded)
    expected = 0
    for i in range(m // 2 + 1, m + 1):
        d = 2 * i - m
        if d**20 >= n**9:
            expected += (comb(m - 1, i - 1) - comb(m - 1, i)) * comb(n - m, n // 2 - i)
    a = [x for x, d in observed.items() if d**20 >= n**9]
    checker.check(f'{n} height threshold', len(a) == expected)
    den = 3 ** (n // 2)
    low = sum(x * den <= period for x in a)
    print(
        f'n={n}, m={m}, positive balanced={len(observed)}, A split={low},{len(a) - low}'
    )

    if isqrt(n) ** 2 == n:
        cap = period * n ** isqrt(n) // den
        b = {y for x in decoded for y in range(x, cap + 1, period)}
        for y in b:
            sites, walk = trajectory(y, n)
            if walk[n] or max(walk[n - m : n]) >= 0:
                raise ArithmeticError(f'period lift at {n}, {y}')
            check_cut(sites, walk, m)
        whole, rest = divmod(cap, period)
        checker.check(
            f'{n} shorter log window',
            len(b) == whole * len(observed) + sum(x <= rest for x in observed),
        )
        low = sum(y * den <= period for y in b)
        print(f'B split={low},{len(b) - low}, cutoff={cap}')


@cache
def strict(z: int, t: int) -> tuple[int, ...]:
    """List strict inverse paths, keeping all earlier heights above the tilt."""
    row = [z]
    for b in range(1, t + 1):
        parents = [2 * y for y in row]
        parents.extend((2 * y - 1) // 3 for y in row if y % 3 == 2)
        row = [x for x in parents if x**16 > z**16 << b]
    return tuple(row)


def drops(checker: Checker, limit: int) -> None:
    """Factor every strict arrival at its first strict drop from time zero."""
    paths = delayed = 0
    for z in range(1, 25):
        for t in range(1, limit + 1):
            direct = {}
            for x in strict(z, t):
                sites, _ = trajectory(x, t)
                if sites[-1] != z or earliest(sites) != t:
                    raise ArithmeticError(f'strict path at {z}, {t}, {x}')
                j = next(i for i, y in enumerate(sites) if y**16 << i < x**16)
                direct[x] = j
                delayed += j > 1
            split = {}
            for j in range(1, t + 1):
                for y in strict(z, t - j):
                    for u in strict(y, j):
                        sites, _ = trajectory(u, j)
                        if earliest(sites[:-1]) == 0:
                            if u in split:
                                raise ArithmeticError(f'duplicate cut at {z}, {t}, {u}')
                            split[u] = j
            if direct != split:
                raise ArithmeticError(f'first drop factorization at {z}, {t}')
            paths += len(direct)
    checker.check(
        'strict factorizations with immediate and delayed drops', 0 < delayed < paths
    )
    print(f'{paths} strict paths, {delayed} delayed drops')


def main() -> int:
    """Run both sets of finite checks."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for n in range(4, 13 if args.quick else 17, 2):
        suffixes(checker, n)
    drops(checker, 7 if args.quick else 11)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
