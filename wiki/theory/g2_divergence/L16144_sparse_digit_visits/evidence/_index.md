---
name: theory/g2_divergence/L16144_sparse_digit_visits/evidence
desc: |
  Test exponent recovery from additive terms, distinct ratio
  counts, a forced gap in a vanishing sum, and conversion of
  repeated words into sparse sums.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16144_sparse_digit_visits/evidence

[[theory/g2_divergence/L16144_sparse_digit_visits/_index|..]]

[[theory/g2_divergence/L16144_sparse_digit_visits/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16144_sparse_digit_visits/evidence/main.py
```

Allow a few seconds. The program uses exact Python integers,
fractions, and the shared checker. Add `--quick` for the shorter
ranges.

For [[theory/g2_divergence/L16144_sparse_digit_visits/_index|the endpoint comparisons]]
take $b=2,3,4,5,6$, $Q=1,2$, and
$(a,c)=(3,1),(3,-1),(5,5)$. Enumerate positive sums of at
most two signed powers with exponents through eight and retain
one shortest representation per value in this list. Compare
the initial site with each represented endpoint up to seven
steps later. Quick mode reduces both bounds to four.

For each initial term find a shortest vanishing part containing
it. Check nondegeneracy after normalization. In parts containing
an additive term, test exponent recovery when $b$ has an odd
prime factor. In the other parts, check the ratio and every
collision, including repeats at different dates in bases two
and four. The counts by base check coverage of both cases.

Independently insert a high digit above the explicit gap bound
at each tested step count, with $a=3$, $Q=1$, and two terms
at each end. Check that the highest term separates from the
additive correction. In bases three, five, and six compare
$1(01)^k1(10)^j$ with its six-term expansion for $0\le k,j<8$,
or below four in quick mode.

These finite checks do not verify the external solution bound,
reach the time threshold $N$, or test an infinite escaping orbit.
