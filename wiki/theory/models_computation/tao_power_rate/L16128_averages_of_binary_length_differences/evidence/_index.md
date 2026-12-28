---
name: theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/evidence
desc: |
  Count crossings on complete sets of low residues, bound
  the change of threshold patterns by the inversions, and
  compare trimmed endpoint formulas with exhaustive choices.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/evidence

[[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/_index|..]]

[[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/evidence/main.py
~~~
or append `--quick`. Both modes take a few seconds or less.
All counts and weights use integers with the standard library
and repository evidence harness.

For each count length one through eight, or through five in
quick mode, use all residues and the uniform shift lists
$(0,1)$, $(0,1,1,3,7)$, and $(1,4,8,9)$. Check the binomial
marginal and the exact difference between independent and
shared-input mean gaps by the conditional distribution
functions as in [[theory/models_computation/tao_power_rate/L16128_averages_of_binary_length_differences/_proof|Section 2 of the proof]].

For lengths one through six, or through three in quick mode,
order shifts $0,1,2,5$ on every prefix. At each integer
threshold after one through four further bits compare all
actual patterns to a common binomial increment. The test
bounds the sum of absolute differences in probabilities by
four times the expected number of adjacent descents.
Indeed the signed differences of consecutive bit marginals,
including the two end patterns, reconstruct the ordered law.
On a string with $d>0$ descents this signed representation
has absolute mass $2d+1$. Its difference from the actual
point mass costs at most $2d+2\le4d$.

For $1\le x\le48$ in full mode or $1\le x\le16$ in quick
mode, compute the length contrasts at dates $11,12,13$
for shifts one through four. Allocate $l$ units with cap $c$
per shift for $(l,c)=(4,1),(5,2),(8,3)$, corresponding to
$K=4c/l$. Enumerate all allocations and all single-date
choices per shift. This includes the extrema since an
optimal weight vector can fill the cheapest shifts to the
cap with at most one partial shift. Compare both extrema
to the fractional trim formula, including cases where
the interval straddles zero.

These checks cover finite steps in the argument. They
do not test the Gaussian limits, the estimates at growing
dates, or component densities.
