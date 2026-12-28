---
name: theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/evidence
desc: |
  Count residues of translated low words and compare the
  moments from direct conditioning with tuple counts on
  the same quotient progression.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/evidence

[[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_index|..]]

[[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

Use canonical maps with $m=3$ and bases two and four.
The full run uses $1024$ words in each base, at depths
ten and five respectively. The quick run uses $256$ words
at depths eight and four. Take all quotients from 17 to
33 inclusive. These give full blocks for finite counting
in Sections 1, 2, 5 and 7 of the
[[theory/models_computation/tao_power_rate/L15404_sieving_orbit_records/_proof|proof]].

Check the lifted sites and counts for $x$ and
$\ell x-\ell+1$ against direct iteration, including a
fixed initial departure in the second row. For the other
tests use just the row $x$. Its classes number 438 and
364 in the full run, 127 and 121 in the quick run.
For moduli five and six count both marginals in the
coupling of (6), keeping all wraps. Compare the actual
number of disagreements with the lower bound given by
total variation.

Test the third moment for a sieve excluding $0,3$ modulo
five, zero modulo seven, and valuation exactly one at
eleven. Test the second moment with the first two exclusions
after requiring $x\equiv1\bmod6$. In the latter test the
congruence shares a prime with the base, and two different
progression lengths occur.

One count groups the eligible starts by quotient and class
and raises the observed passing fraction to the specified
power. Weight each group by its eligible size. The other
count groups words by class and residue, then enumerates
ordered tuples with replacement. Intersect the sets of
passing quotients, represented by bit masks. With $h$ words
in the refined class and moment order $k$, each tuple's
count has weight $h^{1-k}$ since a class of weight $h$
uses $h^k$ equally likely tuples. The two totals agree as
exact fractions. Each sample has groups where the passing
fraction is strictly between zero and one.

These checks do not establish the asymptotic estimates.
