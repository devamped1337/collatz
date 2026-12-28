"""Check the repair capacity and replay rounded escape prefixes for L16043.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/evidence/main.py
Both modes certify all descent classes below 2^22 and the 18-bit count.
The full run also tests a longer prefix and more truncations. Exact
integer arithmetic takes a few seconds. No density or limit is tested.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the ordinary shortcut."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def descent(check: Checker) -> None:
    """Split only those classes still awaiting a strict drop."""
    limit = 2**22
    # The 3 mod 4 class starts with two odd departures.
    pending = [(3, 4, step(step(3)), 9)]
    covered = 0
    while pending:
        x, stride, y, multiplier = pending.pop()
        if y < x:
            if multiplier >= stride:
                raise ValueError('invalid contracting slope')
            covered += (limit - 1 - x) // stride + 1
        elif x + stride >= limit:
            for _ in range(1000):
                y = step(y)
                if y < x:
                    break
            else:
                raise ValueError(f'missing drop from {x}')
            covered += 1
        else:
            for bit in (0, 1):
                z = y + bit * multiplier
                factor = multiplier * (3 if z % 2 else 1)
                pending.append((x + bit * stride, 2 * stride, step(z), factor))
    check.check('complete 3 mod 4 coverage', covered == limit // 4)


def capacity(check: Checker) -> None:
    """Count every allowed prefix using the actual representatives."""
    height = 2**22
    width = 3 * 2**18
    for h in range(1, 19):
        for k in range(h + 1):
            if 3**k <= 2**h and 20 * 3**k >= 19 * 2**h:
                raise ValueError((h, k))
        if 20 * 3**h >= height * 2**h:
            raise ValueError(h)

    survivors = 0
    for x in range(2**18):
        y = x
        slope = 1
        for h in range(1, 19):
            if y % 2:
                slope *= 3
            if slope <= 2**h:
                break
            y = step(y)
        else:
            survivors += 1
    check.check('all 18-bit prefixes', survivors == 7495)
    check.check(
        'fresh partner', 2 * survivors < width // 48 and 16 * width == 3 * height
    )
    for d in (3, 51):
        w = step(d)
        check.check(f'partner {d}', w % 8 == 5 and (3 * w + 1) % 8 == 0)


def prefix(check: Checker, length: int) -> None:
    """Test a finite unfiltered ray with polynomial exponent six."""
    m = 600
    base = 2**40

    def date(i: int) -> int:
        return ((3**i * m**6) // (m + i) ** 6).bit_length() - 1

    # Unrounded values are numerator / 2^date. The initial value is base.
    previous = 0
    numerator = base
    sites = []
    gaps = []
    for i in range(length + 1):
        h = date(i)
        a = date(i + 1) - h
        if a not in (1, 2):
            raise ValueError((i, a))
        x = numerator >> h
        for u in range(x, x - 72, -1):
            residue = (u << previous) % 9 == 1 if i else u % 3 == 2
            if residue and (3 * u + 1) % (2 << a) == 1 << a:
                break
        else:
            raise ValueError('rounding failed')
        sites.append(u)
        gaps.append(a)
        numerator = 3 * (numerator + (97 << h))
        previous = a

    swaps = {}
    tested = set()
    for i in range(length):
        u = sites[i]
        v = ((sites[i + 1] << gaps[i]) - 1) // 3
        if u % 3 == 0 or v % 3 or not 0 < v - u < 169 or v % 48 == 3:
            raise ValueError((u, v))
        for s in (u, v):
            if (3 * s + 1) % (2 << gaps[i]) != 1 << gaps[i]:
                raise ValueError('gap mismatch')
        swaps[u], swaps[v] = v, u
        tested.add((gaps[i], gaps[i + 1]))
    check.check('both gaps', tested == {(1, 2), (2, 1), (2, 2)})
    check.check('disjoint pairs', len(swaps) == 2 * length and sites[-1] not in swaps)
    x = sites[0]
    for i in range(length):
        x = step(swaps[x])
        if gaps[i] == 2:
            if x % 2:
                raise ValueError('expected even intermediate site')
            x = step(x)
        if x != sites[i + 1]:
            raise ValueError('wrong odd endpoint')
    check.check('terminal date', sum(gaps[:-1]) == date(length))

    # Choose actual safe truncations by replay, never assuming convergence.
    earlier = set()
    stops = []
    for j, u in enumerate(sites):
        x = u
        for _ in range(2000):
            if x in earlier:
                break
            if x == 1:
                stops.append(j)
                break
            x = step(x)
        earlier.add(u)
    check.check('successful seed and later safe stops', 0 in stops and len(stops) > 1)
    for j in stops[1:]:
        partial = {}
        for u in sites[:j]:
            v = swaps[u]
            partial[u], partial[v] = v, u
        x = sites[0]
        for _ in range(date(j) + 2000):
            if x == 1:
                break
            x = step(partial.get(x, x))
        if x != 1:
            raise ValueError(f'failed stop {j}')
    print(f'{length} pairs, {len(stops) - 1} successful positive truncations tested')


def main() -> int:
    """Run the two exhaustive checks and the finite orbit examples."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    descent(check)
    capacity(check)
    prefix(check, 32 if args.quick else 256)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
