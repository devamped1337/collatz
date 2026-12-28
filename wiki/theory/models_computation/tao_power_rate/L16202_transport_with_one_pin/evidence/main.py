"""Check escape transport and record splitting for L16202.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16202_transport_with_one_pin/evidence/main.py

Allow up to a minute. Check 14 shortcut steps at five offsets on
16384 through 20479, and 64 steps of four chains with one-pin solves through 127. Use
--quick for 16384 through 16447. Use integers and
fractions with tools and the crossing_paths helper at L16200.
These checks do not certify an infinite product, concentration, a
limiting coefficient or the existence of native escape.
"""

import sys
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser

helpers = (
    Path(__file__)
    .resolve()
    .parents[2]
    .joinpath('L16200_logarithmic_growth_of_crossings', 'evidence', 'util')
)
sys.path.insert(0, str(helpers))
from crossing_paths import chain, check, step


def score_ranks(den):
    # Rank the small table once to compare large powers exactly at every site.
    powers = {
        (t, h): Q(1 << ((den - 1) * t), 3 ** (den * h))
        for t in range(15)
        for h in range(t + 1)
    }
    order = {value: i for i, value in enumerate(sorted(set(powers.values())))}
    return {key: order[value] for key, value in powers.items()}


def records(chk, quick, den):
    direct = score_ranks(den)
    suffix = score_ranks(2 * den)
    count = 0
    for c in (-1, 1, 5, 7, 17):
        for n in range(16384, 16448 if quick else 20480):
            x = n
            odds = 0
            transport = Q(1)
            # Compare 2^(den W_t - t) without logs.
            seq = [(x, odds, direct[0, 0])]
            for t in range(1, 15):
                odds += x & 1
                y = step(x, c)
                if x & 1:
                    transport *= Q(2 * y, 3 * x)
                x = y
                seq.append((x, odds, direct[t, odds]))
                if seq[-1][-1] <= max(row[-1] for row in seq[:-1]):
                    continue
                h, length = odds, t
                k = (length + 1) // 2

                def score(j):
                    return suffix[j, h - seq[length - j][1]]

                scores = {j: score(j) for j in range(k, t + 1)}
                least = min(scores.values())
                l = max(j for j, value in scores.items() if value == least)
                w, r, _ = seq[length - l]
                check(
                    l <= 2 * den * k
                    and all(scores[j] > scores[l] for j in range(l + 1, t + 1))
                    and all(
                        direct[j, h - seq[t - j][1]] > direct[0, 0]
                        for j in range(1, l + 1)
                    ),
                    'record split',
                )
                rhs = Q(x << l, 3 ** (h - r) * w)
                check(
                    transport == Q(x << t, 3**h * n) == rhs * Q(w << (t - l), 3**r * n),
                    'amplitude product',
                )
                count += 1
    chk.check(
        f'Strict records and transport at 1/{den}',
        count > 0 if quick or den != 16 else count == 94802,
    )
    print('record splits and amplitude products', count, 'bias denominator', den)


def transport(chk, name, edits, z):
    limit = 127
    rows = {x: edits.get(x, step(x)) for x in range(1, limit + 1)}
    bases, alpha = {}, {}
    for x in rows:
        u, b = x, Q(1)
        seen = set()
        while u in rows and rows[u] in rows and u not in seen:
            seen.add(u)
            if u & 1:
                b *= Q(2 * rows[u], 3 * u)
            u = rows[u]
        bases[x], alpha[x] = (0, Q(0)) if u in seen else (u, b)
    source = bases[z]
    check(source and bases[1] == 0, 'free escape and forced cycle')
    scale = alpha[z]
    for i in rows:
        if bases[i] == source:
            alpha[i] = Q(alpha[i], scale)
    for i, y in rows.items():
        if y in rows:
            check(
                bases[i] == bases[y]
                and alpha[y] == alpha[i] * (Q(3 * i, 2 * y) if i & 1 else 1),
                'transport basis',
            )
    variables = sorted(set(bases.values()) - {0})
    graph = []
    for i in range(2, limit + 1, 2):
        y = 3 * i + 1
        if y <= limit:
            row = {
                k: alpha[i] * (bases[i] == k) - alpha[y] * (bases[y] == k)
                for k in variables
            }
            graph.append((row, Q(1, i)))
    values = {k: Q(k == source) for k in variables}
    free = [k for k in variables if k != source]
    system = [
        [sum(w * r[a] * r[b] for r, w in graph) for b in free + [source]] for a in free
    ]
    rank = 0
    lead = []
    for j, key in enumerate(free):
        pivot = next((i for i in range(rank, len(system)) if system[i][j]), None)
        if pivot is None:
            continue
        system[pivot], system[rank] = system[rank], system[pivot]
        system[rank] = [Q(x, system[rank][j]) for x in system[rank]]
        for i in range(len(system)):
            if i != rank:
                system[i] = [
                    x - system[i][j] * y
                    for x, y in zip(system[i], system[rank], strict=True)
                ]
        rank += 1
        lead.append(key)
    for k, row in zip(lead, system[:rank], strict=True):
        values[k] = -row[-1]
    currents = [w * sum(r[k] * values[k] for k in variables) for r, w in graph]
    energy = sum(Q(cur**2, w) for cur, (r, w) in zip(currents, graph, strict=True))
    check(energy > 0 and values[source] == 1, 'transport energy')
    for k in variables:
        div = sum(
            Q(cur, energy) * r[k] for cur, (r, w) in zip(currents, graph, strict=True)
        )
        check(div == int(k == source), 'transport transpose')
    dual = sum(
        Q(cur**2, w * energy**2) for cur, (r, w) in zip(currents, graph, strict=True)
    )
    chk.check(f'{name} one-pin dual', energy * dual == 1)
    print('transport127', name, 'pin', z, 'B2', energy, 'dual', dual)


def main() -> int:
    """Check the selected ranges and report all completed comparisons."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    records(chk, args.quick, 16)
    records(chk, args.quick, 2048)
    for q, z in ((0, 11), (3, 11), (6, 11), (12, 23)):
        edits = chain(z, q, 64)
        transport(chk, f'chain{q}', edits, z)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
