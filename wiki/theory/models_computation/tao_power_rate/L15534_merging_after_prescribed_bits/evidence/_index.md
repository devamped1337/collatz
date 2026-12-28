---
name: theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence
desc: |
  Compare complete lifts with a shorter merger calculation
  followed by binomial weights. The count condition alone
  accepts additional lifts.
tags: []
sources: []
created: 2026-12-26T11:39:53Z
updated: 2026-12-26T11:55:17Z
---

# theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence

[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence/main.py
~~~

Add `--quick` for the smaller grid. Both modes use the
repository tools and exact integer arithmetic and take a
few seconds or less.

For the tests in [[theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/_index|L15534]]
the program removes $j$ prescribed bits, enumerates the next
$\ell$ bits, and weights each merger by the binomial counts
for the last $\ell$ steps. It compares the resulting numbers
for each $k$ with direct iteration on all $2^{2\ell}$ lifts.
It checks the marginal count distributions on every track,
the two extreme initial counts where claimed, and persistence
of each merger through $N$.

Full mode uses every $0\le j\le3$, $0\le u\le2$,
$1\le\ell\le4$, and every class modulo $2^j$. Quick mode
reduces each upper limit by one. The 180 cases in full mode
give 15,300 lifts with multiplicity, 228 passing the merger
test and 785 the final count test for some $k$. In quick mode
these numbers are 42, 1,176, 8, and 69.

Both modes include two additional cases with $r=1996$,
$u=1$, and $\ell=4$. At $j=13$ the tests accept 16 and
33 lifts at $k=10$. At $j=17$ the merger has already occurred
with adjusted count eight. Both tests give the full binomial
row shifted by eight.

These examples check finite identities. They do not certify
the range of the asymptotic bounds.
