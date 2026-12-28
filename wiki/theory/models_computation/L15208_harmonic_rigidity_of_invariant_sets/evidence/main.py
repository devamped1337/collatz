"""Check the steps and the finite instances of the harmonic rigidity theorem.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence/main.py
Allow one minute; --quick takes a few seconds. All checks use Python
integers and fractions. The block sums printed for every basin are
floating-point observations that no check reads.

Checks:

- cells: at rational points x the cell of residue r at level h splits
  into the cells of residue 2r of 2y and 2y + eps q, the cell of
  x + q/2^h belongs to y + q, and the cell of a x in the class of a y
  belongs to a y + eps q k with 0 <= k < a;
- drops: counted over all cells of one level, the half cells on which the
  label falls from 1 to 0 are those of the losses;
- dilation: on the basins of 3x + d, |f(a y + eps q k) - f(y)| is at most
  the number of changes at distance q along the path of the proof, and a
  function that breaks the odd relation violates this bound;
- block sums: for each basin of 3x - 1 the sum of 1/n over the n of a
  block [2^h, 2^(h+1)), 12 <= h <= 15, with n in the basin and 2n - 1
  outside it is between 3/50 and 2/25, by integer bounds;
- periodic instances: for every odd period P in range the periodic
  functions with the relations and no loss are the functions of
  n mod gcd(P, q) constant on the orbits of 2 and a, by union-find;
- the identity and the error bound behind the loss and gain sums;
- the three examples: a power of two as multiplier, the powers of 2, and
  the integers prime to 3 for a = 5, q = 1, s = 4.
"""

from __future__ import annotations

import math
import random
from collections.abc import Callable
from fractions import Fraction

from tools import Checker, evidence_parser

# maps x/2, (3x+d)/2 with least cycle elements that the table must find
BASINS: dict[int, tuple[int, ...]] = {
    -1: (1, 5, 17),
    5: (1, 5, 19, 23, 187, 347),
    7: (5, 7),
    23: (5, 7, 23, 41),
}


def cell(x: Fraction, h: int, rho: int, q: int, eps: int) -> int:
    """Return y = rho mod q whose level-h cell contains x."""
    point = x * 2**h
    if eps == 1:
        base = math.floor(point)
        return base - (base - rho) % q
    base = math.ceil(point)
    return base + (rho - base) % q


def check_cells(chk: Checker, samples: int) -> None:
    """Check the halving of cells and the offsets of the dilation by a."""
    rng = random.Random(99110)
    halves = True
    shifts = True
    offsets = True
    for q in (1, 3, 5, 7, 23):
        for eps in (1, -1):
            for a in (3, 5, 6, 7, 11):
                if math.gcd(a, q) > 1:
                    continue
                seen = set()
                for _ in range(samples):
                    x = Fraction(rng.randrange(1, 4000), rng.randrange(1, 60))
                    h = rng.randrange(6)
                    rho = rng.randrange(q)
                    y = cell(x, h, rho, q, eps)
                    # position of x inside the cell, in [0, q)
                    theta = eps * (x * 2**h - y)
                    child = 2 * y if 2 * theta < q else 2 * y + eps * q
                    halves = halves and 0 <= theta < q
                    halves = halves and cell(x, h + 1, 2 * rho, q, eps) == child
                    moved = cell(x + Fraction(q, 2**h), h, rho, q, eps)
                    shifts = shifts and moved == y + q
                    shift = eps * (cell(a * x, h, a * rho, q, eps) - a * y)
                    offsets = offsets and shift % q == 0 and 0 <= shift < a * q
                    seen.add(shift // q)
                offsets = offsets and seen == set(range(a))
    chk.check('each cell splits into the cells of 2y and 2y + eps q', halves)
    chk.check('the translation by q/2^h moves the cell of y to y + q', shifts)
    chk.check('the dilation by a has exactly the offsets 0 <= k < a', offsets)


def basin_labels(d: int, limit: int) -> list[int]:
    """Label every start through limit by the least element of its cycle."""
    labels = [0] * (limit + 1)
    for start in range(1, limit + 1):
        if labels[start]:
            continue
        path: list[int] = []
        place: dict[int, int] = {}
        x = start
        while True:
            if x <= limit and labels[x]:
                found = labels[x]
                break
            if x in place:
                found = min(path[place[x] :])
                break
            if len(path) > 20_000:
                raise ValueError(f'Unresolved trajectory from {start}')
            place[x] = len(path)
            path.append(x)
            x = x // 2 if x % 2 == 0 else (3 * x + d) // 2
        for y in path:
            if y <= limit:
                labels[y] = found
    return labels


def check_drops(chk: Checker, f: list[int], q: int, eps: int, name: str) -> None:
    """Compare the falling half cells of one level with the losses."""
    level = 9
    ok = True
    total = 0
    for rho in range(q):
        # parents y = rho mod q in a range of whole cells
        first = 2**level + (rho - 2**level) % q
        parents = range(first, first + q * 300, q)
        losses = sum(f[y] * (1 - f[2 * y + eps * q]) for y in parents)
        falls = 0
        # children of residue 2 rho that tile the same range
        low = 2 * first if eps == 1 else 2 * first - q
        for z in range(low, low + 2 * q * 300, q):
            middle = Fraction(2 * z + eps * q, 2 ** (level + 2))
            parent = cell(middle, level, rho, q, eps)
            ok = ok and parent in parents
            ok = ok and cell(middle, level + 1, 2 * rho, q, eps) == z
            falls += f[parent] * (1 - f[z])
        ok = ok and falls == losses
        total += losses
    chk.check(f'falling half cells are the losses, {name}', ok)
    # a nonzero count shows that the comparison is not empty
    chk.check(f'the compared range holds losses, {name}', total > 0)


def path_violations(
    f: Callable[[int], int], a: int, q: int, eps: int, s: int, top: int
) -> int:
    """Count failures of the pointwise bound for the dilation by a."""
    bad = 0
    start = s // q
    for y in range(4 * q + 4, top):
        low = 2 * y if eps == 1 else 2 * y - q
        first = abs(f(low + q) - f(low))
        for k in range(a):
            end = eps * k
            path = range(min(start, end), max(start, end))
            steps = sum(abs(f(a * y + q * (j + 1)) - f(a * y + q * j)) for j in path)
            bad += abs(f(a * y + eps * q * k) - f(y)) > first + steps
    return bad


def check_basins(chk: Checker, top: int) -> None:
    """Check the relations, the dilation bound and the drops on basins."""
    for d, cycles in BASINS.items():
        q, eps = abs(d), 1 if d > 0 else -1
        labels = basin_labels(d, 3 * top + 5 * q)
        chk.check(
            f'3x+({d}): the cycles found are {cycles}',
            tuple(sorted(set(labels[1:]))) == cycles,
        )
        chk.check(
            f'3x+({d}): f(2n) = f(n) and f(2n+d) = f(3n+2d)',
            all(labels[2 * n] == labels[n] for n in range(1, top))
            and all(
                labels[2 * n + d] == labels[3 * n + 2 * d]
                for n in range(1, top)
                if 2 * n + d >= 1 and 3 * n + 2 * d >= 1
            ),
        )
        for c in cycles:
            f = [int(value == c) for value in labels]
            bad = path_violations(f.__getitem__, 3, q, eps, 2 * d, top)
            chk.check(f'3x+({d}), basin of {c}: dilation bound', bad == 0)
            sums = []
            for h in range(4, top.bit_length() - 1):
                block = range(2**h, 2 ** (h + 1))
                sums.append(
                    sum(f[n] * (1 - f[2 * n + d]) / n for n in block if 2 * n + d >= 1)
                )
            shown = ' '.join(f'{value:.3f}' for value in sums[-4:])
            print(f'  block sums of losses, last four (no check): {shown}')
        # the first basin with losses in both signs
        if d in (-1, 5):
            f = [int(value == 1) for value in labels]
            check_drops(chk, f, q, eps, f'3x+({d}), basin of 1')
    # {1,2,4} mod 7 is stable under 2 and not under 3
    control = path_violations(lambda n: int(n % 7 in (1, 2, 4)), 3, 1, 1, 2, 400)
    chk.check('control: a function without the odd relation breaks it', control > 0)


def check_block_sums(chk: Checker) -> None:
    """Bound the block sums of losses for the basins of 3x - 1."""
    scale = 2**64
    labels = basin_labels(-1, 2**17)
    for c in BASINS[-1]:
        ok = True
        for h in range(12, 16):
            losses = [
                n
                for n in range(2**h, 2 ** (h + 1))
                if labels[n] == c and labels[2 * n - 1] != c
            ]
            # low <= scale * sum(1/n) <= low + len(losses)
            low = sum(scale // n for n in losses)
            ok = ok and 3 * scale < 50 * low
            ok = ok and 25 * (low + len(losses)) < 2 * scale
        chk.check(f'3x-1, basin of {c}: block sums between 3/50 and 2/25', ok)


def classes(size: int, edges: list[tuple[int, int]]) -> list[int]:
    """Return the least member of each point's component."""
    parent = list(range(size))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for x, y in edges:
        u, v = find(x), find(y)
        parent[max(u, v)] = min(u, v)
    return [find(x) for x in range(size)]


def check_periodic(chk: Checker, bound: int) -> None:
    """Classify the periodic functions with the hypotheses of the theorem."""
    cases = 0
    several = 0
    wrong = 0
    for q in (1, 3, 5, 7, 9, 15, 23):
        for a in (3, 5, 6, 7, 9, 10, 12):
            if math.gcd(a, q) > 1:
                continue
            for eps in (1, -1):
                for s in (-q, 0, q, 2 * q, 5 * q):
                    for period in range(1, bound, 2):
                        points = range(period)
                        edges = [(n, 2 * n % period) for n in points]
                        edges += [
                            ((2 * n + eps * q) % period, (a * n + s) % period)
                            for n in points
                        ]
                        edges += [(n, (2 * n + eps * q) % period) for n in points]
                        got = classes(period, edges)
                        g = math.gcd(period, q)
                        moves = [(r, 2 * r % g) for r in range(g)]
                        moves += [(r, a * r % g) for r in range(g)]
                        types = classes(g, moves)
                        wrong += any(got[n] != types[n % g] for n in points)
                        cases += 1
                        several += len(set(types)) > 1
    print(f'  {cases} periodic cases, {several} with more than one residue type')
    chk.check('periodic instances are the unions of residue types', wrong == 0)
    chk.check('some periodic instances are not constant', several > 0)


def check_sums(chk: Checker, tops: tuple[int, ...]) -> None:
    """Check the bound for the difference of the loss and the gain sums."""
    rng = random.Random(7)
    ok = True
    for q in (1, 3, 5, 9, 23):
        for eps in (1, -1):
            for mode in range(6):
                size = 2 * tops[-1] + q + 1
                if mode == 0:
                    odd = [1] * size
                elif mode == 1:
                    odd = [int(k % (q + 2) == 1) for k in range(size)]
                else:
                    odd = [rng.randrange(2) for _ in range(size)]
                f = [0] * size
                for n in range(1, size):
                    f[n] = odd[n] if n % 2 else f[n // 2]
                for top in tops:
                    span = [n for n in range(1, top + 1) if 2 * n + eps * q >= 1]
                    left = sum(
                        (Fraction(f[n] - f[2 * n + eps * q], n) for n in span),
                        Fraction(0),
                    )
                    tail = sum(
                        (Fraction(f[k], k) for k in range(top + 1, 2 * top + 1)),
                        Fraction(0),
                    )
                    images = {2 * n + eps * q for n in span}
                    wanted = set(range(1, 2 * top + 1, 2))
                    error = sum(
                        (Fraction(q, n * (2 * n + eps * q)) for n in span),
                        Fraction(0),
                    )
                    error += sum(
                        (Fraction(1, n) for n in range(1, top + 1) if n not in span),
                        Fraction(0),
                    )
                    error += sum((Fraction(2, k) for k in images ^ wanted), Fraction(0))
                    ok = ok and abs(left + 2 * tail) <= error
                    ok = ok and error <= 6 * (1 + q.bit_length())
    chk.check('loss sum less gain sum is -2(S(2X)-S(X)) within the error', ok)


def lower_half(n: int) -> int:
    """Return 1 if n < sqrt(2) 2^h for the h with 2^h <= n < 2^(h+1)."""
    h = n.bit_length() - 1
    return int(n * n < 2 ** (2 * h + 1))


def check_examples(chk: Checker, height: int) -> None:
    """Check the three examples that bound the theorem."""
    top = 2**height
    ok = all(lower_half(2 * n) == lower_half(n) for n in range(1, top))
    for a, q, eps in ((4, 1, 1), (4, 5, -1), (2, 3, 1), (8, 7, -1)):
        s = a // 2 * eps * q
        for n in range(q, top):
            ok = ok and lower_half(2 * n + eps * q) == lower_half(a * n + s)
        for h in range(q.bit_length() + 1, height):
            block = range(2**h, 2 ** (h + 1))
            losses = sum(
                lower_half(n) * (1 - lower_half(2 * n + eps * q)) for n in block
            )
            changes = sum(lower_half(n) != lower_half(n + q) for n in block)
            ok = ok and losses <= q and changes <= 2 * q
    chk.check('multiplier a power of 2: relations, few losses and changes', ok)
    # the shares of the example through 2^h and through sqrt(2) 2^h differ
    count = sum(lower_half(n) for n in range(1, top + 1))
    turn = math.isqrt(2 * top * top)
    longer = count + sum(lower_half(n) for n in range(top + 1, turn + 1))
    chk.check(
        'its share is below 0.42 at 2^h and above 0.58 at sqrt(2) 2^h',
        Fraction(count, top) < Fraction(42, 100)
        and Fraction(longer, turn) > Fraction(58, 100),
    )

    def power(n: int) -> int:
        return int(n & (n - 1) == 0)

    relations = all(
        power(2 * n) == power(n) and power(2 * n + 1) == power(3 * n)
        for n in range(1, top)
    )
    total = sum(
        (Fraction(1, n) for n in range(1, top) if power(n) and not power(2 * n + 1)),
        Fraction(0),
    )
    chk.check('powers of 2, a = 3, s = 0: both relations', relations)
    chk.check(
        'powers of 2: the losses below 2^h sum to 2 - 2^(1-h)',
        total == 2 - Fraction(2, top),
    )
    ok = True
    for h in range(1, height):
        block = range(2**h, 2 ** (h + 1))
        ok = ok and sum(power(n) * (1 - power(2 * n + 1)) for n in block) == 1
        ok = ok and sum(power(n) != power(n + 1) for n in block) == 2
    chk.check('powers of 2: one loss and two changes in each block', ok)

    def coprime(n: int) -> int:
        return int(n % 3 != 0)

    chk.check(
        'prime to 3, a = 5, q = 1, s = 4: relations hold, classes 1 mod 3 are losses',
        all(
            coprime(2 * n) == coprime(n)
            and coprime(2 * n + 1) == coprime(5 * n + 4)
            and coprime(n) * (1 - coprime(2 * n + 1)) == int(n % 3 == 1)
            for n in range(1, 1000)
        ),
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check harmonic rigidity.').parse_args()
    chk = Checker()
    check_cells(chk, 300 if args.quick else 3000)
    check_basins(chk, 2**12 if args.quick else 2**16)
    check_block_sums(chk)
    check_periodic(chk, 32 if args.quick else 100)
    check_sums(chk, (3, 40) if args.quick else (1, 2, 3, 7, 40, 300))
    check_examples(chk, 12 if args.quick else 16)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
