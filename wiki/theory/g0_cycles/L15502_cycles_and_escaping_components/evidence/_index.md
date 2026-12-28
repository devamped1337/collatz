---
name: theory/g0_cycles/L15502_cycles_and_escaping_components/evidence
desc: |
  Check the potential table, compare short words with
  unrounded prefix maxima, and sum all 519 shells
  using cumulative counts on an integer grid.
tags: []
sources: []
created: 2026-12-26T08:57:07Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15502_cycles_and_escaping_components/evidence

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|..]]

[[theory/g0_cycles/L15502_cycles_and_escaping_components/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15502_cycles_and_escaping_components/evidence/main.py
```

The full run takes a few seconds with the repository
environment and the Python standard library. All calculations
use integers and rational numbers. There are no data files.

For the [[theory/g0_cycles/L15502_cycles_and_escaping_components/_proof|proof, Sections 2 to 5]],
check the one-step potential inequalities at the $2^{40}$
floor and the product error through length 519. Test
the common charge at all four residues for every word
beginning with one through length eight, evaluating its
nonempty prefixes directly. Compare each length's exact
aggregate with the upper bound from the rounded recurrence.

The full check computes the word sums by counting values
strictly below each grid point. To find $W_m$ it loops
over the four residues and all leading blocks from 54 to
107, adding each allowed reciprocal to its unique low
residue class. It checks the whole weighted sum including
the tail against $3d$. The last comparisons use a rational
lower bound for $\ln 2$.

Add `--quick` to omit the full sum. This retains the short
word controls, two tests of the shell weights, and the
elementary comparisons. Neither run checks the infinite
argument, the descent below $2^{40}$ in L14485, or the
product identity in L13827.
