"""Check the short lists and the dense block bound used for fixed centers.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15851_disagreements_at_two_fixed_centers/evidence/main.py
Use --quick for L through two and blocks of length four. Full mode uses
L through three and block lengths four through ten. Both take a few
seconds or less with integer arithmetic, the standard library and tools.
No miss, infinite label, or asymptotic is tested.
"""

from tools import Checker, evidence_parser


def endpoint(x: int, t: int) -> tuple[int, int]:
    """Return the final site and odd count."""
    count = 0
    for _ in range(t):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def short_list(n: int, j: int, length: int, check: Checker) -> set[tuple[int, int]]:
    """Test all translated starts and recover each preliminary endpoint directly."""
    size = 1 << length
    rows = {(3**j * n, j)}
    visits = {}
    for s in range(1, size + 1):
        for t in range(length + 1):
            if endpoint(s, t)[0] == 1:
                visits[s] = t
                break
    for h in range(-length, length + 1):
        w = j + h
        for a in range(-size, size + 1):
            rows.add((3**w * n + a, w))
        for b in range(length + 1):
            x, r = endpoint(2**w * 3**b * n - 1, w)
            check.check(
                f'negative {n=} {j=} {h=} {b=}', x == 3 ** (w + b) * n - 1 and r == w,
            )
            rows.add((x, b + r))
            for s, t in visits.items():
                x, r = endpoint(4**w * 3**b * n + s, 2 * w)
                k = w + endpoint(s, t)[1] - t // 2
                y = 1 if t % 2 == 0 else 2
                check.check(
                    f'positive {n=} {j=} {h=} {b=} {s=}',
                    r == k and x == 3 ** (b + k) * n + y,
                )
                rows.add((x, b + r))
    return rows


def family(n: int, j: int, length: int, bits: int, check: Checker) -> bool:
    """Transfer full class agreement from a residue to the integer family."""
    size = 1 << length
    v = 3 ** (j - 2 * length) * n - size
    z = (v - 1) % (1 << bits) + 1
    quotient = (v - z) >> bits
    whole = set()
    direct = set()
    reduced = set()
    for e in range(5 * length + 1):
        for c in range(-size, size + 1):
            x = 3 ** (j - 2 * length + e) * n + c
            whole.add((x, j - 2 * length + e))
            y, r = endpoint(x, bits)
            offset = 3**e * size + c
            w, t = endpoint(3**e * z + offset, bits)
            check.check(
                f'residue {n=} {j=} {length=} {bits=} {e=} {c=}',
                offset >= 0 and t == r and w + 3 ** (e + t) * quotient == y,
            )
            direct.add((y, e + r))
            reduced.add((w, e + t))
    rows = short_list(n, j, length, check)
    check.check(f'coverage {n=} {j=} {length=}', rows <= whole)
    check.check(
        f'agreement {n=} {j=} {length=} {bits=}', len(direct) == len(reduced),
    )
    return len(direct) == 1


def blocks(length: int, check: Checker) -> None:
    """Bound the largest full-block count after the worst allowed omissions."""
    h = length**3
    for total in range(6 * length, h + 1):
        skip = total // 2
        count, remainder = divmod(h - skip, length)
        remaining = total - skip - remainder
        # Pack the omissions first, then spread equally over full blocks.
        minimum_max = (remaining + count - 1) // count
        first_midpoint = skip + (length + 1) // 2
        check.check(
            f'block selection {h=} {total=}',
            3 * h * minimum_max >= total * length and 2 * first_midpoint >= total,
        )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last = 2 if args.quick else 3
    limit = 4 if args.quick else 10
    print('Short lists through L =', last, 'and block lengths 4 through', limit)
    results = [
        family(n, 5 * length + offset, length, bits, check)
        for length in range(1, last + 1)
        for n in (1, 5, 5161)
        for offset in (4, 13)
        for bits in (6, 256)
    ]
    print('Full translated families agreeing', sum(results), 'of', len(results))
    expected = 24 if args.quick else 36
    check.check('both outcomes', sum(results) == 1 and len(results) == expected)
    witness = set()
    for e in range(6):
        for c in range(-2, 3):
            x, r = endpoint(3 ** (7 + e) * 5161 + c, 128)
            witness.add((x, e + r))
    check.check('agreement at 128', witness == {(263, 71)})
    for length in range(4, limit + 1):
        blocks(length, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
