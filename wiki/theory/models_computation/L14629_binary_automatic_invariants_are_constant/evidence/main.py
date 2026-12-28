"""Check the binary sections and the residue graph behind the 2-automatic case.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14629_binary_automatic_invariants_are_constant/evidence/main.py
Allow thirty seconds; --quick is shorter. Integer arithmetic only.

For an odd prime p and c in {1, -1} the map is T(x) = x/2 at even x and
T(x) = (p x + c)/2 at odd x. H is the set of residues c 2^i modulo p. A
label (k, r) with 0 <= r < p^k stands for the section n -> f(p^k n + r).
The program checks:

- for eight primes and both signs, that the labels of the binary sections
  of levels 1 through K are exactly the pairs with r mod p in H, by a
  complete search of the binary digits;
- for every such pair, that the inverse construction of the proof gives an
  odd origin s below 2^A with T^A(s) = r, k odd inputs and A <= k p o,
  where o is the order of 2 modulo p, and that the word lifts to s + 2^A n;
- that 1093 and 3511 satisfy 2^(p-1) = 1 modulo p^2, and that at 1093 exactly
  132860 of the 398216 pairs of level 1 and 2 are reached, so this step needs
  the hypothesis;
- for each prime and every odd q through 61, that the residues y modulo pq
  with y mod p in H form one component under y -> 2y and
  y -> (p y + c)/2, which is the period argument of the proof on that
  modulus, and that offset 5 at p = 3, q = 5 gives more than one component.

With --quick the levels are lower by one and q stops at 25. The searches
are complete at each level. They do not prove the infinite statement and
do not test Cobham's theorem.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

LEVELS = {3: 7, 5: 5, 7: 4, 11: 4, 17: 3, 23: 3, 31: 3, 73: 2}


def step(x: int, p: int, c: int) -> int:
    """Apply the shortcut map with multiplier p and offset c."""
    return x // 2 if x % 2 == 0 else (p * x + c) // 2


def order(p: int) -> int:
    """Return the order of 2 modulo p."""
    o, power = 1, 2 % p
    while power != 1:
        o, power = o + 1, 2 * power % p
    return o


def residues(p: int, c: int) -> set[int]:
    """Return the residues c 2^i modulo p."""
    return {c * 2**i % p for i in range(order(p))}


def reached(p: int, c: int, top: int) -> set[tuple[int, int]]:
    """Return every label of level 1 through top that binary digits reach."""
    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        k, r = stack.pop()
        for digit in (0, 1):
            u = p**k * digit + r
            label = (k, u // 2) if u % 2 == 0 else (k + 1, (p * u + c) // 2)
            if label[0] <= top and label not in seen:
                seen.add(label)
                stack.append(label)
    return seen - {(0, 0)}


def predicted(p: int, c: int, top: int) -> set[tuple[int, int]]:
    """Return the pairs (k, r) with 1 <= k <= top and r mod p in H."""
    h = residues(p, c)
    return {(k, r) for k in range(1, top + 1) for r in range(p**k) if r % p in h}


def inverse(y: int, p: int, c: int, h: set[int], o: int) -> tuple[int, int]:
    """Return (length, x) with x odd, x mod p in H and T^length(x) = y."""
    first = next(e for e in range(1, o + 1) if (2**e * y - c) % p == 0)
    for i in range(p):
        length = first + o * i
        x = (2**length * y - c) // p
        if x % p in h:
            return (length, x)
    raise ValueError('no inverse step found')


def check_inverse(p: int, c: int, labels: set[tuple[int, int]]) -> bool:
    """Construct a binary origin for every label and follow its path."""
    h, o = residues(p, c), order(p)
    for k, r in labels:
        s, total = r, 0
        for _ in range(k):
            length, s = inverse(s, p, c, h, o)
            total += length
        if not (0 < s < 2**total and s % 2 == 1 and total <= k * p * o):
            return False
        for n in (0, 1, 3):
            x, odd = s + 2**total * n, 0
            for _ in range(total):
                odd += x % 2
                x = step(x, p, c)
            if (x, odd) != (p**k * n + r, k):
                return False
    return True


def components(p: int, c: int, q: int) -> int:
    """Count components of the residues modulo pq whose class modulo p is in H."""
    modulus = p * q
    half = (modulus + 1) // 2
    h = residues(p, c)
    parent = {y: y for y in range(modulus) if y % p in h}

    def find(y: int) -> int:
        while parent[y] != y:
            parent[y] = parent[parent[y]]
            y = parent[y]
        return y

    for y in list(parent):
        for image in (2 * y % modulus, (p * y + c) * half % modulus):
            parent[find(y)] = find(image)
    return sum(1 for y in parent if find(y) == y)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check binary sections.').parse_args()
    chk = Checker()
    for p, level in LEVELS.items():
        top = level - 1 if args.quick else level
        for c in (1, -1):
            labels = predicted(p, c, top)
            name = f'p={p}, c={c:+d}, levels 1 to {top}'
            chk.check(
                f'{name}: the {len(labels)} labels are reached',
                reached(p, c, top) == labels,
            )
            chk.check(
                f'{name}: the inverse construction holds', check_inverse(p, c, labels)
            )
    for p in (1093, 3511):
        chk.check(f'2^(p-1) = 1 modulo p^2 at p={p}', pow(2, p - 1, p * p) == 1)
    chk.check(
        '2^(p-1) differs from 1 modulo p^2 at the eight primes',
        all(pow(2, p - 1, p * p) != 1 for p in LEVELS),
    )
    for c in (1, -1):
        got, want = reached(1093, c, 2), predicted(1093, c, 2)
        chk.check(
            f'p=1093, c={c:+d}: {len(got)} of {len(want)} labels are reached',
            got < want and (len(got), len(want)) == (132860, 398216),
        )
    largest = 25 if args.quick else 61
    for p in LEVELS:
        single = all(
            components(p, c, q) == 1 for c in (1, -1) for q in range(1, largest + 1, 2)
        )
        chk.check(f'p={p}: one component modulo pq for odd q <= {largest}', single)
    chk.check('offset 5, p=3, q=5: more than one component', components(3, 5, 5) > 1)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
