---
name: theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence
desc: |
  Compare rescaled trit histograms from prefixes with those
  from direct iteration, retaining the entire tail law at
  the tested precision. Test both signs.
tags: []
sources: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence

[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_index|..]]

[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/evidence/main.py
```
or add `--quick`. Both runs use exact integers and the repository
tools and take a few seconds or less.

Test (1) of [[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_index|L15541]]
with arrival duration at most $B=15$ and $n=4$ trits after
rescaling. The quick limits are $B=11$ and $n=2$. Use both
the stated map and the sign comparison in
[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_proof|Section 5]].

One calculation enumerates all $2^B$ subsets of
$\{1,\ldots,B\}$ as lists of cumulative gap times, including
the empty one. It excludes the returning gap at one,
restricts to the class of one at depth $k$, and rescales
each retained prefix with the appropriate factor of $3^k$.
The other follows the odd map from every positive odd
integer through $2^B$, stopping on first arrival or exhausted
duration. This covers all arrivals in the test because each
positive inverse step $(2^r x\pm1)/3$ is at most $2^r x$.
The program compares all class masses at every date.

Only the prefix duration is cut off. At depth $j$ the
factor $2^{-g}$ depends on the gap modulo $P=2\cdot3^{j-1}$.
For $1\le r\le P$ the probability of its gap class is
$3\cdot4^{P-r}/(4^P-1)$. Summing this recursion computes
the tail law through depth $n$. The program clears these
denominators and the common prefix denominator $4^B$.

The controls include the empty path, the visit from three,
the shift at seven, and the different outcomes at five.
These checks give neither an estimate for the omitted
durations nor a test of the exponential error bound.
