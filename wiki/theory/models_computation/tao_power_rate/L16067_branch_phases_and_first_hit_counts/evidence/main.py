"""Test branch phases, the reversed offset, and first-hit residue classes.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence/main.py
Use --quick for four instead of eight phase examples and 32 instead
of 128 starts of each sign per hit test. Both modes take a few seconds
or less using integers, the standard library, and tools. These checks
cover finite identities only, with no limit or density estimate.
"""

from __future__ import annotations

from math import gcd, lcm

from tools import Checker, evidence_parser


def order(base: int, m: int) -> int:
    """Return the order of a unit, including the trivial group."""
    h = 1
    while pow(base, h, m) != 1 % m:
        h += 1
    return h


def components(d: int, q: int, a: int, b: int, t: int) -> set[int]:
    """Solve both phase equations on the full residue graph by propagation."""
    unseen = set(range(q))
    supported = set()
    half = pow(2, -1, q)
    while unseen:
        start = min(unseen)
        labels = {start: 0}
        stack = [start]
        consistent = True
        while stack:
            r = stack.pop()
            for s, shift in ((r * half % q, a), ((3 * r + d) * half % q, a + b)):
                phase = (labels[r] - shift) % t
                if s in labels:
                    consistent &= labels[s] == phase
                else:
                    labels[s] = phase
                    stack.append(s)
        unseen.difference_update(labels)
        if consistent:
            supported.update(labels)
    return supported


def phases(d: int, q: int, t: int, check: Checker) -> None:
    """Compare the supported residues with the kernel test on each orbit."""
    e = gcd(d, q)
    relations = {}
    for r in range(q):
        f = e // gcd(e, r)
        if f not in relations:
            relations[f] = [
                (i, j)
                for i in range(order(2, f) + 1)
                for j in range(order(3, f) + 1)
                if pow(2, i, f) == pow(3, j, f)
            ]
    for a in range(t):
        for b in range(t):
            allowed = {
                f
                for f, pairs in relations.items()
                if all((a * i + b * j) % t == 0 for i, j in pairs)
            }
            predicted = {r for r in range(q) if e // gcd(e, r) in allowed}
            check.check(
                f'phase {d=} {q=} {t=} {a=} {b=}',
                components(d, q, a, b, t) == predicted,
            )


def first_hits(d: int, q: int, m: int, n: int, bound: int, check: Checker) -> int:
    """Place actual first hits in cells obtained by independent exponent sweeps."""
    targets = {1, -1, 5, -5, 7, -7, 11, -11}
    e = gcd(q, d)
    cells: dict[tuple[int, int], set[tuple[int, int]]] = {}
    for y in targets:
        for i in range(lcm(m, order(2, e))):
            for j in range(lcm(n, order(3, e))):
                a = y * pow(2, i, e) * pow(3, -j, e) % e
                cells.setdefault((y, a), set()).add((i % m, j % n))
    count = 0
    for x in range(-bound, bound + 1):
        if x == 0:
            continue
        v = x
        odd = 0
        for h in range(65):
            if v in targets:
                count += 1
                check.check(
                    f'first hit {d=} {q=} {x=} {v=}',
                    (h % m, odd % n) in cells.get((v, x % q % e), set()),
                )
                break
            odd += v % 2
            v = (3 * v + d) // 2 if v % 2 else v // 2
    if d == 5:
        check.check(
            'combined obstruction at five',
            cells[1, 1] == {(i, -i % 4) for i in range(4)},
        )
    return count


def returns(d: int, x: int, n: int, check: Checker) -> None:
    """Read n actual return gaps and evaluate the reversed ternary series."""
    gaps = []
    v = x
    for _ in range(n):
        v = 3 * v + d
        g = (v & -v).bit_length() - 1
        gaps.append(g)
        v >>= g
    modulus = 3**n
    h = 0
    offset = 0
    for j, gap in enumerate(reversed(gaps)):
        h += gap
        offset += 3**j * pow(2, -h, modulus)
    check.check(f'return {x=} {d=} {n=}', (v - d * offset) % modulus == 0)


def main() -> int:
    """Run the phase, hit, and return checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    bound = 32 if args.quick else 128
    examples = [
        (5, 5, 4),
        (-7, 35, 6),
        (11, 11, 10),
        (1, 13, 4),
        (-13, 13, 12),
        (23, 23, 11),
        (25, 25, 20),
        (35, 35, 12),
    ]
    for case in examples[:4] if args.quick else examples:
        phases(*case, check)
    cases = [
        (5, 30, 4, 4),
        (-7, 42, 3, 6),
        (25, 5, 4, 2),
        (-35, 35, 3, 2),
        (23, 9, 5, 6),
    ]
    hits = 0
    for d, q, m, n in cases:
        hits += first_hits(d, q, m, n, bound, check)
        for x in range(1 - bound, bound, 2):
            for length in (1, 3, 7):
                returns(d, x, length, check)
    check.check('first hit pairs', hits == (283 if args.quick else 1064))
    print('Phase examples', 4 if args.quick else 8, 'start bound', bound, 'hits', hits)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
