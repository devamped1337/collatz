---
name: theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence
desc: |
  Last-bit counts agree with the differentiated ballot identity
  and the multiplicity of strict records. All height comparisons
  use integer powers.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence

[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|..]]

[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence/main.py
```
or add `--quick`. Both modes take about a second with the
repository tools.

Let $N(n,k)$ count passing words of length $n$ and weight $k$,
including the empty word. In (1) of the
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_proof|local estimate]] cancel the common
Bernoulli weight and the length normalization. Compare
$$
 nN(n,k)=\sum_{\substack{1\le m\le n\\1\le j\le\min(k,m)\\3^j>2^m}}
 \binom mj N(n-m,k-j)
$$
with direct extension by the last bit through length 48, including
the zero rows. The remaining nonempty path must itself pass.
Consequently its height is strictly below the total when the
displayed test holds.

Independently count every strict record on every length-16 word,
including the starting record. At each length $n$ and weight $k$
the required multiplicity is $2^{16-n}N(n,k)$ by reversal. The
quick run reduces the two cutoffs to 24 and 10. These are exact
coefficient checks. They do not test a limit, a prime tail, or
regularity of the distribution.
