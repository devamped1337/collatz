---
name: theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence
desc: |
  Enumeration of all starts and all shifts of a dyadic shell
  checks the binomial law of the moves, the exact mean gap and
  the comparison for each shift. Integer powers check the
  entropy bound for the binomial sum.
tags: []
sources: []
created: 2026-12-24T10:39:31Z
updated: 2026-12-24T10:39:31Z
---

# theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence

[[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_index|..]]

[[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/evidence/main.py
~~~

Allow two minutes. With `--quick` the run takes a few seconds. The
program uses Python integers and fractions and no external data. For
small $w$ it follows $x$ and $x+k$ for $w$ steps, for every $x$ modulo
$2^w$ and every $k$ in $[2^w,2^{w+1})$. It checks:

* the number of moves is exactly binomial over all pairs $(x,k)$;
* the mean gap over all pairs is $w\binom{2w}w4^{-w}$;
* for each single $k$ and each $m\le w$, the mean gap is at least
  $\mathbb E|S_m|$ less the square root of $4m$ times the probability
  of fewer than $m$ moves;
* the two bounds for $\mathbb E|S_m|$;
* the entropy bound for the binomial sum at $\mu=\tfrac14$, by integer
  powers, and the sum over the shells.

It then prints the bound of clause (a) for the proportion of
exceptional shifts at some lengths. The constant $L(0,k)$ is a limit
and is not computed. The passage from the mean gap at date $w$ to
$L(0,k)$ is in the [[theory/models_computation/tao_power_rate/L14666_shifts_with_a_small_constant_are_rare/_proof|proof]].
