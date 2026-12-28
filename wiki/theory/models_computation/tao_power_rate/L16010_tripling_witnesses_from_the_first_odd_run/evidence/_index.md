---
name: theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence
desc: |
  Check the local meetings for both tripling witnesses,
  the two lists of offsets and the six residue counts.
tags: []
sources: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence

[[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_index|..]]

[[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/evidence/main.py
```
or add `--quick`. Both modes use exact Python integers,
fractions and the shared evidence tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_index|L16010]]
test the lift meeting on every positive odd start below
$N$. Scan $7<m<N$ with $m\equiv3\bmod4$. Check the
excluded predecessor paths and retain $G(m)$ after the
exclusions modulo three and nine. Test the first witness
formula, the meeting for $9p$ when $3p=2m+1$, the short
descent or return at $k=2$ and all $k-2$ longer-run returns.

When $G(y)$ holds, try every $2\le j\le k$. Test the
neighbor meetings, excluding choices forced to return by
the failed lift at $j<k$ or the return at $q\equiv7\bmod8$.
When $G(y)$ fails, check the deletion of factors of two and
the shorter run to a multiple of $q$. Discard choices where
$3q$ falls below $m$ within three steps in the first branch
or two in the second, including the starting site. Check
distinctness from $p$, the bounds through $3^k u$, the right
neighbor meeting and the exact row of each remaining choice.

| Coverage | Full | Quick |
| --- | ---: | ---: |
| Exclusive limit $N$ | 100000 | 4096 |
| Short returns | 1736 | 71 |
| First branch choices before exclusions | 6059 | 234 |
| Remaining choices in rows one through three | 870, 868, 217 | 36, 35, 8 |
| Remaining choices in rows four through six | 1262, 323, 110 | 47, 13, 5 |
| Largest offset parameter $k$ | 79 | 25 |
| Offset transfers | 7988 | 212 |
| Lift valuation cutoff $H$ | 10 | 5 |

Iterate from $-z$ and $-3z$ for $z=1,57,409$ to check
the first visit to $-1$ and the number of even steps.
For $k$ from two through the stated maximum use $u=5$
at odd $k$ and $u=7$ at even $k$. Test both positive gaps
at every allowed $s,t$ by iterating from $x$ and $3x$.
Count distinct starts across both lists for each $k$.

Enumerate every odd residue modulo $243\cdot2^{H+3}$.
Check disjointness before testing lifts. Count passing
residues through valuation $H$ and set aside the unresolved
ones. Rows one, two and five leave $90,30,36$ unresolved
residues respectively in either mode. Use the
[[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_proof|proof's cofactor argument]]
to assign half of each tail and compare each density and
their sum with the statement.

The scan tests local conditions only. A surviving choice
does not establish a miss. The infinite tails and the
general implications rely on the proof.
