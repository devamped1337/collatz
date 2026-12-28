"""Compare literal lift endpoints with adjusted counts and run windows.

Only the standard library and repository evidence helpers are needed.
From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15662_offsets_meeting_a_fixed_ray/evidence/main.py
The full run uses dates 6 and 9, and --quick uses date 6. Both take a few
seconds or less. All tests are finite and exact. No convergence is tested.
"""

from functools import cache

from tools import Checker, evidence_parser


@cache
def endpoint(x: int, steps: int) -> tuple[int, int]:
    """Compute the literal site and the number of odd departures."""
    count = 0
    for _ in range(steps):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def visitor(s: int, bound: int) -> tuple[int, int] | None:
    """Recover the exponent shift and the final cycle site from the first hit."""
    for t in range(bound + 1):
        x, count = endpoint(s, t)
        if x == 1:
            return count - t // 2, 1 + t % 2
    return None


def family(
    n: int, j: int, s: int, b: int, p: int, q: int, r: int
) -> tuple[bool, bool, bool]:
    """Test the reduction and compare with extending the unlifted run."""
    hit = visitor(s, 2 * (j - p))
    if hit is None:
        return False, False, False
    h, z = hit
    sites = set()
    pairs = set()
    shifts = set()
    for t in range(-p, q + 1):
        m = j + t
        if endpoint(s, 2 * m) != (z, m + h):
            return False, False, False
        for c in range(r + 1):
            e = m + c
            lifted, _ = endpoint(4**m * 3**c * n + s, 2 * m + b)
            y, k = endpoint(3 ** (e + h) * n + z, b)
            if y != lifted:
                return False, False, False
            x, count = endpoint(3**e * n, b)
            sites.update([x, lifted])
            pairs.update([(x, e + count), (y, e + h + k)])
            shifts.update([e, e + h])
    left = j - p - max(0, -h)
    right = j + q + r + max(0, h)
    window = set()
    for e in range(left, right + 1):
        x, count = endpoint(3**e * n, b)
        window.add((x, e + count))
    valid = (
        len(sites) == len(pairs)
        and (min(shifts), max(shifts)) == (left, right)
        and (len(pairs | window) == 1) == (len(sites) == 1 and len(window) == 1)
    )
    return valid, len(sites) == 1, len(window) == 1


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    dates = [6] if args.quick else [6, 9]
    print('Observation dates', dates)
    tests = [
        family(n, j, s, b, p, q, r)
        for n in (1, 7)
        for b in dates
        for j in range(b * b, b * b + 12)
        for s in (*range(1, 22), 31, 47)
        for p, q, r in [(0, 0, 0), (2, 1, 1)]
    ]
    check.check(
        'first hit, endpoint, class and union identities', all(ok for ok, _, _ in tests)
    )
    successes = sum(same for _, same, _ in tests)
    differences = sum(same != window for _, same, window in tests)
    check.check(
        'literal successes and failures',
        successes == (3 if args.quick else 15),
        str(successes),
    )
    check.check(
        'run comparison need not be exact at finite dates',
        differences == (156 if args.quick else 316),
        str(differences),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
