"""Check strict overlap in one octave and disjoint first-visit trees.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16217_maximal_fractions_of_visitors/evidence/main.py

Allow a few seconds. Times are finite and no density is estimated.
"""

from __future__ import annotations

from collections import Counter

from tools import Checker, collatz_t, evidence_parser, syracuse


def overlaps(start: int) -> bool:
    """Check every octave through the first 128 steps by exact tilted comparisons."""
    x = start
    least = x**16
    octaves: dict[int, list[int]] = {}
    for t in range(129):
        tilted = x**16 << t
        if t == 0 or tilted < least:
            least = tilted
            octaves.setdefault((x - 1).bit_length(), []).append(t)
        x = collatz_t(x)
    return all(times[-1] - times[0] < 16 for times in octaves.values())


def disjoint(target: int, *, odd: bool) -> bool:
    """On a path to the target, check the distinct first dates of all sites."""
    step = syracuse if odd else collatz_t
    tree = {target: 0}
    for x in range(1, 2049, 2 if odd else 1):
        path = []
        while x not in tree and x not in path:
            path.append(x)
            x = step(x)
        if x in tree:
            for site in reversed(path):
                tree[site] = tree[x] + 1
                x = site
    # Different sites on the cycle have distinct first dates. A branch
    # and the cycle can share a date, for example 4 and 1 visiting 2.
    cycle = set()
    x = target
    while x in tree and x not in cycle:
        cycle.add(x)
        x = step(x)
    if x != target:
        cycle.clear()
    if len({tree[v] for v in cycle}) != len(cycle):
        return False
    for x in tree:
        counts = Counter()
        while x in tree and x not in cycle:
            counts[tree[x]] += 1
            x = step(x)
        if any(c > 1 for c in counts.values()):
            return False
    return True


def main() -> int:
    """Compare paths to periodic, nonperiodic, odd, and even targets."""
    evidence_parser(__doc__ or 'Check path overlaps.', quick=False).parse_args()
    checker = Checker()
    checker.check('Strict octave overlap', all(overlaps(x) for x in range(1, 4097)))
    for z in (1, 2, 5, 7, 11, 16):
        checker.check(f'First shortcut dates to {z}', disjoint(z, odd=False))
        if z % 2:
            checker.check(f'First odd dates to {z}', disjoint(z, odd=True))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
