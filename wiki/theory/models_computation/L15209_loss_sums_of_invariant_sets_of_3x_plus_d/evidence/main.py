"""Check the finite steps behind the loss sums of invariant sets of 3x + d.

The run command is in evidence/_index.md. Allow half a minute; --quick
takes a few seconds. All checks use Python integers and fractions.

Checks:

- merging: for nine odd d the residue classes mod 2^t on which n and
  n + |d| have the same t-th iterate and equal odd counts are counted
  exactly; the counts do not depend on d, the classes persist, and at
  distance 1 there are none for d = 5, 7, 23;
- integers: on those classes every start n >= 2^t |d| has positive
  iterates through t, and n and n + |d| carry the same basin label; other
  pairs carry different labels exactly when a type holds two known cycles;
- residue sets: for small |d| the sets of residues that give an invariant
  set are those stable under 2 and 3, and these have no loss at either
  step; the multiples of d fail to be invariant for d = 3, 9;
- multiples: g_d(|d| m) = |d| g_s(m) for the sign s of d, with the losses of
  a set of multiples of |d| at step +-|d| read off from step +-1;
- chains: for d prime to 6 the odd multiples u of 3 with 3u < -d exist
  exactly for d <= -11, each chain u 2^k is invariant, every start outside
  the chains reaches a member prime to 6, the loss sums of the chain of 3
  are exact, and sets that agree with a union of types off the chains are
  invariant with every loss in a stated finite place;
- 3x - 1: the three cycles, the invariance of the basins, the step to a
  member prime to 3, and the predecessors of fixed targets;
- block sums: for each basin of 3x - 1 the sums of 1/n over the losses in
  [2^h, 2^(h+1)), at step 1 and at step -1, by integer bounds.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

# residue classes mod 2^t on which n and n + |d| have merged by time t
MERGED = {6: 18, 10: 351, 14: 6130, 16: 25241}
# least cycle elements of the maps whose starts are labeled
BASINS: dict[int, tuple[int, ...]] = {
    -1: (1, 5, 17),
    5: (1, 5, 19, 23, 187, 347),
    7: (5, 7),
    23: (5, 7, 23, 41),
}


def step(x: int, d: int) -> int:
    """Return g_d(x)."""
    return x // 2 if x % 2 == 0 else (3 * x + d) // 2


def merged_classes(d: int, gap: int, t: int) -> list[bool]:
    """Tell for each residue r mod 2^t if r and r + gap have merged by time t."""
    out = []
    for r in range(2**t):
        x, y, odd = r, r + gap, 0
        for _ in range(t):
            odd += x % 2 - y % 2
            x, y = step(x, d), step(y, d)
        out.append(x == y and odd == 0)
    return out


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
            x = step(x, d)
        for y in path:
            if y <= limit:
                labels[y] = found
    return labels


def check_merging(chk: Checker, times: tuple[int, ...]) -> None:
    """Count the merged classes and check that they persist."""
    for d in (1, -1, 3, 5, -5, 7, 9, 23, -25):
        gap = abs(d)
        kept = [merged_classes(d, gap, t) for t in times]
        counts = [sum(row) for row in kept]
        chk.check(
            f'd = {d}: merged classes at distance {gap}',
            counts == [MERGED[t] for t in times],
            f'{counts}',
        )
        nested = all(
            late[r]
            for t, early, late in zip(times, kept, kept[1:], strict=False)
            for r in range(len(late))
            if early[r % 2**t]
        )
        chk.check(f'd = {d}: merged classes stay merged', nested)
    for d in (5, 7, 23):
        none = not any(merged_classes(d, 1, times[1]))
        chk.check(f'd = {d}: no class has merged at distance 1', none)


def check_integers(chk: Checker, multiple: int) -> None:
    """Follow integers in merged classes and compare their basin labels."""
    t = 10
    for d, cycles in BASINS.items():
        gap = abs(d)
        merged = merged_classes(d, gap, t)
        low = 2**t * gap
        top = low + multiple * 2**t
        labels = basin_labels(d, top + gap)
        chk.check(
            f'd = {d}: the cycles found are {cycles}',
            tuple(sorted(set(labels[1:]))) == cycles,
        )
        positive = True
        same_end = True
        same_label = True
        for n in range(low, top):
            if not merged[n % 2**t]:
                continue
            x, y = n, n + gap
            for i in range(1, t + 1):
                x, y = step(x, d), step(y, d)
                positive = positive and min(x, y) >= 2 ** (t - i) * gap
            same_end = same_end and x == y
            same_label = same_label and labels[n] == labels[n + gap]
        chk.check(f'd = {d}: iterates i <= {t} are at least 2^({t}-i)|d|', positive)
        chk.check(f'd = {d}: merged starts have one endpoint', same_end)
        chk.check(f'd = {d}: merged starts lie in one basin', same_label)
        # other pairs are split when some residue type holds two cycles
        split = any(labels[n] != labels[n + gap] for n in range(low, top))
        chk.check(
            f'd = {d}: pairs are split iff a type holds two cycles',
            split == (len(cycles) > len(orbits(gap))),
        )


def is_invariant(residues: set[int], d: int) -> bool:
    """Test the invariance of the integers with these residues mod |d|."""
    q = abs(d)
    # g_d(x) mod |d| depends on x mod 2|d|, and g_d(x) >= 1 on this range
    return all(
        (x % q in residues) == (step(x, d) % q in residues) for x in range(q, 3 * q)
    )


def orbits(q: int) -> list[set[int]]:
    """Return the orbits of multiplication by 2 and 3 on Z/q."""
    left = set(range(q))
    out = []
    while left:
        orbit = {left.pop()}
        while True:
            grown = orbit | {k * r % q for r in orbit for k in (2, 3)}
            if grown == orbit:
                break
            orbit = grown
        left -= orbit
        out.append(orbit)
    return out


def check_residue_sets(chk: Checker, small: tuple[int, ...]) -> None:
    """Compare invariance with stability, and look for losses."""
    for d in small:
        q = abs(d)
        agree = True
        lossless = True
        found = 0
        for mask in range(2**q):
            chosen = {r for r in range(q) if mask >> r & 1}
            stable = all({k * r % q for r in chosen} == chosen for k in (2, 3))
            agree = agree and is_invariant(chosen, d) == stable
            if stable:
                found += 1
                lossless = lossless and all(
                    (2 * n + t) % q in chosen for n in chosen for t in (d, -d)
                )
        chk.check(f'd = {d}: invariant residue sets are the stable ones', agree)
        chk.check(f'd = {d}: stable residue sets have no loss', lossless)
        chk.check(f'd = {d}: their number is 2^types', found == 2 ** len(orbits(q)))
    for d, types in ((23, 3), (25, 3), (35, 4), (-23, 3)):
        rows = orbits(abs(d))
        chk.check(
            f'd = {d}: {types} residue types, each an invariant set',
            len(rows) == types and all(is_invariant(row, d) for row in rows),
        )
    chk.check(
        'the multiples of d are invariant for d prime to 3 and not for d = 3, 9',
        all(is_invariant({0}, d) for d in (5, -5, 7, 11, 23, 25, 35))
        and not any(is_invariant({0}, d) for d in (3, 9)),
    )


def check_multiples(chk: Checker, top: int) -> None:
    """Check the scaling by |d| and the losses of sets of multiples."""
    chk.check(
        'g_d(|d| m) = |d| g_s(m) with s the sign of d',
        all(
            step(abs(d) * m, d) == abs(d) * step(m, 1 if d > 0 else -1)
            for d in (5, 7, 11, 23, -5, -7, -23)
            for m in range(1, 2000)
        ),
    )
    labels = basin_labels(-1, 2 * top + 1)
    for q in (5, 7):
        for c in BASINS[-1]:
            scaled = {q * m for m in range(1, 2 * top + 2) if labels[m] == c}
            ok = True
            for s in (1, -1):
                direct = sum(
                    (
                        Fraction(1, n)
                        for n in range(1, q * top + 1)
                        if n in scaled and 2 * n + s * q not in scaled
                    ),
                    Fraction(0),
                )
                base = sum(
                    (
                        Fraction(1, m)
                        for m in range(1, top + 1)
                        if labels[m] == c and labels[2 * m + s] != c
                    ),
                    Fraction(0),
                )
                ok = ok and direct * q == base and base > 0
            chk.check(f'losses of {q} times the 3x-1 basin of {c}', ok)


def chain_bases(d: int) -> list[int]:
    """Return the odd multiples u of 3 with 3u < -d."""
    return [u for u in range(3, max(3, -d), 6) if 3 * u < -d]


def chain_set(d: int, top: int) -> set[int]:
    """Return the members of the chains u 2^k of g_d up to top."""
    out = set()
    for u in chain_bases(d):
        x = u
        while x <= top:
            out.add(x)
            x *= 2
    return out


def check_chains(chk: Checker, top: int, depth: int) -> None:
    """Check the exceptional chains of clause (c)."""
    family = [d for d in range(-61, 62, 2) if d % 3]
    chk.check(
        'chains exist exactly for d <= -11',
        all(bool(chain_bases(d)) == (d <= -11) for d in family)
        and all(3 in chain_bases(d) for d in family if d <= -11),
    )
    for d in family:
        if d > 0:
            continue
        chains = chain_set(d, 4 * top)
        inside = all(
            (x in chains) == (step(x, d) in chains)
            for x in range(1, top)
            if step(x, d) >= 1
        )
        each = all(
            (x in one) == (step(x, d) in one)
            for u in chain_bases(d)
            for one in [{u * 2**k for k in range(3 * top.bit_length())}]
            for x in range(1, top)
            if step(x, d) >= 1
        )
        reach = True
        for x in range(1, top):
            if x in chains:
                continue
            u = x
            while u % 2 == 0:
                u //= 2
            if u % 3:
                continue
            z = step(u, d)
            reach = reach and z >= 1
            while reach and z % 2 == 0:
                z //= 2
            reach = reach and z % 3 != 0
        chk.check(
            f'd = {d}: the chains are invariant, each and together', inside and each
        )
        chk.check(f'd = {d}: starts off the chains reach a member prime to 6', reach)
    chk.check(
        'the chain of 3 is not invariant for d = -1, -5, -7',
        all(step(3, d) >= 1 and step(3, d) % 3 != 0 for d in (-1, -5, -7)),
    )
    # the loss sums of the chain of 3 over its first depth members
    ok = True
    for d in (d for d in family if d <= -11):
        chain = [3 * 2**k for k in range(depth + 2)]
        members = set(chain)
        for t in (d, -d):
            part = sum(
                (
                    Fraction(1, n)
                    for n in chain[:depth]
                    if 2 * n + t >= 1 and 2 * n + t not in members
                ),
                Fraction(0),
            )
            # every member n with 2n + t >= 1 is a loss, so the full sum is
            # limit and the first depth members miss a tail of 2/(3 2^depth)
            first = min(k for k in range(depth) if 2 * chain[k] + t >= 1)
            limit = Fraction(2, 3 * 2**first)
            ok = ok and part == limit - Fraction(2, 3 * 2**depth)
            ok = ok and limit <= Fraction(2, 3)
            if d == -11:
                ok = ok and limit == (Fraction(2, 3) if t > 0 else Fraction(1, 3))
    chk.check(
        'loss sums of the chain of 3 are exact, at most 2/3, and 2/3, 1/3 '
        'at steps 11, -11 for d = -11',
        ok,
    )
    # sets that agree with a union of types off the chains
    for d in (-11, -13, -25, -29, -61):
        q = abs(d)
        chains = chain_set(d, 4 * top)
        bases = set(chain_bases(d))
        for name, kept in (('multiples', {0}), ('non-multiples', set(range(1, q)))):
            base = {x for x in range(1, 4 * top) if x % q in kept}
            for e in (base | chains, base - chains):
                inv = all(
                    (x in e) == (step(x, d) in e)
                    for x in range(1, top)
                    if step(x, d) >= 1
                )
                placed = all(
                    n in chains or 2 * n + t in bases
                    for t in (d, -d)
                    for n in range(1, top)
                    if n in e and 2 * n + t >= 1 and 2 * n + t not in e
                )
                how = 'with' if chains <= e else 'without'
                chk.check(
                    f'd = {d}: {name} of {q} {how} the chains are invariant, '
                    'and each loss is a chain member n or has 2n+t on a chain',
                    inv and placed,
                )


def check_minus_one(chk: Checker, limit: int) -> None:
    """Check the steps of clause (d) for 3x - 1."""
    cycles = {
        1: (1,),
        5: (5, 7, 10),
        17: (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34),
    }
    chk.check(
        '3x-1: the cycles of 1, 5 and 17',
        all(
            step(row[i], -1) == row[(i + 1) % len(row)]
            for row in cycles.values()
            for i in range(len(row))
        ),
    )
    labels = basin_labels(-1, 3 * limit)
    chk.check(
        f'3x-1: every start through {3 * limit} reaches one of them',
        set(labels[1:]) == set(cycles),
    )
    chk.check(
        '3x-1: the basins are invariant',
        all(labels[m] == labels[step(m, -1)] for m in range(1, limit + 1)),
    )
    chk.check(
        '3x-1: (3u-1)/2 is positive and prime to 3 for odd u',
        all(step(u, -1) >= 1 and step(u, -1) % 3 == 1 for u in range(1, limit, 2)),
    )
    targets = {a for a in range(1, 60) if a % 3}
    ok = True
    hits = 0
    for m in range(1, 5000):
        x = m
        seen: set[int] = set()
        while x not in seen:
            seen.add(x)
            x = step(x, -1)
        for a in seen & targets:
            hits += 1
            ok = ok and labels[a] == labels[m]
    chk.check('3x-1: predecessors of a target share its basin', ok and hits > 0)


def check_block_sums(chk: Checker, last: int) -> None:
    """Bound the block sums of losses of the 3x - 1 basins at both steps."""
    scale = 2**64
    labels = basin_labels(-1, 2 ** (last + 2))
    bounds = {
        1: (Fraction(1, 10), Fraction(13, 100)),
        -1: (Fraction(3, 50), Fraction(2, 25)),
    }
    for c in BASINS[-1]:
        for s, (least, most) in bounds.items():
            ok = True
            for h in range(12, last + 1):
                losses = [
                    n
                    for n in range(2**h, 2 ** (h + 1))
                    if labels[n] == c and labels[2 * n + s] != c
                ]
                # low <= scale * sum(1/n) <= low + len(losses)
                low = sum(scale // n for n in losses)
                ok = ok and least * scale < low
                ok = ok and low + len(losses) < most * scale
            chk.check(
                f'3x-1, basin of {c}, step {s}: block sums in ({least}, {most})', ok
            )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the loss sums.').parse_args()
    chk = Checker()
    check_merging(chk, (6, 10) if args.quick else (6, 10, 14, 16))
    check_integers(chk, 4 if args.quick else 40)
    check_residue_sets(chk, (5, -5, 7, -7) if args.quick else (5, -5, 7, -7, 11, 13))
    check_multiples(chk, 300 if args.quick else 1500)
    check_chains(chk, 3000 if args.quick else 30_000, 40)
    check_minus_one(chk, 20_000 if args.quick else 200_000)
    check_block_sums(chk, 13 if args.quick else 16)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
