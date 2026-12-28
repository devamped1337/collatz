---
name: theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence
desc: |
  Compare the row convolution and two clock sums with direct
  counts. Check the centered products and their leading
  Hermite coefficients by rational arithmetic.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence

[[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_index|..]]

[[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence/main.py|main.py]]: ...

***

Run at the repository root with the repository tools.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence/main.py --quick
```

Both modes take about a second and use integers and exact fractions.
Full mode takes roots $1$ through $27$ and all depths through $12$.
Quick mode takes $1$ through $9$ and depths through $6$. Compare
the count convolution (7) with direct full inverse paths at each
odd count. The increments use the leaf class two modulo three.
Check the clock sums at $p=1/6,1/4$ for $a=0,1$ and the centered
recurrence (10) at all proportions of each length at least two.

For $s=5,10$ take $p=1/s$, $c=2,3$ respectively, and
$$
 H=s^2 n^2,\qquad j=sn^2+cng,\qquad g\in\{-2,0,1,3\}.
$$
Then $\sqrt{Hpq}=cn$ and $(j-pH)/\sqrt{Hpq}=g$. By the binomial
formula the coefficient of $z^d$ in
$(1+qz)^j(1-pz)^{H-j}$ is a polynomial in $n$ of degree at most
$2d$. Using $n=1,\ldots,2d+1$, check that all $d$th forward
differences are $c^d\operatorname{He}_d(g)$. This tests the leading
coefficient of the centered product, including at roots of the
polynomial, for $1\le d\le8$ in full mode and through four in
quick mode.

These are checks of finite identities in the [proof](../_proof.md)
and [coefficient calculation](../sharpness.md). They do not
establish the asymptotics, the input on residue errors, or
uniformity in all roots and biases.
