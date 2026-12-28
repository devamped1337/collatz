---
name: theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence
desc: |
  Exact return-word and truncation examples, checks of the
  powers and constants, and the four-bit crossing test on
  ceiling rows. Three finite ranges use shortcut delays and
  two further ranges require separate delay hypotheses.
tags: []
sources: []
created: 2026-12-26T08:17:00Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence

[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|..]]

[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/main.py|main.py]]: ...

***

From the repository root run either command.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/main.py --quick
~~~

Allow a few seconds for either run. Both use exact integers
and fractions, the standard library and the repository's
evidence helpers.

## Return words and cycle counts

Test every binary word of positive weight at lengths one
through ten (through six in quick mode). Compute the return
quotient, follow the actual numerator dynamics and check
the parities, least lap, signs, denominators and row reduction.
Add the two denominator-five cycles with numerators starting
at 187 and 347. Both have least pair $(P,K)=(27,17)$. Their
six scaled crossings provide positive controls for the
four-bit test.

For each denominator compare the sum of truncated weights
to the integral (2) of the
[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_proof|proof]]
on these disjoint periodic sites, integrating over the exact
rational breakpoints. At $d=1/j$ for $j=2,4,8,16,32,64$,
test the contribution of each cycle for which the larger of
$2^P,3^K$ divided by the smaller is at least $j/(j-1)$.
This suffices for $|A|\ge d$ since
$-\ln(1-1/j)\ge1/j$. Some cycles with $|A|\ge d$ can lie
outside this sufficient test.

The scalar checks use integer powers for the entropy, word,
integral and explicit logarithm comparisons, and rational
arithmetic for the exponent substitutions. They do not
establish the logarithm inputs, the image estimate of L15440
or an asymptotic claim about all cycles.

## Four-bit test

The full run verifies (11) through $K<1636$. For $2\le K\le105$
and $3^K<2^P<4^K$ on the ceiling rows it enumerates all
crossings, checks the two floors and the odd count, and
follows every passing crossing through
$\lceil4\log_2 P\rceil$ steps. It computes this window as the
bit length of $P^4-1$. For $106\le K<1636$ it checks the
three neighbor pairs and computes the maximum shortcut
delay to the first 1 over positive starts below $2^{12}$,
$2^{15}$ and $2^{19}$. The maxima are $150,194,295$.
A delay exceeding the stated maximum would fail the check.
The quick mode stops direct crossing enumeration at $K=42$
and the delay calculation below $2^{12}$.

Both modes verify the bounds on all five intervals in the
table of Section 6 using rational logarithm intervals. For
$\ln((s+1)/(s-1))$ with $s=2,3$ use
$2\sum_{i=1,3,\ldots,99}1/(i s^i)$ with upper tail
$2/(101\cdot 2^{101}(1-1/4))$.

The two longer ranges are conditional. Both modes check the
threshold comparisons and the stated ordinary delay of the
individual record candidate. Neither mode recomputes the
40-bit census or establishes the candidate's record status.
