"""Check the binary sections of px+1 and px-1 and two control invariants.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14628_odd_base_automatic_invariants_are_constant/evidence/main.py
Allow ten seconds; --quick is shorter. Integer arithmetic only.

For odd p and c in {1, -1} the map is T(x) = x/2 at even x and
T(x) = (p x + c)/2 at odd x. The program checks:

- for six odd p, both signs, every a through 10 and every 0 <= s < 2^a,
  that T^a(2^a n + s) = p^k n + r for four values of n, where k counts the
  odd inputs of the path of s and r = T^a(s) satisfies 0 <= r < p^k;
- that the indicator of the multiples of 5 is an invariant of the offset
  c = 5 at p = 3, is not constant, and has exactly five ternary sections,
  so the hypothesis on c cannot be dropped;
- that the indicator of the starts of 3x-1 that enter the cycle of 5 has
  pairwise different ternary sections at every level through 5.

With --quick a stops at 7 and the ternary level at 4. The last check gives
a lower bound for a kernel that the claim says is infinite. The program
does not prove infinity and does not test Cobham's theorem.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

MULTIPLIERS = (3, 5, 7, 9, 15, 21)


def step(x: int, p: int, c: int) -> int:
    """Apply the shortcut map with multiplier p and offset c."""
    return x // 2 if x % 2 == 0 else (p * x + c) // 2


def path(x: int, a: int, p: int, c: int) -> tuple[int, int]:
    """Return the endpoint after a steps and the number of odd inputs."""
    odd = 0
    for _ in range(a):
        odd += x % 2
        x = step(x, p, c)
    return (x, odd)


def check_sections(chk: Checker, depth: int) -> None:
    """Check the affine form of every binary section through the depth."""
    for p in MULTIPLIERS:
        for c in (1, -1):
            bounded = True
            lifted = True
            for a in range(depth + 1):
                for s in range(2**a):
                    r, k = path(s, a, p, c)
                    bounded = bounded and 0 <= r < p**k
                    for n in (1, 2, 5, 12):
                        lifted = lifted and path(2**a * n + s, a, p, c) == (
                            p**k * n + r,
                            k,
                        )
            chk.check(
                f'p={p}, c={c:+d}: every offset r satisfies 0 <= r < p^k', bounded
            )
            chk.check(f'p={p}, c={c:+d}: T^a(2^a n+s) = p^k n + r', lifted)


def check_offset_control(chk: Checker) -> None:
    """Check the periodic invariant of offset 5 at multiplier 3."""
    # n modulo 10 fixes the parity of n and T(n) modulo 5
    invariant = all((n % 5 == 0) == (step(n, 3, 5) % 5 == 0) for n in range(10, 20))
    chk.check('offset 5: divisibility by 5 is invariant', invariant)
    sections = {
        tuple((3**e * n + r) % 5 == 0 for n in range(5))
        for e in range(6)
        for r in range(3**e)
    }
    chk.check('offset 5: the ternary sections are five functions', len(sections) == 5)
    r, k = path(1, 1, 3, 5)
    chk.check('offset 5: the bound r < p^k fails at a=1, s=1', r >= 3**k)


def basin(top: int, seeds: tuple[int, ...]) -> list[int]:
    """Label each start of 3x-1 through top by the seed whose cycle it enters."""
    label: dict[int, int] = {}
    for seed in seeds:
        x = seed
        while x not in label:
            label[x] = seed
            x = step(x, 3, -1)
    for n in range(1, top + 1):
        trail = []
        x = n
        while x not in label:
            trail.append(x)
            x = step(x, 3, -1)
        for y in trail:
            label[y] = label[x]
    return [0] + [label[n] for n in range(1, top + 1)]


def check_minus_control(chk: Checker, level: int, width: int) -> None:
    """Check that ternary sections of one basin of 3x-1 are pairwise different."""
    labels = basin(3**level * width, (1, 5, 17))
    chk.check(
        '3x-1: the cycles of 1, 5 and 17 are disjoint', set(labels[1:]) == {1, 5, 17}
    )
    f = [int(label == 5) for label in labels]
    invariant = all(f[2 * n] == f[n] for n in range(1, len(f) // 2))
    invariant = invariant and all(
        f[2 * n + 1] == f[3 * n + 1] for n in range((len(f) - 1) // 3)
    )
    chk.check('3x-1: the indicator of the basin of 5 is invariant', invariant)
    sections = {
        tuple(f[3**e * n + r] for n in range(width))
        for e in range(level + 1)
        for r in range(3**e)
    }
    total = (3 ** (level + 1) - 1) // 2
    chk.check(
        f'3x-1: the {total} ternary sections of level at most {level} differ',
        len(sections) == total,
        f'{len(sections)} different sections',
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check binary sections.').parse_args()
    chk = Checker()
    check_sections(chk, 7 if args.quick else 10)
    check_offset_control(chk)
    check_minus_control(chk, 4 if args.quick else 5, 1000)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
