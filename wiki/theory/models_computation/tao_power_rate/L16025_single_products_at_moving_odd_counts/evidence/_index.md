---
name: theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/evidence
desc: |
  Recompute the angular breakpoints and all pairs of cuts.
  Check the cyclic bit counts and the small starts exactly.
  Compare the two arrival probabilities with quadrature.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/evidence

[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|..]]

[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/evidence/main.py
```
or add `--quick`. Both modes use the shared tools, integers,
fractions, and mpmath. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|Section 1 of the proof]],
check the integer power inequalities and iterate every
positive odd site through 255 for 128 odd steps. For
each binary word of lengths one through 15, or through
eight in quick mode, test cyclic avoidance of $11,000$.
For every retained word of length $n$ and population $k$
require the lag-two counts of $11,10,01,00$ to be
$3k-n,n-2k,n-2k,k$. Check the enumerated totals at
every length.

For a separate control use the odd part of $3y+35$ at
$y=1201$ only, with the usual odd rule elsewhere.
Starting at 1201, check a return after 41 distinct odd
sites and 65 halvings. The four pair counts must be
$10,7,7,17$. All ordered pairs of phases must give 340
positive and 98 negative products. This checks the
multiplicities in a nonconstant example of a different rule.

For Section 5 read bits directly by taking integer log
floors of rational arguments multiplied by $1,3,9,27$.
Divide the octave at each floor change and add the cell
lengths for each sign. Check all four angular columns,
both cycle mean endpoints against every column and each
other, and the 40 cuts over the seven relative scales.
Check each minimum in the final table and the nonzero
equality case at $q=r=4/3$. The reduction to this finite
list is in the proof.

For a numerical comparison in Section 4, fix the normal
center $g$ and integrate the Rayleigh tail
$\exp(-(g-\sqrt2\,\xi)^2/2)$ against the normal density
for the split, and its complement below $\sqrt2\,\xi$
for two late rows. Compare with $S,A$ at
$\xi=-2,-3/4,0,3/4,2$ using 35 decimal digits and
absolute tolerance $10^{-20}$. These quadratures are
diagnostics without certified error bounds.

The checks do not establish the probability inputs, the
limiting laws, the existence of an extra cycle or escape,
or small order of the late mean.
