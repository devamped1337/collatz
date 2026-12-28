"""Compare ternary word weights and the boundary cancellation of L16086.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16086_entropy_moments_of_mergers/evidence/main.py
Allow a few seconds in either mode. Integer coefficients only. Finite
path laws test the algebra and do not test the limiting densities.
"""

from __future__ import annotations

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser


def check_words(depth: int, check: Checker) -> int:
    """Compare direct affine images to inverse words split at the drift maximum."""
    total = 0
    for length in range(1, depth + 1):
        modulus = 3**length
        direct = [0] * modulus
        split = [0] * modulus
        # All masses are multiplied by 2**length.
        for word in product((0, 1), repeat=length):
            count = sum(word)
            offset = 0
            for i, bit in enumerate(word):
                if bit:
                    offset = 3 * offset + (1 << i)
            step = 3**count
            first = (offset * pow(2, -length, step)) % step
            for y in range(first, modulus, step):
                direct[y] += step

        # Read the final segment first, then the initial segment.
        for size in range(length + 1):
            for tail in product((0, 1), repeat=size):
                if any(
                    2 ** (15 * i) >= 3 ** (16 * sum(tail[:i]))
                    for i in range(1, size + 1)
                ):
                    continue
                for head in product((0, 1), repeat=length - size):
                    if any(
                        2 ** (15 * i) <= 3 ** (16 * sum(head[-i:]))
                        for i in range(1, len(head) + 1)
                    ):
                        continue
                    for y in range(modulus):
                        x = y
                        for bit in reversed(head + tail):
                            if bit:
                                if x % 3 != 2:
                                    break
                                x = (2 * x - 1) // 3
                            else:
                                x *= 2
                        else:
                            split[y] += 3 ** (sum(head) + sum(tail))
        check.check(f'density by split at length {length}', direct == split)
        check.check(f'word mass at length {length}', sum(split) == modulus << length)
        total += modulus
    return total


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1 if x % 2 else x) // 2


def check_flows(size: int, check: Checker) -> int:
    """Use coefficient vectors for a general function of the mass."""
    visitors = Counter()
    later = Counter()
    heads = Counter()
    for start in range(size, 2 * size):
        x = start
        path = []
        while x not in path:
            path.append(x)
            x = step(x)
        check.check(f'cycle at {start}', set(path[path.index(x) :]) == {1, 2})
        visitors.update(path)
        head = path[start % min(12, len(path))]
        heads[head] += 1
        later.update(set(path[path.index(head) :]) | {1, 2})

    for cutoff in range(3, size + 1):
        lhs = Counter()
        rhs = Counter({size: -size})
        for x, mass in visitors.items():
            y = step(x)
            if y < cutoff:
                lhs[mass] += mass
                lhs[visitors[y]] -= mass
            if y >= cutoff:
                rhs[later[x]] -= later[x]
                rhs[later[y]] += later[x]
            if x >= cutoff:
                rhs[later[x]] += heads[x]
            # The two independent boundary intervals.
            sign = int(x % 2 == 0 and cutoff <= x < 2 * cutoff) - int(
                x % 2 and 2 * cutoff - 1 <= 3 * x < 3 * cutoff
            )
            rhs[mass] += sign * mass
            rhs[later[x]] -= sign * later[x]
        check.check(f'boundary and later edges at cutoff {cutoff}', lhs == rhs)
    return size - 2


def main() -> int:
    """Check all selected trits and cutoffs."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, size = (5, 24) if args.quick else (7, 96)
    counts = check_words(depth, check), check_flows(size, check)
    check.check(
        'trit classes and cutoffs', counts == ((363, 22) if args.quick else (3279, 94))
    )
    print('Trit classes and cutoffs', counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
