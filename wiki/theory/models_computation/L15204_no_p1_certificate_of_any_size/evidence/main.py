"""Check the finite steps of L15204 and refute small certificates exactly.

Run from the repository root with the repository Python environment. The
``--quick`` flag shortens the ranges and leaves out the automata with five
states.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Callable, Hashable, Iterable, Iterator
from itertools import product
from random import Random
from typing import NamedTuple

from tools import Checker, evidence_parser


class Machine(NamedTuple):
    """A complete automaton on zero-padded pairs, with start state 0.

    The column (x, y) of base-k digits has the index k x + y.
    """

    base: int
    table: tuple[tuple[int, ...], ...]
    accept: tuple[bool, ...]


class Affine(NamedTuple):
    """A map with d f(n) = alpha n + beta for n = residue modulo m."""

    modulus: int
    divisor: int
    branches: tuple[tuple[int, int, int], ...]

    def step(self, n: int) -> int:
        """Return f(n)."""
        for residue, alpha, beta in self.branches:
            if n % self.modulus == residue:
                return (alpha * n + beta) // self.divisor
        raise ValueError('no branch for this residue')


def shortcut(a: int, b: int) -> Affine:
    """Return the map n/2 on even n and (a n + b)/2 on odd n."""
    return Affine(2, 2, ((0, 1, 0), (1, a, b)))


# a map with a certificate: n/2 on even n and n + 2 on odd n
CLIMB = Affine(2, 2, ((0, 1, 0), (1, 2, 4)))
# a map with a certificate, halted at 1: the integer part of n/2
HALF = Affine(2, 2, ((0, 1, 0), (1, 1, -1)))


def digits(n: int, k: int) -> list[int]:
    """Return the base-k digits of n >= 0, units digit first."""
    out = []
    while n:
        n, r = divmod(n, k)
        out.append(r)
    return out


def value(word: Iterable[int], k: int) -> int:
    """Return the integer with the given base-k digits, units digit first."""
    total, power = 0, 1
    for digit in word:
        total += digit * power
        power *= k
    return total


def holds(machine: Machine, x: int, y: int) -> bool:
    """Return the verdict of the automaton on the pair (x, y)."""
    k = machine.base
    left, right = digits(x, k), digits(y, k)
    width = max(len(left), len(right))
    left += [0] * (width - len(left))
    right += [0] * (width - len(right))
    q = 0
    for u, v in zip(left, right, strict=True):
        q = machine.table[q][k * u + v]
    return machine.accept[q]


def shortest_path(
    start: Hashable,
    successors: Callable[[Hashable], Iterator[tuple[tuple[int, ...], Hashable]]],
    goal: Callable[[Hashable], bool],
) -> list[tuple[int, ...]] | None:
    """Return the columns of a shortest path to a goal state, if any."""
    parent: dict[Hashable, tuple[Hashable, tuple[int, ...]] | None] = {start: None}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if goal(state):
            path = []
            while (link := parent[state]) is not None:
                state, column = link
                path.append(column)
            return path[::-1]
        for column, target in successors(state):
            if target not in parent:
                parent[target] = (state, column)
                queue.append(target)
    return None


def defect(
    machine: Machine, f: Affine, threshold: int
) -> tuple[str, tuple[int, ...]] | None:
    """Decide the three clauses at the threshold and return a failing instance.

    The search runs over all pairs or triples of positive integers of any
    length. It tracks the states of the automaton, the carry of the
    equation d y = alpha z + beta, the residue of z and the comparison of z
    with the threshold. The value None means that all clauses hold.
    """
    k, table, accept = machine
    low = digits(threshold, k)

    def diagonal(state: tuple[int, bool]) -> Iterator[tuple[tuple[int, ...], Hashable]]:
        """Read one digit of a number paired with itself."""
        q, seen = state
        for u in range(k):
            yield (u,), (table[q][(k + 1) * u], seen or u > 0)

    path = shortest_path((0, False), diagonal, lambda s: s[1] and accept[s[0]])
    if path is not None:
        return 'c', (value((column[0] for column in path), k),)

    for clause in ('a', 'b'):
        for residue, alpha, beta in f.branches:

            def triple(
                state: tuple[int, ...],
                alpha: int = alpha,
                closure: bool = clause == 'b',
            ) -> Iterator[tuple[tuple[int, ...], Hashable]]:
                """Read one digit of x, y = f(z) and z."""
                p, q, carry, rest, power, place, above, seen = state
                for v, w in product(range(k), repeat=2):
                    total = alpha * w - f.divisor * v + carry
                    if total % k:
                        continue
                    bound = low[place] if place < len(low) else 0
                    tail = (
                        total // k,
                        (rest + power * w) % f.modulus,
                        power * k % f.modulus,
                        min(place + 1, len(low)),
                        above if w == bound else int(w > bound),
                    )
                    if not closure:
                        yield (0, v, w), (0, table[q][k * v + w], *tail, 1)
                        continue
                    for u in range(k):
                        yield (
                            (u, v, w),
                            (
                                table[p][k * u + v],
                                table[q][k * u + w],
                                *tail,
                                int(seen or u > 0),
                            ),
                        )

            def broken(
                state: tuple[int, ...],
                residue: int = residue,
                closure: bool = clause == 'b',
            ) -> bool:
                """Test that the columns read so far violate the clause."""
                p, q, carry, rest, _, place, above, seen = state
                return bool(
                    carry == 0
                    and rest == residue
                    and place == len(low)
                    and above
                    and seen
                    and not accept[q]
                    and (accept[p] or not closure)
                )

            start = (0, 0, beta, 0, 1 % f.modulus, 0, 1, int(clause == 'a'))
            path = shortest_path(start, triple, broken)
            if path is not None:
                x, y, z = (value((c[i] for c in path), k) for i in range(3))
                return (clause, (y, z)) if clause == 'a' else (clause, (x, y, z))
    return None


def confirms(
    machine: Machine, f: Affine, threshold: int, found: tuple[str, tuple[int, ...]]
) -> bool:
    """Confirm a failing instance by evaluating the automaton and the map."""
    clause, numbers = found
    if min(numbers) < 1:
        return False
    if clause == 'c':
        return holds(machine, numbers[0], numbers[0])
    y, z = numbers[-2:]
    if z < threshold or y != f.step(z) or holds(machine, numbers[0], z):
        return False
    return clause == 'a' or holds(machine, numbers[0], y)


def random_machine(rng: Random, k: int, states: int, thin: bool) -> Machine:
    """Return a random padding-stable automaton.

    With ``thin`` false every state that no diagonal word reaches accepts,
    as far as padding-stability allows, so the third clause holds.
    """
    table = tuple(
        tuple(rng.randrange(states) for _ in range(k * k)) for _ in range(states)
    )
    reached, stack = {0}, [0]
    while stack:
        q = stack.pop()
        for u in range(k):
            r = table[q][(k + 1) * u]
            if r not in reached:
                reached.add(r)
                stack.append(r)
    # group the states joined by the column (0, 0), which must agree
    group = list(range(states))
    for q, row in enumerate(table):
        old, new = group[q], group[row[0]]
        group = [new if label == old else label for label in group]
    barred = {group[q] for q in reached}
    colour = {label: rng.random() < 0.5 for label in set(group)}
    accept = tuple(colour[label] if thin else label not in barred for label in group)
    return Machine(k, table, accept)


def build(
    k: int,
    start: Hashable,
    step: Callable[[Hashable, int, int], Hashable],
    accept: Callable[[Hashable], bool],
) -> Machine:
    """Return the reachable part of an automaton given by a step function."""
    index = {start: 0}
    order, rows = [start], []
    for state in order:
        row = []
        for u, v in product(range(k), repeat=2):
            target = step(state, u, v)
            if target not in index:
                index[target] = len(order)
                order.append(target)
            row.append(index[target])
        rows.append(tuple(row))
    return Machine(k, tuple(rows), tuple(accept(state) for state in order))


def numerical(k: int) -> Machine:
    """Return the automaton of x < y."""
    return build(k, 0, lambda s, u, v: s if u == v else (1 if u < v else -1), bool_one)


def bool_one(state: Hashable) -> bool:
    """Accept the state 1."""
    return state == 1


def reversed_climb() -> Machine:
    """Return the reverse of the order used for the map n/2, n + 2.

    An even number comes before every odd number, larger even numbers
    before smaller ones and smaller odd numbers before larger ones.
    """

    def step(state: tuple[int, int, int], u: int, v: int) -> tuple[int, int, int]:
        """Keep the two parities and the comparison of x with y."""
        left, right, sign = state
        if left < 0:
            left, right = u, v
        return left, right, sign if u == v else (1 if u > v else -1)

    def accept(state: tuple[int, int, int]) -> bool:
        """Accept (x, y) when y comes before x."""
        left, right, sign = state
        if left != right:
            return left == 1
        return sign < 0 if left == 0 else sign > 0

    return build(2, (-1, -1, 0), step, accept)


def reversed_runs() -> Machine:
    """Return the reverse of the order by the first run of ones, then by value."""

    def step(state: tuple[str, int], u: int, v: int) -> tuple[str, int]:
        """Compare the first runs of ones and the last unequal digits."""
        phase, sign = state
        if phase == 'ones' and (u, v) != (1, 1):
            phase = {(0, 0): 'equal', (0, 1): 'less', (1, 0): 'more'}[u, v]
        return phase, sign if u == v else (1 if u < v else -1)

    return build(
        2, ('ones', 0), step, lambda s: s[0] == 'less' or (s[0] == 'equal' and s[1] > 0)
    )


def edges(a: int, b: int) -> Machine:
    """Return the automaton of x = T(y) for n/2 on even n, (a n + b)/2 on odd n."""

    def step(state: tuple[int, int] | None, u: int, v: int) -> tuple[int, int] | None:
        """Track the carry of 2 x = y or of 2 x = a y + b."""
        if state is None:
            return None
        slope, carry = state
        if slope == 0:
            slope, carry = (a, b) if v else (1, 0)
        total = slope * v - 2 * u + carry
        return None if total % 2 else (slope, total // 2)

    return build(2, (0, 0), step, lambda s: s is not None and s[1] == 0)


def twisted_length() -> Machine:
    """Return a certificate of the halving map that is no strict order.

    It holds when x has fewer binary digits than y, or as many and the two
    numerals differ in an odd number of places.
    """

    def step(state: tuple[int, int], u: int, v: int) -> tuple[int, int]:
        """Keep the last nonzero column and the parity of the differences."""
        last, parity = state
        return (last if u == v == 0 else u - v), parity ^ (u != v)

    return build(2, (0, 0), step, lambda s: s[0] < 0 or (s[0] == 0 and s[1] == 1))


def strict_order(machine: Machine) -> Machine:
    """Return the automaton of the strict inclusion of rows.

    The result decides whether {x : U(x, m)} is a proper subset of
    {x : U(x, n)} for the pair (n, m), by the subset construction of the
    proof.
    """
    k, table, accept = machine

    def advance(cells: frozenset, u: int, v: int) -> frozenset:
        """Read the digits u of n and v of m and all digits of x."""
        return frozenset(
            (table[p][k * t + v], table[q][k * t + u], seen or t > 0)
            for p, q, seen in cells
            for t in range(k)
        )

    def proper(cells: frozenset) -> bool:
        """Close under further digits of x and compare the two rows."""
        while (more := cells | advance(cells, 0, 0)) != cells:
            cells = more
        verdicts = {(accept[p], accept[q]) for p, q, seen in cells if seen}
        return (True, False) not in verdicts and (False, True) in verdicts

    return build(k, frozenset({(0, 0, False)}), advance, proper)


def reverse(machine: Machine) -> Machine:
    """Return the automaton of the reversed relation."""
    k = machine.base
    table = tuple(
        tuple(row[k * v + u] for u, v in product(range(k), repeat=2))
        for row in machine.table
    )
    return Machine(k, table, machine.accept)


def landing(y: int) -> tuple[int, int, int]:
    """Return (x, steps, j) of Lemma 2 for y prime to 3."""
    steps = 1
    while 3**steps <= 2 * y * 2**steps:
        steps += 1
    # lift the exponent from level to level: 2 has order 2*3^(m-1) modulo 3^m
    j = next(j for j in (1, 2) if (2**j * y + 1) % 3 == 0)
    for level in range(2, steps + 2):
        modulus, period = 3**level, 2 * 3 ** (level - 2)
        j = next(
            i
            for i in (j, j + period, j + 2 * period)
            if (pow(2, i, modulus) * y + 1) % modulus == 0
        )
    h, rest = divmod((y << j) + 1, 3**steps)
    if rest:
        raise ValueError('the exponent does not solve the congruence')
    return (h << steps) - 1, steps, j


def reaches(x: int, target: int, threshold: int, limit: int) -> bool:
    """Test T^t(x) = target for some t >= 1 with all sources >= threshold."""
    for _ in range(limit):
        if x < threshold:
            return False
        x = x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1
        if x == target:
            return True
    return False


def check_landing(checker: Checker, bound: int) -> None:
    """Test Lemma 2 and the forced pairs of a chain with two members."""
    ok_path = ok_size = ok_pairs = True
    longest = 0
    for y in (y for y in range(1, bound + 1) if y % 3):
        x, steps, j = landing(y)
        longest = max(longest, j)
        n = x
        for _ in range(steps):
            ok_path = ok_path and n % 2 == 1 and n % 3 != 0
            image = (3 * n + 1) >> 1
            ok_path = ok_path and image > n
            n = image
        ok_path = ok_path and n == y << j and n % 3 != 0
        ok_size = ok_size and y < x < 1 << j
        # the two verdicts for the members y and x at the threshold y
        w = y << x.bit_length()
        ok_pairs = ok_pairs and reaches(y << y.bit_length(), y, y, y.bit_length())
        ok_pairs = ok_pairs and w > x and reaches(x, w, y, steps + j)
    checker.check(f'landings on 2^j y for y <= {bound}, j up to {longest}', ok_path)
    checker.check('the start lies above y and has at most j digits', ok_size)
    checker.check('both kinds of forced pairs are orbit pairs', ok_pairs)


Obligation = tuple[tuple[int, ...], bool]


def columns(x: int, y: int) -> tuple[int, ...]:
    """Return the binary word of the pair (x, y), units digits first."""
    width = max(x.bit_length(), y.bit_length())
    return tuple(2 * (x >> i & 1) + (y >> i & 1) for i in range(width))


def obligations(
    f: Affine, threshold: int, top: int, depth: int
) -> tuple[list[Obligation], bool]:
    """Return binary words with the verdicts of Corollary 0.3 of L347.

    Each word also occurs with one more zero column. The second value says
    that no word got two verdicts.
    """
    out: dict[tuple[int, ...], bool] = {}
    consistent = True

    def add(x: int, y: int, verdict: bool) -> None:
        """Record the verdict on (x, y)."""
        nonlocal consistent
        word = columns(x, y)
        for padded in (word, (*word, 0)):
            consistent = consistent and out.setdefault(padded, verdict) == verdict

    for z in range(threshold, top):
        w = z
        for _ in range(depth):
            if w < threshold:
                break
            w = f.step(w)
            add(w, z, True)
            add(z, w, False)
    for v in range(1, 64):
        add(v, v, False)
    return sorted(out.items(), key=lambda item: (len(item[0]), item[0])), consistent


def survivor(states: int, todo: list[Obligation]) -> Machine | None:
    """Return an automaton that meets every verdict, or None if there is none.

    The search assigns transitions and verdicts of states only when a word
    needs them and numbers the states in the order of their first visit. It
    is exhaustive over complete automata with at most this many states.
    """
    table: list[list[int | None]] = [[None] * 4 for _ in range(states)]
    accept: list[bool | None] = [None] * states

    def search(k: int, used: int) -> bool:
        """Meet the verdicts from position k on with the assigned entries."""
        while k < len(todo):
            word, verdict = todo[k]
            q = 0
            for letter in word:
                target = table[q][letter]
                if target is None:
                    break
                q = target
            else:
                if accept[q] is None:
                    accept[q] = verdict
                    if search(k + 1, used):
                        return True
                    accept[q] = None
                    return False
                if accept[q] != verdict:
                    return False
                k += 1
                continue
            for target in range(min(used + 1, states)):
                table[q][letter] = target
                if search(k, max(used, target + 1)):
                    return True
            table[q][letter] = None
            return False
        return True

    if not search(0, 1):
        return None
    rows = tuple(tuple(entry or 0 for entry in row) for row in table)
    return Machine(2, rows, tuple(bool(entry) for entry in accept))


def check_exhaustive(checker: Checker, largest: int) -> None:
    """Refute every small automaton at small thresholds by forced verdicts."""
    t = shortcut(3, 1)
    # a certificate at a threshold is one at every larger threshold, so the
    # threshold 3 covers 1 and 2 as well
    for threshold, bound in ((3, largest), (5, 4)):
        todo, consistent = obligations(t, threshold, 4 * threshold + 64, 40)
        for states in range(1, bound + 1):
            checker.check(
                f'3x+1: no certificate with at most {states} states at threshold '
                f'{threshold}',
                consistent and survivor(states, todo) is None,
            )
    # the two verdicts of the card refute two states and not three
    pair = [(columns(8, 2), False), (columns(512, 227), True)]
    checker.check(
        '3x+1: the verdicts on (8, 2) and (512, 227) are forced up to threshold 4',
        reaches(8, 2, 4, 2) and reaches(227, 512, 4, 2),
    )
    checker.check(
        '3x+1: these two verdicts refute two states', survivor(2, pair) is None
    )
    checker.check(
        '3x+1: three states can meet these two', survivor(3, pair) is not None
    )
    # the same search finds automata for a map that has a certificate
    todo, consistent = obligations(HALF, 2, 72, 40)
    found = survivor(3, todo)
    checker.check(
        'halving map: the search returns a certificate with three states',
        consistent and found is not None and defect(found, HALF, 2) is None,
    )


def check_decision(checker: Checker, trials: int) -> None:
    """Decide the three clauses for many automata, maps and bases."""
    # positive controls: maps with a certificate
    checker.check(
        'n/2, n+2: the reversed order is a certificate at 1',
        defect(reversed_climb(), CLIMB, 1) is None,
    )
    checker.check(
        'halving map: two certificates at 2',
        defect(numerical(2), HALF, 2) is None
        and defect(numerical(3), HALF, 2) is None
        and defect(twisted_length(), HALF, 2) is None,
    )
    found = defect(numerical(2), CLIMB, 1)
    checker.check('n/2, n+2: x < y fails at the pair (3, 1)', found == ('a', (3, 1)))
    # orders that work for other maps fail for 3x+1
    t = shortcut(3, 1)
    for name, machine in (
        ('x < y', numerical(2)),
        ('x < y in base 3', numerical(3)),
        ('the order for n/2, n+2', reversed_climb()),
        ('the order by the first run of ones', reversed_runs()),
        ('the length comparison', twisted_length()),
        ('the relation x = T(y)', edges(3, 1)),
    ):
        ok = True
        for threshold in (1, 5, 1000):
            found = defect(machine, t, threshold)
            ok = ok and found is not None
            ok = ok and confirms(machine, t, threshold, found)
        checker.check(f'3x+1: {name} fails at thresholds 1, 5, 1000', ok)
    found = defect(edges(3, 1), t, 5)
    checker.check(
        '3x+1: x = T(y) meets the first and third clause and fails the second',
        found is not None and found[0] == 'b',
    )
    # random automata
    rng = Random(99105)
    maps = {'3x+1': t, '3x-1': shortcut(3, -1), '5x+1': shortcut(5, 1)}
    for name, f in maps.items():
        for k, most, count in ((2, 6, trials), (3, 4, trials // 4), (10, 2, 6)):
            if k != 2 and name != '3x+1':
                continue
            ok = True
            tally = dict.fromkeys('abc', 0)
            for i in range(count):
                machine = random_machine(rng, k, rng.randint(1, most), i % 4 == 0)
                threshold = rng.choice((1, 2, 7, 200))
                found = defect(machine, f, threshold)
                ok = ok and found is not None
                if found is not None:
                    ok = ok and confirms(machine, f, threshold, found)
                    tally[found[0]] += 1
            checker.check(
                f'{name}, base {k}: {count} automata fail with a confirmed instance',
                ok,
            )
            print(f'    failing clauses: {tally}')


def check_order(checker: Checker, trials: int) -> None:
    """Test the construction of the strict order from a certificate."""
    twisted = twisted_length()
    order = strict_order(twisted)
    ok = all(
        holds(order, n, m) == (n.bit_length() > m.bit_length())
        for n, m in product(range(1, 80), repeat=2)
    )
    checker.check(
        'halving map: the certificate relates 2 and 3 both ways',
        holds(twisted, 2, 3) and holds(twisted, 3, 2),
    )
    checker.check('halving map: its rows give the comparison of lengths', ok)
    checker.check(
        'halving map: the reverse of the new order is a certificate',
        defect(reverse(order), HALF, 2) is None,
    )
    climb = strict_order(reversed_climb())
    checker.check(
        'n/2, n+2: the construction returns the order itself',
        defect(reverse(climb), CLIMB, 1) is None
        and all(
            holds(climb, n, m) == holds(reversed_climb(), m, n)
            for n, m in product(range(1, 80), repeat=2)
        ),
    )
    # random automata: compare with the rows computed directly
    rng = Random(5)
    ok_rows = ok_order = True
    related = 0
    for i in range(trials):
        k = 2 + i % 2
        machine = random_machine(rng, k, 2, i % 3 > 0)
        order = strict_order(machine)
        size = k**3
        if k == 2:
            # a number x that separates two rows can be taken with at most
            # 3 + 2*4 digits, since the pairs of states with the flag number 8
            rows = [frozenset()] + [
                frozenset(x for x in range(1, 2**11) if holds(machine, x, n))
                for n in range(1, size)
            ]
            ok_rows = ok_rows and all(
                holds(order, n, m) == (rows[m] < rows[n])
                for n, m in product(range(1, size), repeat=2)
            )
        related += sum(holds(order, n, m) for n, m in product(range(1, size), repeat=2))
        verdict = {
            (n, m) for n, m in product(range(1, size), repeat=2) if holds(order, n, m)
        }
        ok_order = ok_order and all(n != m for n, m in verdict)
        ok_order = ok_order and all(
            (n, q) in verdict for n, m in verdict for p, q in verdict if p == m
        )
    checker.check('random automata: the order equals strict inclusion of rows', ok_rows)
    checker.check(
        'random automata: the order is irreflexive and transitive',
        ok_order and related > 0,
    )


def check_entries(checker: Checker, bound: int) -> None:
    """Test the facts on the set M used for every base."""
    t = shortcut(3, 1)
    ok = True
    for floor in range(1, bound + 1):
        entries = {t.step(n) for n in range(1, floor + 1)}
        ok = ok and all(m % 3 for m in entries if m > floor)
    checker.check(f'images that leave [1,B] are prime to 3 for B <= {bound}', ok)
    # the absorbing set G for a map that has a synchronous strict order
    order = reverse(reversed_climb())
    ok = True
    for floor in range(1, 25):
        entries = {CLIMB.step(n) for n in range(1, floor + 1)}
        entries = {m for m in entries if m > floor}
        for n in range(1, floor + 1):
            for _ in range(60):
                ok = ok and (
                    n <= floor
                    or n in entries
                    or any(holds(order, m, n) for m in entries)
                )
                n = CLIMB.step(n)
    checker.check('n/2, n+2: orbits from [1,B] stay in the absorbing set', ok)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(
        'Check the finite steps of L15204 and refute small certificates.'
    ).parse_args()
    checker = Checker()
    check_landing(checker, 7 if args.quick else 25)
    check_decision(checker, 200 if args.quick else 4000)
    check_order(checker, 12 if args.quick else 120)
    check_entries(checker, 300 if args.quick else 3000)
    check_exhaustive(checker, 4 if args.quick else 5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
