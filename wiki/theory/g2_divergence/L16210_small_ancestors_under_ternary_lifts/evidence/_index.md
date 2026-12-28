---
name: theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence
desc: |
  Test all words of up to five letters with exponents
  one to four at sixteen odd targets. Include periodic
  arrivals on the boundary.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence

[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_index|..]]

[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence/main.py
~~~

Allow a second. For each $K$ through five, test the inverse
words at the odd targets up to 31 and their translates by
$2\cdot 3^K$. Compare legality through $K$ and residues modulo
six up to $K-1$. Check each legal copy by forward iteration.
At the cutoff $C=16/9$ the word $(2,2)$ ending at one has
slope exactly $C$ and copies to the path $97,73,55$.
The example $S(9)=7$ explains why the final division by
three can change eligibility. The limiting law needs the
[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof|proof]].
