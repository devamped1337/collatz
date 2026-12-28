"""Check the stored derivations of the 121 terminal relations with b <= 4.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence/main.py
Allow one minute. With --quick only the first 20 derivations are checked.
Integer arithmetic only.

A label (a, I) with 0 <= I < 3^a stands for the section n -> f(3^a n + I)
of a function f with f(Tx) = f(x), where T(2x) = x and T(2x+1) = 3x+2. For
two labels x ~ y means that the sections agree for all large n. The
terminal relation (b, K) is (b, K) ~ (b+1, 3K+1), which says that
f(3w+1) = f(w) for all large w = K mod 3^b.

The file assets/derivations.xz holds one derivation for each of the 121
relations with 0 <= b <= 4 and 0 <= K < 3^b. Each starts from its relation
and ends at (1,1) ~ (1,2) or at a relation whose derivation came earlier.
The program replays it with the rules of the proof page. A substitution
step carries a relation x ~ y to xg ~ yg, where g is one of n -> 3n, 3n+1,
3n+2, 2n, 2n+1. A residue step adds x ~ y after a check that xg ~ yg is
already known for every g of modulus m, for m = 2 or 3. The known relations
are kept as a partition of the labels. How the file was found plays no part
in the check. As a control each derivation is run again from x ~ x in place
of its relation, and it must then fail.

The program also checks the action of the five maps on labels against T on
integers. For the 780 pairs of distinct labels with a <= 3 it finds a
shortest binary word on which the two sections coalesce, compares it with
the two orbits, and checks that the pair before the last letter is a
terminal relation, as clause (b) says.
"""

from __future__ import annotations

import lzma
from collections import deque
from dataclasses import dataclass
from pathlib import Path

from tools import Checker, evidence_parser

# a label (a, I) is stored as (3^a, I); its code is 3^a + I
Label = tuple[int, int]
Relation = tuple[int, int]

ASSET = Path(__file__).resolve().parent / 'assets' / 'derivations.xz'
MAPS = ((3, 0), (3, 1), (3, 2), (2, 0), (2, 1))
FINAL = 255


def step(x: int) -> int:
    """Apply the shortcut map."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def act(label: Label, g: int) -> Label:
    """Return the label of the section after the substitution MAPS[g]."""
    p, i = label
    m, r = MAPS[g]
    j = i + r * p
    if m == 3:
        return (3 * p, j)
    return (p, j // 2) if j % 2 == 0 else (3 * p, (3 * j + 1) // 2)


def decode(code: int) -> Label:
    """Return the label with the given code; refuse any other integer."""
    p = 1
    while 3 * p <= code:
        p *= 3
    if not p <= code < 2 * p:
        raise ValueError(f'{code} is not the code of a label')
    return (p, code - p)


def terminal(relation: Relation) -> tuple[Label, Label]:
    """Return the two labels of the terminal relation (b, K)."""
    b, k = relation
    return ((3**b, k), (3 ** (b + 1), 3 * k + 1))


class Partition:
    """The relations known so far, as a partition of label codes."""

    def __init__(self) -> None:
        """Start with every label in a class of its own."""
        self.parent: dict[int, int] = {}

    def find(self, label: Label) -> int:
        """Return the representative of a label."""
        parent = self.parent
        x = label[0] + label[1]
        while (up := parent.get(x, x)) != x:
            parent[x] = parent.get(up, up)
            x = up
        return x

    def grow(self, x: Label, y: Label, masks: memoryview, place: int) -> int:
        """Relate x and y and the substitutions that the masks ask for.

        Bit g of a mask asks for the substitution MAPS[g]. The masks are in
        preorder. Return the place after the last mask used.
        """
        stack = [(x, y)]
        while stack:
            x, y = stack.pop()
            self.parent[self.find(y)] = self.find(x)
            mask = masks[place]
            place += 1
            for g in (4, 3, 2, 1, 0):
                if mask >> g & 1:
                    stack.append((act(x, g), act(y, g)))
        return place


@dataclass(frozen=True)
class Record:
    """One stored derivation: its relation, its goal and its residue steps."""

    relation: Relation
    goal: Relation | None
    joins: tuple[tuple[int, int, int], ...]


def load() -> tuple[list[Record], memoryview]:
    """Read the records and the common stream of masks."""
    data = lzma.decompress(ASSET.read_bytes())
    count = data[0]
    heads = [data[1 + 8 * i : 9 + 8 * i] for i in range(count)]
    place = 1 + 8 * count
    records = []
    for head in heads:
        joins = []
        for _ in range(int.from_bytes(head[4:], 'big')):
            row = data[place : place + 7]
            joins.append(
                (
                    row[0],
                    int.from_bytes(row[1:4], 'big'),
                    int.from_bytes(row[4:], 'big'),
                )
            )
            place += 7
        goal = None if head[2] == FINAL else (head[2], head[3])
        records.append(Record((head[0], head[1]), goal, tuple(joins)))
    return records, memoryview(data)[place:]


def replay(
    record: Record, masks: memoryview, place: int, *, control: bool = False
) -> tuple[bool, int]:
    """Replay one derivation; return its validity and the next mask place.

    A control run starts from x ~ x in place of the terminal relation x ~ y.
    """
    known = Partition()
    x, y = terminal(record.relation)
    place = known.grow(x, x if control else y, masks, place)
    for m, first, second in record.joins:
        if m not in (2, 3):
            return False, place
        x, y = decode(first), decode(second)
        for g in range(3) if m == 3 else range(3, 5):
            if known.find(act(x, g)) != known.find(act(y, g)):
                return False, place
        place = known.grow(x, y, masks, place)
    ends = terminal(record.goal) if record.goal else ((3, 1), (3, 2))
    return known.find(ends[0]) == known.find(ends[1]), place


def check_action(chk: Checker) -> None:
    """Compare the action on labels with the shortcut map on integers."""
    ok = True
    for a in range(6):
        for i in range(3**a):
            for g, (m, r) in enumerate(MAPS):
                p, k = act((3**a, i), g)
                ok = ok and 0 <= k < p and decode(p + k) == (p, k)
                for n in range(24):
                    x = 3**a * (m * n + r) + i
                    ok = ok and p * n + k == (x if m == 3 else step(x))
    chk.check('the action agrees with T on integers, a <= 5, 0 <= n < 24', ok)


def check_derivations(chk: Checker, quick: bool) -> None:
    """Replay the stored derivations in order."""
    records, masks = load()
    done: set[Relation] = set()
    sound = ordered = True
    refused = place = 0
    used = records[:20] if quick else records
    for record in used:
        ordered = ordered and (record.goal is None or record.goal in done)
        refused += not replay(record, masks, place, control=True)[0]
        valid, place = replay(record, masks, place)
        sound = sound and valid
        done.add(record.relation)
    joins = sum(len(record.joins) for record in used)
    print(f'  {len(used)} derivations, {place} relations, {joins} by residues')
    chk.check('every residue step and every conclusion holds', sound)
    chk.check('every goal is f(3n+1) = f(3n+2) or an earlier relation', ordered)
    if not quick:
        chk.check(
            'the derivations cover the 121 relations with b <= 4 once each',
            len(records) == 121
            and done == {(b, k) for b in range(5) for k in range(3**b)},
        )
        chk.check('the file holds nothing else', place == len(masks))
    chk.check(
        'no derivation passes when its hypothesis is replaced by x ~ x',
        refused == len(used),
    )


def orbit(x: int, m: int) -> tuple[int, int]:
    """Return T^m x and the odd count of the first m steps."""
    odd = 0
    for _ in range(m):
        odd += x % 2
        x = step(x)
    return x, odd


def check_reduction(chk: Checker) -> None:
    """Find a shortest coalescing word for each pair of labels, a <= 3."""
    labels = [(3**a, i) for a in range(4) for i in range(3**a)]
    pairs = [(x, y) for i, x in enumerate(labels) for y in labels[i + 1 :]]
    ends = orbits = True
    longest = 0
    for x, y in pairs:
        queue = deque([(x, y, 0, 0)])
        while True:
            u, v, m, start = queue.popleft()
            images = [(act(u, g), act(v, g)) for g in (3, 4)]
            merged = [r for r, (p, q) in enumerate(images) if p == q]
            if merged:
                break
            queue.extend((*images[r], m + 1, start + r * 2**m) for r in (0, 1))
        low, high = sorted((u, v))
        ends = ends and high == (3 * low[0], 3 * low[1] + 1)
        # the word is the start modulo 2^(m+1); compare the two actual orbits
        start += merged[0] * 2**m
        final = act(u, 3 + merged[0])
        for p, i in (x, y):
            site, odd = orbit(p * start + i, m + 1)
            orbits = orbits and (p * 3**odd, site) == final
        longest = max(longest, m + 1)
    print(f'  {len(pairs)} pairs, coalescing words of length at most {longest}')
    chk.check('the pair before coalescence is always a terminal relation', ends)
    chk.check('the coalescing words agree with the two orbits', orbits)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the 121 derivations.').parse_args()
    chk = Checker()
    check_action(chk)
    check_derivations(chk, args.quick)
    check_reduction(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
