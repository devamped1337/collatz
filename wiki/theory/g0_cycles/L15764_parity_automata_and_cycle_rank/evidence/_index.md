---
name: theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence
desc: |
  Check the ratio interval, the 41-state search and two
  sets of Fourier weights on all 43 reduced fractions
  left by the rank sieve.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence

[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_index|..]]

[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow ten seconds per run. Quick mode uses the same full
ranges. Each run reports 14 successful checks.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/main.py --quick
uv run --no-sync python -O wiki/theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/main.py
~~~

## Ratio and states

Use rational series bounds and exact integer division for the
open interval in the
[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_proof|proof]].
For every $a\ge0$ and odd $d>0$ with $a+d\le41$, keep every
possible numerator for $2^a d$. Of 441 pairs exactly
$(36,5)$ survives with numerator $216785812613$.

## Rank

Check that no denominator through 456 admits a numerator.
For a separate check of the first mixed order estimate,
charge $p^b-1$ and a further $p-1$ for odd $p$ on each
exact prime power. Use a dictionary of products through
cost 259 with at most one power per prime. The largest of
155,279 products is $160626866400$. Only $10390199400$
admits a reduced numerator, $6555485947$, at cost 259.
Thus this simpler estimate alone leaves a candidate of
rank 260.

For the weighted bound enumerate prime powers through 456
with the costs from $t=14$ in the proof. Traverse the
products in increasing order of the chosen entries within
budget 651, always skipping primes already used. Check
1,037,944 products including one. Keep each numerator
in the open interval coprime to its denominator. Require
43 fractions with distinct denominators.

On each fraction construct both sets of weights in
hundredths. Use integer square roots to round down.
Check nonnegativity, the square root bound by squaring
for positive weights, and both inequalities on each
ordered pair of distinct primes. Round up the total
after dividing by 100. Require the first bound to reach
456 on 39 fractions and the maximum to reach it on all 43.
The three least maxima, with ties ordered by denominator,
are as follows.

| Denominator | Numerator | $(4,12)$ | $(10,15)$ | Maximum |
| --- | --- | --- | --- | --- |
| 580559265 | 366292114 | 390 | 456 | 456 |
| 10390199400 | 6555485947 | 456 | 407 | 456 |
| 29892058560 | 18859789141 | 421 | 460 | 460 |

These are exhaustive parts of the proof given the
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|descent floor]].
The program neither rechecks that floor nor assumes any
candidate is a cycle. No extra positive cycle is known.
