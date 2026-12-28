"""Check the finite levels of the ergodicity claim on the profinite integers.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence/main.py
Either mode takes a few seconds. Integer and rational arithmetic only.

For c = 1 and c = -1 the map is x/2 on even x and (3x + c)/2 on odd x. A
class modulo 2N determines the image class modulo N. The program checks:

- the number of classes modulo 2N over each class modulo N, which is the
  density of the image of Haar measure in clause (a);
- that no union of classes modulo N other than the empty and the full one
  is invariant, for every N in range, with 3x + 5 as a control where a
  proper invariant union exists;
- that the parity word of length m and the class modulo 2^m determine each
  other, with the affine form of the m-th iterate;
- that the odd return maps reach -c from every class modulo every odd N;
- the reversal of the gaps in the law of a product of return maps;
- the exact law of the 3-adic sum modulo 3^n: its projections, its
  one-step invariance, its value modulo nine, and its product form with
  the uniform law modulo five from a uniform start.

Last, it prints the mean distances of successive densities. These are
observations: no check reads them. The finite checks do not prove that the
densities converge, and they do not prove ergodicity. The proof page takes
the convergence from L13756 and passes to the limit.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

SIGNS = (1, -1)

# a law on Z/N as integer numerators over one denominator
Law = tuple[list[int], int]


def step(x: int, c: int) -> int:
    """Apply the shortcut map with additive constant c to an integer."""
    return x // 2 if x % 2 == 0 else (3 * x + c) // 2


def components(n: int, c: int) -> int:
    """Count the components of the graph joining x to its image modulo n."""
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    count = n
    for x in range(2 * n):
        a, b = find(x % n), find(step(x, c) % n)
        if a != b:
            parent[a] = b
            count -= 1
    return count


def check_density(chk: Checker, top: int) -> None:
    """Check the image of Haar measure on classes modulo each N."""
    for c in SIGNS:
        ok = True
        for n in range(3, top + 1, 3):
            counts = Counter(step(x, c) % n for x in range(2 * n))
            ok = ok and all(
                counts[r] == 1 + 3 * ((r - 2 * c) % 3 == 0) for r in range(n)
            )
        chk.check(f'c={c}: each class has 1 or 4 preimages modulo 2N, N to {top}', ok)


def check_invariant_unions(chk: Checker, top: int) -> None:
    """Check that only trivial unions of classes are invariant."""
    for c in SIGNS:
        ok = all(components(n, c) == 1 for n in range(1, top + 1))
        chk.check(f'c={c}: no proper invariant union of classes, N to {top}', ok)
    control = all(components(n, 5) > 1 for n in range(5, top + 1, 5))
    chk.check('control 3x+5: a proper invariant union when 5 divides N', control)


def check_parities(chk: Checker, top: int) -> None:
    """Check the bijection of parity words and the affine iterates."""
    for c in SIGNS:
        bijective = True
        affine = True
        for m in range(top + 1):
            words = set()
            for r in range(2**m):
                x, word, odd = r, [], 0
                for _ in range(m):
                    word.append(x % 2)
                    odd += x % 2
                    x = step(x, c)
                words.add(tuple(word))
                for v in (1, 2, 3):
                    y = r + 2**m * v
                    for _ in range(m):
                        y = step(y, c)
                    affine = affine and y == x + 3**odd * v
            bijective = bijective and len(words) == 2**m
        chk.check(
            f'c={c}: parity words match classes modulo 2^m, m to {top}', bijective
        )
        chk.check(f'c={c}: iterates are affine with slope 3^j, m to {top}', affine)


def check_return_chain(chk: Checker, top: int) -> None:
    """Check that the return maps lead every class modulo odd N to -c."""
    for c in SIGNS:
        fixed = True
        reached = True
        for n in range(1, top + 1, 2):
            half = pow(2, -1, n) if n > 1 else 0
            target = -c % n
            before: list[list[int]] = [[] for _ in range(n)]
            for y in range(n):
                first = (3 * y + c) * half % n
                before[first].append(y)
                before[first * half % n].append(y)
            fixed = fixed and (3 * target + c) * half % n == target
            seen = {target}
            queue = [target]
            while queue:
                for y in before[queue.pop()]:
                    if y not in seen:
                        seen.add(y)
                        queue.append(y)
            reached = reached and len(seen) == n
        chk.check(f'c={c}: the first return map fixes -c, odd N to {top}', fixed)
        chk.check(f'c={c}: -c is reached from every class, odd N to {top}', reached)


def check_reversal(chk: Checker, top: int) -> None:
    """Check that products of return maps have the law with reversed gaps."""
    ok = True
    for n in range(1, top + 1):
        for start in (Fraction(0), Fraction(5), Fraction(-7, 11)):
            forward: Counter[tuple[int, Fraction]] = Counter()
            series: Counter[tuple[int, Fraction]] = Counter()
            for gaps in product((1, 2, 3), repeat=n):
                y = start
                for e in gaps:
                    y = (3 * y + 1) / 2**e
                forward[(sum(gaps), y)] += 1
                total, height = Fraction(0), 0
                for k, e in enumerate(gaps):
                    height += e
                    total += Fraction(3**k, 2**height)
                series[(height, Fraction(3**n, 2**height) * start + total)] += 1
            ok = ok and forward == series
    chk.check(f'products of n return maps match the series, n to {top}', ok)


def gap_weights(period: int) -> Law:
    """Return the law of a geometric gap modulo period, on 1 through period."""
    return ([2 ** (period - a) for a in range(1, period + 1)], 2**period - 1)


def ternary_laws(top: int) -> list[Law]:
    """Return the laws of the 3-adic sum modulo 3^n for n = 0 through top."""
    laws: list[Law] = [([1], 1)]
    for n in range(1, top + 1):
        modulus = 3**n
        weights, whole = gap_weights(2 * 3 ** (n - 1))
        old, denominator = laws[-1]
        new = [0] * modulus
        half = pow(2, -1, modulus)
        scale = 1
        for weight in weights:
            scale = scale * half % modulus
            for y, mass in enumerate(old):
                if mass:
                    new[scale * (1 + 3 * y) % modulus] += weight * mass
        laws.append((new, whole * denominator))
    return laws


def check_ternary_laws(chk: Checker, laws: list[Law]) -> None:
    """Check total mass, projections, invariance and the law modulo nine."""
    top = len(laws) - 1
    total = all(sum(masses) == whole for masses, whole in laws)
    chk.check(f'the laws modulo 3^n have mass one, n to {top}', total)
    nested = True
    invariant = True
    for n in range(1, top + 1):
        size = 3 ** (n - 1)
        (low, low_whole), (high, high_whole) = laws[n - 1], laws[n]
        for v in range(size):
            mass = sum(high[v + size * i] for i in range(3))
            nested = nested and mass * low_whole == low[v] * high_whole
        for v in range(3 * size):
            # twice the mass at v equals the mass from the two branches
            twice = 2 * v % (3 * size)
            odd = low[(twice - 1) // 3 % size] if twice % 3 == 1 else 0
            left = (2 * high[v] - high[twice]) * low_whole
            invariant = invariant and left == odd * high_whole
    chk.check(f'the laws are consistent under reduction, n to {top}', nested)
    chk.check(f'the laws are invariant under one fair step, n to {top}', invariant)
    masses, whole = laws[2]
    nine = [Fraction(mass, whole) for mass in masses]
    chk.check(
        'the law modulo nine is (0,8,16,0,11,4,0,2,22)/63',
        nine == [Fraction(k, 63) for k in (0, 8, 16, 0, 11, 4, 0, 2, 22)],
    )
    thirds = [sum(nine[r::3], Fraction(0)) for r in range(3)]
    chk.check(
        'the classes 0,1,2 modulo three have mass 0,1/3,2/3',
        thirds == [Fraction(0), Fraction(1, 3), Fraction(2, 3)],
    )


def check_product_form(chk: Checker, laws: list[Law]) -> None:
    """Check two return steps from the uniform law modulo 45."""
    # two has multiplicative order twelve modulo 45
    weights, whole = gap_weights(12)
    law = [Fraction(1, 45)] * 45
    half = pow(2, -1, 45)
    for _ in range(2):
        new = [Fraction(0)] * 45
        for a, weight in enumerate(weights, start=1):
            for y, mass in enumerate(law):
                new[pow(half, a, 45) * (1 + 3 * y) % 45] += (
                    Fraction(weight, whole) * mass
                )
        law = new
    masses, denominator = laws[2]
    ok = all(law[y] == Fraction(masses[y % 9], 5 * denominator) for y in range(45))
    chk.check('two return steps from uniform modulo 45 give the product law', ok)


def observe(laws: list[Law]) -> None:
    """Print the mean distances of successive densities; nothing is checked."""
    print('  mean distance of the densities at levels n and n+1 (no check):')
    for n in range(len(laws) - 1):
        (low, low_whole), (high, high_whole) = laws[n], laws[n + 1]
        size = 3**n
        distance = sum(
            abs(3 * mass * low_whole - low[v % size] * high_whole)
            for v, mass in enumerate(high)
        )
        value = Fraction(distance, 3 * low_whole * high_whole)
        print(f'    n={n}: {float(value):.4f}')


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check the finite levels.').parse_args()
    chk = Checker()
    check_density(chk, 90 if args.quick else 600)
    check_invariant_unions(chk, 100 if args.quick else 600)
    check_parities(chk, 7 if args.quick else 11)
    check_return_chain(chk, 101 if args.quick else 1201)
    check_reversal(chk, 3 if args.quick else 6)
    laws = ternary_laws(4 if args.quick else 6)
    check_ternary_laws(chk, laws)
    check_product_form(chk, laws)
    observe(laws)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
