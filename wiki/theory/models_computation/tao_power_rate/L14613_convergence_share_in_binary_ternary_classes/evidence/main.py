"""Check the transport into classes modulo 2^a 3^b and its counting steps.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence/main.py
Allow one minute; --quick takes a few seconds. Integer arithmetic only.

For a class R modulo Q = 2^a 3^b the proof builds, from every positive odd
w prime to three, a start x(w) in the class that reaches w. The program
builds x(w) for all classes with a <= 3, b <= 2 (a <= 2, b <= 1 with
--quick) and all such w up to 61 (31), follows the whole path, and checks
the class, the number of steps, the number of odd sites, the size bound
and injectivity. It also checks the order of 2 modulo powers of three, the
identities for 4v + 1, and the counting steps of the proof on the sets of
predecessors of five small targets.

No proper invariant set is known, so the bound for invariant sets has no
instance to test. The program does not test the constant of L14132.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map to a positive integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def follow(x: int, steps: int) -> tuple[int, int]:
    """Return the site after the given steps and the number of odd sites left."""
    odd = 0
    for _ in range(steps):
        odd += x % 2
        x = step(x)
    return (x, odd)


def class_data(a: int, b: int, r: int) -> tuple[int, int, int, int, int]:
    """Return u, s, e_0, M and G of the statement for the class r."""
    u, s = follow(r, a)
    e_0 = 1
    while 2**e_0 < 3 * u + 1:
        e_0 += 1
    period = 2 * 3 ** (s + b)
    return (u, s, e_0, period, r + 2 ** (a + e_0 + period))


def units(bound: int) -> list[int]:
    """List the odd integers up to the bound that are prime to three."""
    return [w for w in range(1, bound + 1, 2) if w % 3]


def check_transport(chk: Checker, max_a: int, max_b: int, bound: int) -> None:
    """Build x(w) for every class and target and follow its path."""
    integral = in_class = arrives = bounded = injective = unique = True
    classes = 0
    for a in range(max_a + 1):
        for b in range(max_b + 1):
            modulus = 2**a * 3**b
            for r in range(1, modulus + 1):
                classes += 1
                u, s, e_0, period, size = class_data(a, b, r)
                ternary = 3 ** (s + b + 1)
                starts = set()
                for w in units(bound):
                    exponents = [
                        e
                        for e in range(e_0, e_0 + period)
                        if (pow(2, e, ternary) * w - 3 * u - 1) % ternary == 0
                    ]
                    unique = unique and len(exponents) == 1
                    e = exponents[0]
                    z, rest = divmod(2**e * w - 1, 3)
                    h, rest_h = divmod(z - u, 3**s)
                    x = r + 2**a * h
                    integral = integral and rest == 0 and rest_h == 0 and h >= 0
                    in_class = in_class and x >= 1 and (x - r) % modulus == 0
                    arrives = arrives and follow(x, a + e) == (w, s + 1)
                    bounded = bounded and x <= size * w and e <= e_0 + period - 1
                    starts.add(x)
                injective = injective and len(starts) == len(units(bound))
    expected = (2 ** (max_a + 1) - 1) * (3 ** (max_b + 1) - 1) // 2
    chk.check(f'the range holds {expected} classes', classes == expected)
    chk.check('each target has exactly one exponent in the period', unique)
    chk.check('the constructed start is an integer past the residue', integral)
    chk.check('the constructed start lies in the class', in_class)
    chk.check('the path ends at the target with s + 1 odd sites', arrives)
    chk.check('the step and size bounds hold', bounded)
    chk.check('different targets have different starts', injective)


def check_order(chk: Checker) -> None:
    """Check the order of 2 modulo 3^k for k up to 8."""
    ok = True
    for k in range(1, 9):
        value, order = 2 % 3**k, 1
        while value != 1:
            value, order = 2 * value % 3**k, order + 1
        ok = ok and order == 2 * 3 ** (k - 1)
    chk.check('2 has order 2*3^(k-1) modulo 3^k for k through 8', ok)


def check_replacement(chk: Checker) -> None:
    """Check the replacement of an odd multiple of three by 4v + 1."""
    ok = True
    for v in range(1, 20000, 2):
        image = 4 * v + 1
        ok = ok and step(image) == 4 * step(v) and follow(image, 3)[0] == step(v)
        ok = ok and image % 2 == 1 and image <= 5 * v
        ok = ok and (v % 3 != 0 or image % 3 != 0)
    chk.check('4v + 1 joins the orbit of v and is prime to three if 3 | v', ok)


def predecessors(y: int, cutoff: int) -> list[bool]:
    """Mark the integers through the cutoff whose orbit visits y."""
    reaches = [False] * (cutoff + 1)
    for x in range(1, cutoff + 1):
        # stop at the target, at a smaller settled site, or when a site repeats
        site = x
        while site != y and (site >= x):
            site = step(site)
            if site == x:
                break
        reaches[x] = site == y or (site < x and reaches[site])
    return reaches


def check_counts(chk: Checker, log_cutoff: int) -> None:
    """Follow the counting steps on complete sets of predecessors."""
    cutoff = 2**log_cutoff
    distinct = transported = True
    for y in (2, 5, 7, 11, 17):
        reaches = predecessors(y, cutoff)
        members = [x for x in range(1, cutoff + 1) if reaches[x]]
        for j in range(1, log_cutoff + 1):
            block = [x for x in members if 2 ** (j - 1) < x <= 2**j]
            odd_parts = {x // (x & -x) for x in block}
            distinct = distinct and len(odd_parts) == len(block)
        for a, b in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1)):
            modulus = 2**a * 3**b
            for r in range(1, modulus + 1):
                size = class_data(a, b, r)[4]
                sources = sum(1 for w in units(cutoff // size) if reaches[w])
                images = sum(1 for x in members if (x - r) % modulus == 0)
                transported = transported and images >= sources
        first = min(members)
        print(f'  target {y}: {len(members)} predecessors, the least is {first}')
    chk.check('predecessors in a half interval have distinct odd parts', distinct)
    chk.check('each class holds the transported predecessors', transported)


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check the class transport.').parse_args()
    chk = Checker()
    if args.quick:
        check_transport(chk, 2, 1, 31)
    else:
        check_transport(chk, 3, 2, 61)
    check_order(chk)
    check_replacement(chk)
    check_counts(chk, 14 if args.quick else 20)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
