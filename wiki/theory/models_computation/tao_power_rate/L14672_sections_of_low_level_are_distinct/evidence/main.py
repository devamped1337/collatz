"""Derive f(3n+1) = f(3n+2) from each equality of two sections of level <= 3.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence/main.py
Allow one minute. With --quick the 78 pairs of level <= 2 are treated in
a few seconds. Integer arithmetic only; nothing is read from disk.

A label (a, I) with 0 <= I < 3^a stands for the section n -> f(3^a n + I)
of a function f with f(Tx) = f(x), where T(2x) = x and T(2x+1) = 3x+2. For
two labels x ~ y means that the sections agree for all large n. The rules
of the proof page are

- hypothesis: the given pair is related;
- substitution: x ~ y gives xg ~ yg for g one of n -> 3n, 3n+1, 3n+2,
  2n, 2n+1;
- residues: xg ~ yg for every g of modulus 3, or for every g of modulus 2,
  gives x ~ y;
- ~ is an equivalence relation.

For each of the 780 pairs the search closes the hypothesis under the rules
on the labels through a fixed level. It stops when it relates the labels
(1,1) and (1,2), or the two labels of a pair that is already done. It then
writes out the finite derivation. A second routine checks every step of
the derivation. It shares only the list MAPS with the search. It stores a
label as the progression A n + s and finds the action of a substitution by
applying T to two members of the progression.
"""

from __future__ import annotations

from collections import deque

from tools import Checker, evidence_parser

Label = tuple[int, int]
Pair = tuple[Label, Label]

UNITS: Pair = ((1, 1), (1, 2))
MAPS = ((3, 0), (3, 1), (3, 2), (2, 0), (2, 1))
LEVELS = (4, 6, 7, 8, 9, 10)


def step(x: int) -> int:
    """Apply the shortcut map."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def act(label: Label, g: int) -> Label:
    """Return the label of the section after the substitution MAPS[g]."""
    a, i = label
    m, r = MAPS[g]
    j = i + r * 3**a
    if m == 3:
        return (a + 1, j)
    return (a, j // 2) if j % 2 == 0 else (a + 1, (3 * j + 1) // 2)


def check_action(chk: Checker) -> None:
    """Compare the action on labels with the shortcut map on integers."""
    ok = True
    for a in range(6):
        for i in range(3**a):
            for g, (m, r) in enumerate(MAPS):
                b, k = act((a, i), g)
                ok = ok and 0 <= k < 3**b
                for n in range(24):
                    x = 3**a * (m * n + r) + i
                    ok = ok and 3**b * n + k == (x if m == 3 else step(x))
    chk.check('the action agrees with T on integers, levels <= 5, 0 <= n < 24', ok)


class Closure:
    """Closure of one hypothesis under the rules, on labels through a level."""

    def __init__(self, level: int) -> None:
        """Number the labels and tabulate the action below the level cap."""
        self.labels = [(a, i) for a in range(level + 1) for i in range(3**a)]
        self.index = {label: x for x, label in enumerate(self.labels)}
        self.inner = len(self.labels) - 3**level
        self.kids = [
            [self.index.get(act(label, g), -1) for g in range(5)]
            for label in self.labels
        ]

    def find(self, x: int) -> int:
        """Return the representative of x."""
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def run(self, seed: Pair, goals: list[Pair]) -> Pair | None:
        """Close the hypothesis until a goal is related; return that goal."""
        find, kids = self.find, self.kids
        self.parent = list(range(len(self.labels)))
        # each merge is (x, y, reason, g); reason -1 is the hypothesis, -2 and
        # -3 the residues modulo 2 and 3, and k >= 0 the merge substituted into
        self.merges: list[tuple[int, int, int, int]] = []
        ends = [(goal, self.index[goal[0]], self.index[goal[1]]) for goal in goals]
        queue = deque([(self.index[seed[0]], self.index[seed[1]], -1, 0)])
        while True:
            while queue:
                x, y, reason, g = queue.popleft()
                p, q = find(x), find(y)
                if p == q:
                    continue
                self.parent[max(p, q)] = min(p, q)
                number = len(self.merges)
                self.merges.append((x, y, reason, g))
                for g, (u, v) in enumerate(zip(kids[x], kids[y], strict=True)):
                    if u >= 0 and v >= 0:
                        queue.append((u, v, number, g))
            for goal, x, y in ends:
                if find(x) == find(y):
                    return goal
            for m, part in ((3, slice(0, 3)), (2, slice(3, 5))):
                seen: dict[tuple[int, ...], int] = {}
                for x in range(self.inner):
                    y = seen.setdefault(tuple(map(find, kids[x][part])), x)
                    if find(x) != find(y):
                        queue.append((y, x, -m, 0))
            if not queue:
                return None

    def derivation(self, goal: Pair) -> list[tuple]:
        """Write out the merges that the goal needs, in order.

        The merges form a forest. A path in it between two related labels
        uses only merges made before the labels became related.
        """
        edges: dict[int, list[tuple[int, int]]] = {}
        for number, (x, y, _, _) in enumerate(self.merges):
            edges.setdefault(x, []).append((y, number))
            edges.setdefault(y, []).append((x, number))
        up: dict[int, tuple[int, int, int]] = {}
        for root in edges:
            if root in up:
                continue
            up[root] = (root, -1, 0)
            stack = [root]
            while stack:
                x = stack.pop()
                for y, number in edges[x]:
                    if y not in up:
                        up[y] = (x, number, up[x][2] + 1)
                        stack.append(y)

        def path(x: int, y: int) -> list[int]:
            head, tail = [], []
            while x != y:
                if up[x][2] >= up[y][2]:
                    x, number, _ = up[x]
                    head.append(number)
                else:
                    y, number, _ = up[y]
                    tail.append(number)
            return head + tail[::-1]

        last = path(self.index[goal[0]], self.index[goal[1]])
        needed = set(last)
        steps: list[tuple] = []
        for number in range(len(self.merges) - 1, -1, -1):
            if number not in needed:
                continue
            x, y, reason, g = self.merges[number]
            chains = []
            if reason >= 0:
                needed.add(reason)
            elif reason < -1:
                for h in range(3) if reason == -3 else range(3, 5):
                    chains.append(path(self.kids[x][h], self.kids[y][h]))
                    needed.update(chains[-1])
            steps.append((number, self.labels[x], self.labels[y], reason, g, chains))
        return [*steps[::-1], (len(self.merges), *goal, 'end', 0, [last])]


def after(line: tuple[int, int], m: int, r: int) -> tuple[int, int]:
    """Substitute m n + r into the progression and apply T while it is even."""
    slope, offset = line[0] * m, line[0] * r + line[1]
    while slope % 2 == 0:
        first = step(offset)
        slope, offset = step(slope + offset) - first, first
    return slope, offset


def verify(seed: Pair, steps: list[tuple], goal: Pair) -> bool:
    """Check a derivation of the goal from the seed step by step."""

    def line(label: Label) -> tuple[int, int]:
        return (3 ** label[0], label[1])

    def linked(chain: list[int], x: tuple[int, int], y: tuple[int, int]) -> bool:
        for number in chain:
            if number not in done:
                return False
            u, v = done[number]
            if x not in (u, v):
                return False
            x = v if x == u else u
        return x == y

    done: dict[int, tuple[tuple[int, int], tuple[int, int]]] = {}
    for number, first, second, reason, g, chains in steps:
        x, y = line(first), line(second)
        if reason == 'end':
            return {first, second} == set(goal) and linked(chains[0], x, y)
        if reason == -1:
            good = {first, second} == set(seed)
        elif reason >= 0:
            good = reason in done and (x, y) == tuple(
                after(z, *MAPS[g]) for z in done[reason]
            )
        else:
            m = -reason
            good = len(chains) == m and all(
                linked(chains[r], after(x, m, r), after(y, m, r)) for r in range(m)
            )
        if not good:
            return False
        done[number] = (x, y)
    return False


def check_pairs(chk: Checker, top: int) -> None:
    """Derive the units from every pair of distinct labels through a level."""
    labels = [(a, i) for a in range(top + 1) for i in range(3**a)]
    left = [(x, y) for i, x in enumerate(labels) for y in labels[i + 1 :]]
    total = len(left)
    # a pair whose derivation ends at an earlier pair comes after it in this list
    known: list[Pair] = [UNITS]
    checked = 1 if UNITS in left else 0
    left = [pair for pair in left if pair != UNITS]
    size = longest = 0
    sound = True
    sample: tuple[Pair, list[tuple], Pair] | None = None
    for level in LEVELS:
        if not left:
            break
        closure = Closure(level)
        rest = []
        for seed in left:
            goal = closure.run(seed, known)
            if goal is None:
                rest.append(seed)
                continue
            steps = closure.derivation(goal)
            if not verify(seed, steps, goal):
                sound = False
                continue
            if sample is None and len(steps) > 40:
                sample = (seed, steps, goal)
            known.append(seed)
            checked += 1
            size += len(steps) - 1
            longest = max(longest, len(steps) - 1)
        print(f'  closure level {level}: {len(left) - len(rest)} pairs done')
        left = rest
    print(f'  {size} steps in all, at most {longest} for one pair')
    chk.check('every derivation passes the step-by-step check', sound)
    chk.check(
        f'all {total} pairs of level <= {top} force f(3n+1) = f(3n+2)',
        checked == total == len(labels) * (len(labels) - 1) // 2 and not left,
    )
    check_rejection(chk, *sample) if sample else chk.check('a sample exists', False)


def check_rejection(chk: Checker, seed: Pair, steps: list[tuple], goal: Pair) -> None:
    """Alter one label at each step in turn; the check must then fail."""
    rejected = 0
    for place, (number, first, second, *rest) in enumerate(steps):
        a, i = second
        wrong = (a, (i + 1) % 3**a) if a else (1, 0)
        altered = [*steps]
        altered[place] = (number, first, wrong, *rest)
        rejected += not verify(seed, altered, goal)
    chk.check(
        f'the check rejects each of {len(steps)} altered copies of a derivation',
        rejected == len(steps),
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the 780 derivations.').parse_args()
    chk = Checker()
    check_action(chk)
    check_pairs(chk, 2 if args.quick else 3)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
