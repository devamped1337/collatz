"""Check the finite steps of the proof of L15201 on exact histories.

The run command is in evidence/_index.md. The full run takes about one
minute of processor time; at low priority the elapsed time depends on
the load and can reach several minutes. --quick takes a few seconds of
processor time. All arithmetic is exact (Python integers and
fractions.Fraction); seeded random choices pick starts, segments and
letters.

A system is a list of letters (alpha, l, c) with l >= 1 and
0 <= alpha <= l; the branch is x -> (3^alpha x + c)/2^l on the class
where 2^l divides 3^alpha x + c. Systems tested: the shortcut map T,
the maps 3x-1, 3x+5 and 3x-7, Mahler's ceil(3x/2), the block system of
the set {0, 1, 10} (not a code, so the system is not deterministic),
and a six-letter system with signed offsets whose letters overlap.

Checked on segments of distinct integer states:

- the increment of S = rho x over any piece equals rho C/A (step 3);
- each arc generator has real size at most c* times its length, its
  denominator divides the stated power of two times power of three, and
  its two-adic and three-adic sizes are bounded letter by letter;
- the binary encoding gives B at the binary time equal to rho;
- the maximization over s' (step 4): rho does not drop and the bound
  on the state at s' holds, for random pairs of times;
- the growth bound |x'| + K_0 <= R(|x| + K_0) at every step;
- equal length-m factors force 2^l(u) to divide the state difference,
  and at most p(m) times have |x| < 2^(m-1), also on short segments
  from every start in [-300, 300], where small states do occur;
- the graph of words: marked vertices at most 2E + 4, arcs partition
  the edges, at most |A|(2E + 4) arcs, total length p_N(l + 1), the walk
  to a marked time is a sequence of arc traversals, and x_t is rebuilt
  exactly from x_0 and one generator per distinct arc;
- laps: the fixed point has odd nonzero denominator and powers of a
  lap add (rho_b - rho_a) z exactly;
- the corollaries: numerators of rational starts follow the twist,
  3x+k orbits are k times T-orbits of x/k with equal parities and keep
  their sign once |x| > |k|/3, Mahler orbits are strictly monotone off
  {0, -1}, block boundary states of a T-orbit form a history of the
  block system, and the factor counts of two automatic words obey the
  bound (r + 1)^2 b^k of the proof;
- the word 2 m_(n+1) - 3 m_n of the integers m_n nearest to (3/2)^n:
  it is a history of the system with letters (1, 1, t), |t| <= 2, whose
  states increase strictly from n = 2 on.

No check reaches the limit p(m)/m -> infinity or the integral sum lemma
of L13796; those are proved on paper.
"""

from __future__ import annotations

import random
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

Letter = tuple[int, int, int]

SYSTEMS: dict[str, list[Letter]] = {
    'T': [(0, 1, 0), (1, 1, 1)],
    '3x-1': [(0, 1, 0), (1, 1, -1)],
    '3x+5': [(0, 1, 0), (1, 1, 5)],
    '3x-7': [(0, 1, 0), (1, 1, -7)],
    'ceil(3x/2)': [(1, 1, 0), (1, 1, 1)],
    'blocks {0,1,10}': [(0, 1, 0), (1, 1, 1), (1, 2, 1)],
    'six letters': [
        (0, 1, 4),
        (1, 1, -1),
        (2, 3, 5),
        (2, 2, -7),
        (3, 4, 0),
        (1, 1, 2),
    ],
}


def applicable(letter: Letter, x: int) -> bool:
    """Return whether the branch of a letter is defined at x."""
    alpha, ell, c = letter
    return (3**alpha * x + c) % 2**ell == 0


def apply(letter: Letter, x: int) -> int:
    """Apply the branch of a letter at a state where it is defined."""
    alpha, ell, c = letter
    return (3**alpha * x + c) // 2**ell


def history(
    system: list[Letter], x0: int, n: int, rng: random.Random
) -> tuple[list[int], list[int]]:
    """Return a history of n letters with distinct states, or a shorter one.

    The letter is drawn among the applicable ones; the history stops when
    none applies or a state would repeat.
    """
    word: list[int] = []
    states = [x0]
    seen = {x0}
    while len(word) < n:
        x = states[-1]
        options = [i for i, e in enumerate(system) if applicable(e, x)]
        if not options:
            break
        i = rng.choice(options)
        y = apply(system[i], x)
        if y in seen:
            break
        word.append(i)
        states.append(y)
        seen.add(y)
    return word, states


def constants(system: list[Letter]) -> tuple[Fraction, Fraction, Fraction]:
    """Return c*, R and K_0 of the proof."""
    cstar = max(Fraction(abs(c), 3**a) for a, _, c in system)
    ratio = max([Fraction(2)] + [Fraction(3**a, 2**ell) for a, ell, _ in system])
    return cstar, ratio, 1 + ratio * cstar / (ratio - 1)


def word_data(system: list[Letter], u: list[int]) -> tuple[int, int, int]:
    """Return A_u, D_u and C_u of a word."""
    a_u, d_u, c_u = 1, 1, 0
    for i in u:
        alpha, ell, c = system[i]
        c_u = 3**alpha * c_u + d_u * c
        a_u *= 3**alpha
        d_u *= 2**ell
    return a_u, d_u, c_u


def prefix_rho(system: list[Letter], word: list[int]) -> list[Fraction]:
    """Return rho of every prefix of a word."""
    rho = [Fraction(1)]
    for i in word:
        alpha, ell, _ = system[i]
        rho.append(rho[-1] * Fraction(2**ell, 3**alpha))
    return rho


def arc_generator(system: list[Letter], u: list[int]) -> tuple[int, Fraction, int, int]:
    """Return j*, the generator c_pi and the exponents of its denominator."""
    rho = prefix_rho(system, u)
    jstar = max(range(len(u) + 1), key=lambda j: rho[j])
    a_u, _, c_u = word_data(system, u)
    gen = Fraction(c_u, a_u) / rho[jstar]
    two = sum(system[i][1] for i in u[:jstar])
    three = sum(system[i][0] for i in u[jstar:])
    return jstar, gen, two, three


def valuation(n: int, p: int) -> int:
    """Return the p-adic valuation of a nonzero integer."""
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def check_pieces(
    chk: Checker,
    name: str,
    system: list[Letter],
    word: list[int],
    states: list[int],
    rng: random.Random,
    trials: int,
) -> None:
    """Check steps 3 and 4 and the encoding on random pieces of one history."""
    cstar, ratio, kconst = constants(system)
    rho = prefix_rho(system, word)
    n = len(word)
    s_val = [r * x for r, x in zip(rho, states)]
    ok_piece = ok_gen = ok_code = ok_step = True
    for _ in range(trials):
        a = rng.randrange(n)
        b = rng.randrange(a + 1, n + 1)
        u = word[a:b]
        a_u, _, c_u = word_data(system, u)
        if s_val[b] - s_val[a] != rho[a] * Fraction(c_u, a_u):
            ok_piece = False
        jstar, gen, two, three = arc_generator(system, u)
        if rho[a + jstar] * gen != s_val[b] - s_val[a]:
            ok_piece = False
        cap = 1
        for i in u:
            alpha, ell, _ = system[i]
            cap *= max(2**ell, 3**alpha)
        if (
            abs(gen) > cstar * len(u)
            or (2**two * 3**three) % gen.denominator
            or 2**two * 3**three > cap
        ):
            ok_gen = False
        sigma = sum(system[i][1] for i in word[:b])
        ones = sum(system[i][0] for i in word[:b])
        if Fraction(2**sigma, 3**ones) != rho[b]:
            ok_code = False
        # step 4 with s = a and t = b
        sp = max(range(a, b + 1), key=lambda j: rho[j])
        bound = abs(s_val[b]) / rho[sp] + cstar * (b - sp)
        if rho[sp] < rho[a] or abs(states[sp]) > bound:
            ok_step = False
    chk.check(f'{name}: piece increments rho C/A', ok_piece)
    chk.check(f'{name}: arc generator size, denominator and costs', ok_gen)
    chk.check(f'{name}: binary encoding gives rho', ok_code)
    chk.check(f'{name}: maximization over s prime', ok_step)
    growth = all(
        abs(states[t + 1]) + kconst <= ratio * (abs(states[t]) + kconst)
        for t in range(n)
    )
    chk.check(f'{name}: growth bound with R and K_0', growth)


def check_repeats(
    chk: Checker,
    name: str,
    system: list[Letter],
    word: list[int],
    states: list[int],
    top: int,
) -> None:
    """Check the congruence of repeats and the count of small times."""
    ok_cong = ok_count = True
    n = len(word)
    for m in range(1, top + 1):
        first: dict[tuple[int, ...], int] = {}
        small = 0
        for t in range(n - m + 1):
            u = tuple(word[t : t + m])
            if u in first:
                s = first[u]
                l_u = sum(system[i][1] for i in u)
                if (states[t] - states[s]) % 2**l_u:
                    ok_cong = False
            else:
                first[u] = t
            small += abs(states[t]) < 2 ** (m - 1)
        if small > len(first):
            ok_count = False
    chk.check(f'{name}: repeats force 2^l(u) | difference', ok_cong)
    chk.check(f'{name}: at most p(m) small times', ok_count)


def check_small_starts(
    chk: Checker,
    name: str,
    system: list[Letter],
    rng: random.Random,
    reach: int,
    top: int,
) -> None:
    """Check the count of small times on segments from small starts.

    A segment ends before its first repeated state, so its states are
    distinct. The second check requires two or more small times at some
    start and length, so that the first one compares something.
    """
    ok = True
    compared = 0
    for x0 in range(-reach, reach + 1):
        word, states = history(system, x0, 60, rng)
        for m in range(1, min(top, len(word)) + 1):
            times = range(len(word) - m + 1)
            small = [t for t in times if abs(states[t]) < 2 ** (m - 1)]
            facs = {tuple(word[t : t + m]) for t in small}
            ok &= len(facs) == len(small)
            compared += len(small) >= 2
    chk.check(f'{name}: small times have distinct factors, small starts', ok)
    chk.check(f'{name}: small starts give two or more small times', compared > 0)


def check_graph(
    chk: Checker,
    name: str,
    system: list[Letter],
    word: list[int],
    states: list[int],
    big_n: int,
    ell: int,
    t: int,
) -> None:
    """Build the graph of words and rebuild x_t from one generator per arc."""
    vert = [tuple(word[tau : tau + ell]) for tau in range(big_n + 1)]
    edges = {tuple(word[tau : tau + ell + 1]) for tau in range(big_n)}
    p_l = len(set(vert[:big_n]))
    e_count = len(edges) - p_l
    out_deg: dict[tuple[int, ...], int] = {}
    in_deg: dict[tuple[int, ...], int] = {}
    for e in edges:
        out_deg[e[:-1]] = out_deg.get(e[:-1], 0) + 1
        in_deg[e[1:]] = in_deg.get(e[1:], 0) + 1
    marked = {v for v in set(vert) if out_deg.get(v, 0) != 1 or in_deg.get(v, 0) != 1}
    marked |= {vert[0], vert[t], vert[big_n]}
    special = {v for v in set(vert) if out_deg.get(v, 0) >= 2 or in_deg.get(v, 0) >= 2}
    chk.check(
        f'{name} l={ell}: marked vertices at most 2E+4',
        len(special | {vert[0], vert[t], vert[big_n]}) <= 2 * e_count + 4
        and marked == special | {vert[0], vert[t], vert[big_n]},
    )
    succ: dict[tuple[int, ...], list[tuple[int, ...]]] = {}
    for e in edges:
        succ.setdefault(e[:-1], []).append(e)
    arcs: dict[tuple[int, ...], tuple[int, ...]] = {}
    used: list[tuple[int, ...]] = []
    for v in marked:
        for e in succ.get(v, []):
            letters = [e[0]]
            used.append(e)
            head = e[1:]
            while head not in marked:
                (e2,) = succ[head]
                used.append(e2)
                letters.append(e2[0])
                head = e2[1:]
            arcs[e] = tuple(letters)
    partition = len(used) == len(edges) and set(used) == edges
    chk.check(f'{name} l={ell}: arcs partition the edges', partition)
    chk.check(
        f'{name} l={ell}: at most |A|(2E+4) arcs, total length p_N(l+1)',
        len(arcs) <= len(system) * (2 * e_count + 4)
        and sum(len(a) for a in arcs.values()) == len(edges),
    )
    rho = prefix_rho(system, word)
    gens = {e: arc_generator(system, list(a)) for e, a in arcs.items()}
    total = Fraction(states[0])
    tau = 0
    walk = True
    while tau < t:
        e = tuple(word[tau : tau + ell + 1])
        arc = arcs[e]
        if tuple(word[tau : tau + len(arc)]) != arc:
            walk = False
            break
        jstar, gen, _, _ = gens[e]
        total += rho[tau + jstar] * gen
        tau += len(arc)
    chk.check(
        f'{name} l={ell}: walk to t is arc traversals, x_t rebuilt',
        walk and tau == t and total == rho[t] * states[t],
    )


def check_laps(chk: Checker, rng: random.Random, trials: int) -> None:
    """Check the lap fixed point and the increment of a lap power."""
    ok = True
    for _ in range(trials):
        system = SYSTEMS[rng.choice(list(SYSTEMS))]
        lap = [rng.randrange(len(system)) for _ in range(rng.randint(1, 8))]
        a_l, d_l, c_l = word_data(system, lap)
        z = Fraction(c_l, d_l - a_l)
        if d_l == a_l or z.denominator % 2 == 0:
            ok = False
            continue
        x = Fraction(rng.randint(-(10**6), 10**6), rng.choice([1, 3, 5, 7, 9]))
        y, r = x, Fraction(1)
        for _ in range(rng.randint(1, 5)):
            y = (a_l * y + c_l) / d_l
            r *= Fraction(d_l, a_l)
        if (a_l * z + c_l) / d_l != z or r * y - x != (r - 1) * z:
            ok = False
    chk.check('laps: odd fixed point and lap power increment', ok)


def t_step(x: Fraction) -> Fraction:
    """Apply the shortcut map T to a rational with odd denominator."""
    return x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2


def check_corollaries(chk: Checker, rng: random.Random, quick: bool) -> None:
    """Check the reductions used by the corollaries."""
    steps = 300 if quick else 1500
    # rational starts: numerators follow the twist
    ok = True
    for q in (1, 3, 5, 25):
        x = Fraction(rng.randint(-(10**9), 10**9) | 1, q)
        n_val = x.numerator * (q // x.denominator)
        for _ in range(steps // 3):
            y = t_step(x)
            n_val = n_val // 2 if n_val % 2 == 0 else (3 * n_val + q) // 2
            x = y
            ok &= n_val == q * x
    chk.check('rational starts: numerators follow the twist', ok)
    # 3x+k orbits as k times T-orbits of x/k
    ok_conj = ok_sign = True
    for k in (1, -1, 5, -7, 9):
        x = rng.randint(-(10**12), 10**12)
        r = Fraction(x, k)
        for _ in range(steps // 3):
            if x % 2 != r.numerator % 2 or Fraction(x) != k * r:
                ok_conj = False
            y = x // 2 if x % 2 == 0 else (3 * x + k) // 2
            if 3 * abs(x) > abs(k) and (y > 0) != (x > 0):
                ok_sign = False
            x, r = y, t_step(r)
    chk.check('3x+k orbit is k times the T-orbit of x/k', ok_conj)
    chk.check('3x+k orbits keep their sign once |x| > |k|/3', ok_sign)
    # Mahler orbits
    ok = True
    for x0 in (1, 2, 3, -2, -3, -7, 10**6, -(10**6)):
        x = x0
        for _ in range(steps // 3):
            y = -((-3 * x) // 2)
            ok &= (y > x) if x0 > 0 else (y < x)
            x = y
    fixed = all(-((-3 * x) // 2) == x for x in (0, -1))
    chk.check(
        'ceil(3x/2) strictly monotone off {0,-1}, fixed at 0 and -1', ok and fixed
    )
    # block boundary states of a T-orbit
    blocks = ['0', '1', '10']
    letters = SYSTEMS['blocks {0,1,10}']
    ok = True
    for _ in range(5):
        x = rng.randint(-(10**15), 10**15)
        bits = []
        y = x
        for _ in range(steps):
            bits.append(y % 2)
            y = y // 2 if y % 2 == 0 else (3 * y + 1) // 2
        pos, state = 0, x
        while pos < steps - 1:
            choice = str(bits[pos])
            if bits[pos : pos + 2] == [1, 0] and rng.random() < 0.5:
                choice = '10'
            e = letters[blocks.index(choice)]
            nxt = state
            for b in choice:
                nxt = nxt // 2 if int(b) == 0 else (3 * nxt + 1) // 2
            ok &= applicable(e, state) and apply(e, state) == nxt
            state, pos = nxt, pos + len(choice)
    chk.check('block boundary states form a history of the block system', ok)
    # steering word of the integers nearest to (3/2)^n
    near = [(2 * 3**n + 2**n) // 2 ** (n + 1) for n in range(steps + 1)]
    ok = True
    for n, (x, y) in enumerate(pairwise(near)):
        letter = (1, 1, 2 * y - 3 * x)
        ok &= abs(letter[2]) <= 2
        ok &= applicable(letter, x) and apply(letter, x) == y
        ok &= n < 2 or y > x
    chk.check('steering word: history of letters (1,1,t), increasing', ok)
    # automatic words
    length = 1 << (11 if quick else 14)
    tm = [bin(n).count('1') % 2 for n in range(length)]
    pd = [valuation(n + 1, 2) % 2 for n in range(length)]
    ok = True
    for w, states_count in ((tm, 2), (pd, 2)):
        for m in range(1, 65):
            k = (m - 1).bit_length()
            facs = {tuple(w[i : i + m]) for i in range(length - m)}
            ok &= len(facs) <= (states_count + 1) ** 2 * 2**k
    chk.check('automatic words: p(m) <= (r+1)^2 b^k', ok)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check L15201.').parse_args()
    chk = Checker()
    rng = random.Random(99102)
    n = 400 if args.quick else 1500
    trials = 300 if args.quick else 1500
    starts = {
        'T': [-(3**1000 + 2), 2**1600 + 1],
        '3x-1': [3**1000 + 4, -(2**1600 + 3)],
        '3x+5': [3**1000 + 2],
        '3x-7': [-(3**1000 + 8)],
        'ceil(3x/2)': [1, -2],
        'blocks {0,1,10}': [3**1000 + 11],
        'six letters': [3**120 + 17, -(10**40)],
    }
    for name, system in SYSTEMS.items():
        for x0 in starts[name]:
            word, states = history(system, x0, n, rng)
            label = f'{name} from {str(x0)[:6]}'
            chk.check(f'{label}: distinct states on {n} letters', len(word) == n)
            if len(word) < n:
                continue
            check_pieces(chk, label, system, word, states, rng, trials)
            check_repeats(chk, label, system, word, states, 10 if args.quick else 14)
            big_n = n // 2
            for ell in (6, 9) if args.quick else (5, 8, 11, 14):
                t = rng.randrange(big_n + 1)
                check_graph(chk, label, system, word, states, big_n, ell, t)
        reach = 50 if args.quick else 300
        check_small_starts(chk, name, system, rng, reach, 10 if args.quick else 14)
    check_laps(chk, rng, trials)
    check_corollaries(chk, rng, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
