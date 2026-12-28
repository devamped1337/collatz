---
name: theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence
desc: |
  Test every coefficient in the shifted expansion on small
  cubes, the occupation formula and its mean, the label
  projection, and the excess at first visits.
tags: []
sources: []
created: 2026-12-26T11:25:05Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence

[[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/_index|..]]

[[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/evidence/main.py
```

Add `--quick` for smaller ranges. Both modes take a few seconds
or less and use integers and exact fractions.

For every even $n=2k$ from two through ten, every $0\le i<k$,
and every $a\bmod2^i$, check
[[theory/models_computation/tao_power_rate/L15525_moving_dyadic_centers/_proof|the proof, Section 2]]
before the bounded kernel approximation. Compare the formal
coefficients of $\ln3$ and of every $K(x/2^n)$, multiplying
by $2^n$ to clear denominators. On one side count by forward
iteration at the shifted starts. On the other build the
terminal sum on the smaller cube, add $m\binom nk\ln3$,
and fold each term in (8) at period $2^{i+j}$. Compare the
two forms of (8) on negative and nonnegative representatives
of each class. The quick run stops at $n=6$.

For even $n$ through 16, $0\le i<k$, $-k\le r\le k$, both
sites, and every $0\le l\le i$, compare the sum over assigned
dates with the final absolute distance formula for the walk.
Average the kernel loss over the actual translated sites,
testing both sampling rules when $i>0$. Also check every
word of lengths one through eight and every proper nonempty
prefix for $y=-17,-1,0,1,2,29$. Compute the label directly,
project by suffix weight, and recover the word by iteration
from its predicted residue. In quick mode the maximum walk
and word lengths are eight and four.

In both modes track starts one through 64 for 128 steps.
Require a visit to one, check the product bound through
that visit, and read the label from every visit to one or
two, including two before the first one.

These tests cover finite identities and sample paths.
They do not test cancellation estimates, limiting errors,
or the necessity assertion at positive depth ratios.
