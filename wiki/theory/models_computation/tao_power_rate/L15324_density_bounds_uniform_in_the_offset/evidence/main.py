"""Test the finite identities behind the bounds that are uniform in the offset.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/evidence/main.py
It takes a few seconds with exact integer arithmetic and needs no data
files. Use --quick for fewer offsets and smaller ranges. The checks cover
the transfer of a record cell of T_q to a record cell of T and then to a
cell of positive starts, the transfer of the finite test on a class modulo
|q| at the level of the class, and the growth bound for starts that stay
above themselves. They do
not test the image bound, the residue estimate, the strip estimate or any
asymptotic count.
"""

from __future__ import annotations

from collections.abc import Iterator
from itertools import product

from tools import Checker, evidence_parser


OFFSETS = (5, -5, 7, -7, 11, -13, 25, -35)
TILT = 32  # the record test uses a = 1/32
SAFE = 17  # a target above C_a + 1 = 16.3 at a = 1/32
FLOOR = 2  # stands for the least level L_0 of the image bound, which is not known


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def odd_counts(q: int, x: int, length: int) -> tuple[list[int], list[int]]:
    """Return the sites x_0, ..., x_length and the counts J_0, ..., J_length."""
    sites = [x]
    counts = [0]
    for _ in range(length):
        counts.append(counts[-1] + x % 2)
        x = step(q, x)
        sites.append(x)
    return sites, counts


def is_record(counts: list[int], t: int) -> bool:
    """Test D_t > D_i for all i < t with a = 1/TILT, in integers."""
    return all(
        2 ** ((TILT - 1) * (t - i)) > 3 ** (TILT * (counts[t] - counts[i])) for i in range(t)
    )


def backward(q: int, y: int, steps: int, odd: int) -> Iterator[int]:
    """Yield the integers x with T_q^steps x = y and odd odd sites on the way."""
    if steps == 0:
        yield y
        return
    if steps > odd:
        yield from backward(q, 2 * y, steps - 1, odd)
    if odd > 0 and (2 * y - q) % 3 == 0:
        yield from backward(q, (2 * y - q) // 3, steps - 1, odd - 1)


def cell(q: int, target: int, t: int, j: int) -> set[int]:
    """Return the record cell of the target at (t, j), over all integer starts."""
    found = set()
    for x in backward(q, target, t, j):
        sites, counts = odd_counts(q, x, t)
        if sites[t] != target or counts[t] != j:
            raise ValueError('backward step failed')
        if is_record(counts, t):
            found.add(x)
    return found


def check_cells(checker: Checker, quick: bool) -> None:
    """Test that each record cell of T_q is a record cell of T, then a positive one."""
    offsets = OFFSETS[:3] if quick else OFFSETS
    targets = range(1, 12) if quick else range(1, 30)
    depth = 9 if quick else 11
    transfer = True
    classes = True
    shift = True
    members = 0
    nonempty = 0
    for q, z, t in product(offsets, targets, range(depth + 1)):
        modulus = abs(q)
        for j in range(t + 1):
            mine = cell(q, z, t, j)
            # the one class modulo |q| that can hold the cell
            r = 2**t * z * pow(3**j, -1, modulus) % modulus
            classes &= all(x % modulus == r for x in mine)
            # integers c, h with q c = r + 2^t h, and the target of T
            c = r * pow(q, -1, 2**t) % 2**t
            h, rem = divmod(q * c - r, 2**t)
            target, rem_target = divmod(z + 3**j * h, q)
            if rem or rem_target:
                transfer = False
                continue
            theirs = cell(1, target, t, j)
            transfer &= mine == {q * big - 2**t * h for big in theirs}
            # a shift by a multiple of 2^t moves the cell of T to a positive target
            u = max(0, -((target - SAFE) // 3**j))
            moved = cell(1, target + 3**j * u, t, j)
            shift &= moved == {big + 2**t * u for big in theirs}
            shift &= all(big >= 1 for big in moved)
            members += len(mine)
            nonempty += bool(mine)
    checker.check('Each record cell lies in one class modulo |q|', classes)
    checker.check(
        f'Record cells of T_q are record cells of T ({nonempty} cells, {members} members)',
        transfer and members > 0,
    )
    checker.check('A shift makes the cell of T a cell of positive starts', shift)


def passes(q: int, x: int, k: int, level: int) -> bool:
    """Test R_i <= 2^(level/4) for all i <= k level, in integers."""
    _, counts = odd_counts(q, x, k * level)
    return all(2 ** (4 * i) <= 2**level * 3 ** (4 * counts[i]) for i in range(k * level + 1))


def class_level(level: int, modulus: int) -> int:
    """Return max(FLOOR, ceil(log2(ceil(2^level / modulus)))), the level of a class."""
    members = -(-(2**level) // modulus)
    return max(FLOOR, (members - 1).bit_length())


def check_finite_test(checker: Checker, quick: bool) -> None:
    """Test the transfer of the finite test, run at the level of the classes."""
    offsets = (5, -7) if quick else (5, -7, 11, -13, 25)
    levels = (6,) if quick else (6, 7, 8)
    k = 2
    ok = True
    sizes = True
    counted = 0
    for q, level, base in product(offsets, levels, (0, 1234, -5000)):
        modulus = abs(q)
        own = class_level(level, modulus)
        # the two bounds on the level of a class
        sizes &= -(-(2**level) // modulus) <= 2**own
        sizes &= 2**own * modulus <= 2 ** (FLOOR + 2 + level)
        date = k * own
        total = 0
        moved = 0
        for r in range(modulus):
            c = r * pow(q, -1, 2**date) % 2**date
            h = (q * c - r) // 2**date
            mine = [x for x in range(base + 1, base + 2**level + 1) if x % modulus == r]
            theirs = sorted((x + 2**date * h) // q for x in mine)
            ok &= all((x + 2**date * h) % q == 0 for x in mine)
            ok &= len(mine) <= -(-(2**level) // modulus)
            ok &= theirs == list(range(theirs[0], theirs[0] + len(theirs))) if theirs else True
            ok &= len(mine) <= 2**own
            ok &= all(
                passes(q, x, k, own) == passes(1, (x + 2**date * h) // q, k, own) for x in mine
            )
            total += sum(passes(q, x, k, own) for x in mine)
            moved += sum(passes(1, big, k, own) for big in theirs)
        ok &= total == moved
        counted += total
    checker.check('The level of a class satisfies its two bounds', sizes)
    checker.check(
        f'The finite test transfers class by class ({counted} passing starts)', ok and counted > 0
    )


def check_growth(checker: Checker, quick: bool) -> None:
    """Test R_i(y) <= (1 + |q|/(3y))^i while the orbit of y stays at or above y."""
    span = 300 if quick else 1500
    ok = True
    steps = 0
    for q in OFFSETS + (1, -1):
        for y in range(1, span + 1):
            sites, counts = odd_counts(q, y, 40)
            for i in range(41):
                if sites[i] < y:
                    break
                steps += 1
                ok &= 2**i * (3 * y) ** i <= 3 ** counts[i] * (3 * y + abs(q)) ** i
    checker.check(f'Growth bound above the start ({steps} steps)', ok and steps > 0)


def main() -> int:
    """Run the finite tests."""
    args = evidence_parser('Check the finite identities behind L15324.').parse_args()
    checker = Checker()
    check_cells(checker, args.quick)
    check_finite_test(checker, args.quick)
    check_growth(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
