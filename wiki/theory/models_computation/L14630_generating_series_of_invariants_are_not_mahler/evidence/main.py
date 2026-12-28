"""Exclude Mahler equations of small order and degree for three 3x-1 basins.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14630_generating_series_of_invariants_are_not_mahler/evidence/main.py
Allow ten seconds; --quick is shorter. Integer arithmetic only.

The map is T(x) = x/2 at even x and T(x) = (3x-1)/2 at odd x. For the
cycles of 1, 5 and 17 let F be the series of the indicator of the starts
that enter the cycle. The program checks:

- that every start below N = 32768 enters one of the three cycles and
  that each indicator is invariant on this range;
- for the bases k = 2 and k = 3, that no polynomials Q, P_0, ..., P_3 of
  degree at most 100, not all zero, over any field of characteristic zero
  satisfy Q(z) + sum P_i(z) F(z^(k^i)) = 0. The coefficients below N of the
  505 series z^j and z^j F(z^(k^i)) form an integer matrix. Full column rank
  modulo 2 gives an odd maximal minor, so the rank is full in
  characteristic zero;
- the controls: the Thue-Morse series satisfies an inhomogeneous equation
  in base 2 and the homogeneous equation that the proof makes from it,
  verified on all coefficients below N, and its rank modulo 2 is not full;
  the series z/(1-z) of a constant invariant has deficient rank in both
  bases.

With --quick N is 8192, the degree is at most 40 and the order at most 2.
The claim excludes equations of every order and degree. It rests on
published theorems that this program does not test. No nonconstant
invariant of 3x+1 is known, so none is tested.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

Poly = dict[int, int]


def step(x: int) -> int:
    """Apply the shortcut map of 3x-1."""
    return x // 2 if x % 2 == 0 else (3 * x - 1) // 2


def basins(top: int) -> list[int]:
    """Label each start below top by the seed 1, 5 or 17 of its cycle."""
    label: dict[int, int] = {}
    for seed in (1, 5, 17):
        x = seed
        while x not in label:
            label[x] = seed
            x = step(x)
    for n in range(1, top):
        trail = []
        x = n
        while x not in label:
            trail.append(x)
            x = step(x)
        for y in trail:
            label[y] = label[x]
    return [0] + [label[n] for n in range(1, top)]


def columns(f: list[int], k: int, order: int, degree: int) -> list[int]:
    """Return z^j and z^j F(z^(k^i)) modulo 2 and z^N as bit vectors."""
    size = len(f)
    mask = (1 << size) - 1
    series = [1]
    for i in range(order + 1):
        power = k**i
        series.append(
            sum(1 << (power * n) for n in range((size - 1) // power + 1) if f[n] % 2)
        )
    return [(entry << j) & mask for entry in series for j in range(degree + 1)]


def rank_modulo_two(vectors: list[int]) -> int:
    """Return the rank of bit vectors over the field of two elements."""
    pivots: dict[int, int] = {}
    for vector in vectors:
        while vector:
            top = vector.bit_length()
            if top not in pivots:
                pivots[top] = vector
                break
            vector ^= pivots[top]
    return len(pivots)


def multiply(a: Poly, b: Poly) -> Poly:
    """Multiply two sparse polynomials."""
    out: Poly = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, 0) + x * y
    return {i: x for i, x in out.items() if x}


def subtract(a: Poly, b: Poly) -> Poly:
    """Subtract two sparse polynomials."""
    out = {i: a.get(i, 0) - b.get(i, 0) for i in a.keys() | b.keys()}
    return {i: x for i, x in out.items() if x}


def spread(a: Poly, k: int) -> Poly:
    """Substitute z^k for z."""
    return {k * i: x for i, x in a.items()}


def homogeneous(q: Poly, p: list[Poly], k: int) -> list[Poly]:
    """Return the coefficients of Q(z^k) E(z) - Q(z) E(z^k)."""
    lifted = spread(q, k)
    left = [multiply(lifted, entry) for entry in p] + [{}]
    right = [{}] + [multiply(q, spread(entry, k)) for entry in p]
    return [subtract(a, b) for a, b in zip(left, right, strict=True)]


def vanishes(q: Poly, p: list[Poly], f: list[int], k: int) -> bool:
    """Check Q + sum P_i F(z^(k^i)) = 0 on every coefficient below len(f)."""
    size = len(f)
    total = [0] * size
    for i, x in q.items():
        total[i] += x
    for i, entry in enumerate(p):
        for shift, x in entry.items():
            for n in range((size - 1 - shift) // k**i + 1):
                total[shift + k**i * n] += x * f[n]
    return not any(total)


def check_basins(chk: Checker, size: int, order: int, degree: int) -> None:
    """Check invariance and the rank for the three basins and both bases."""
    labels = basins(size)
    chk.check(
        'every start enters the cycle of 1, 5 or 17', set(labels[1:]) == {1, 5, 17}
    )
    for seed in (1, 5, 17):
        f = [int(label == seed) for label in labels]
        even = all(f[2 * n] == f[n] for n in range(1, size // 2))
        odd = all(f[2 * n + 1] == f[3 * n + 1] for n in range((size - 1) // 3))
        chk.check(f'the indicator of the basin of {seed} is invariant', even and odd)
        for k in (2, 3):
            vectors = columns(f, k, order, degree)
            rank = rank_modulo_two(vectors)
            chk.check(
                f'basin of {seed}, base {k}: rank {rank} of {len(vectors)} columns',
                rank == len(vectors),
            )


def check_controls(chk: Checker, size: int, order: int, degree: int) -> None:
    """Check that series with a Mahler equation are recognized."""
    morse = [n.bit_count() % 2 for n in range(size)]
    # (1 - z^2) t(z) = (1 - z)(1 - z^2) t(z^2) + z
    q = {1: -1}
    p = [{0: 1, 2: -1}, {0: -1, 1: 1, 2: 1, 3: -1}]
    chk.check('Thue-Morse: the inhomogeneous equation holds', vanishes(q, p, morse, 2))
    lifted = homogeneous(q, p, 2)
    chk.check('Thue-Morse: the homogeneous equation is not trivial', bool(lifted[-1]))
    chk.check(
        'Thue-Morse: the homogeneous equation holds', vanishes({}, lifted, morse, 2)
    )
    vectors = columns(morse, 2, order, degree)
    chk.check(
        'Thue-Morse, base 2: the rank is deficient',
        rank_modulo_two(vectors) < len(vectors),
    )
    constant = [0] + [1] * (size - 1)
    for k in (2, 3):
        vectors = columns(constant, k, order, degree)
        chk.check(
            f'constant invariant, base {k}: the rank is deficient',
            rank_modulo_two(vectors) < len(vectors),
        )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Exclude small Mahler equations.').parse_args()
    chk = Checker()
    size, order, degree = (2**13, 2, 40) if args.quick else (2**15, 3, 100)
    check_basins(chk, size, order, degree)
    check_controls(chk, size, order, degree)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
