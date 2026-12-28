"""Check oriented widths and ordinary words using complete periods.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/evidence/main.py
The default uses integer arithmetic on words through 12 bits, and
--quick uses at most nine. Both need only the standard library and
repository evidence helpers. Each takes about a second or less.
They do not check any asymptotic claim.
"""

from collections import Counter
from itertools import pairwise

from tools import Checker, evidence_parser


def advance(states, steps):
    """Compute the adjusted count and site directly from a common input."""
    for _ in range(steps):
        states = [
            (count + 1, (3 * x + 1) // 2) if x % 2 else (count, x // 2)
            for count, x in states
        ]
    return states


def widths(counts):
    """Count the thresholds leading to each proper upper set."""
    return Counter(
        tuple(i for i, count in enumerate(counts) if count > level)
        for level in range(min(counts), max(counts))
    )


def check_prefix(rows, prefix, early, late):
    """Integrate the ordered descents over all continuations of one prefix."""
    first = advance([(j, 3**j * prefix + c) for j, c in rows], early)
    distinct = sorted(set(first))
    order = [first.index(state) for state in distinct]
    original = widths([j for j, _ in first])
    size = 1 << (late - early)
    current = Counter()
    negative = 0
    reversals = 0
    for high in range(size):
        x = prefix + (high << early)
        last = advance([(j, 3**j * x + c) for j, c in rows], late)
        if any(last[i] != last[first.index(state)] for i, state in enumerate(first)):
            return False, reversals
        current.update(widths([j for j, _ in last]))
        descents = sum(max(last[a][0] - last[b][0], 0) for a, b in pairwise(order))
        negative += descents
        reversals += descents > 0
        failures = sum(last[a] != last[b] for a, b in pairwise(order))
        endpoints = last[order[0]] != last[order[-1]]
        if failures * (failures >= 2) > 2 * (failures - endpoints):
            return False, reversals
    error = sum(abs(current[d] - size * original[d]) for d in current.keys() | original.keys())
    return error <= 4 * negative, reversals


def ordinary(x, steps):
    """Apply the ordinary map through a prescribed date."""
    for _ in range(steps):
        x = 3 * x + 1 if x % 2 else x // 2
    return x


def check_stop(n, t):
    """Compare stopped shortcut completions with ordinary trajectories."""
    offsets = range(1, 9)
    rows = [(0, (n << 3) + i) for i in offsets]
    starts = advance(rows, 3)
    targets = [ordinary(x, 3 + t) for _, x in rows]
    for s in range(t + 1):
        if max(s + j for j, _ in starts) >= t - 2:
            break
        starts = advance(starts, 1)
    actual = [ordinary(x, t - s - j) for j, x in starts]
    return targets == actual


def main():
    """Check every prefix and all later words in the selected range."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    late = 9 if args.quick else 12
    rows = [(0, 1), (0, 4), (1, 0), (1, 11), (2, 7), (2, 14)]
    print('Terminal bit length', late)
    expected = [455, 428, 333] if args.quick else [3717, 3604, 3078]
    for early, target in zip([1, 3, 6], expected, strict=True):
        cases = [check_prefix(rows, p, early, late) for p in range(1 << early)]
        check.check(f'widths and failed edges at {early}', all(ok for ok, _ in cases))
        count = sum(value for _, value in cases)
        check.check(f'orders with a descent at {early}', count == target, str(count))
    check.check(
        'ordinary trajectory at the stopped shortcut clocks',
        all(check_stop(n, late - 1) for n in range(1 << late)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
