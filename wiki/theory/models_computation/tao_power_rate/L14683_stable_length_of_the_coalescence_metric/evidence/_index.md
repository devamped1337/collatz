---
name: theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/evidence
desc: |
  For eight shifts in Z[1/3] the mean absolute count gap over
  blocks of multiples equals the mean absolute difference of
  two independent binomial variables exactly. The same holds
  for intercepts k/3^n in the unit interval.
tags: []
sources: []
created: 2026-12-24T10:30:55Z
updated: 2026-12-24T10:30:55Z
---

# theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/evidence

[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_index|..]]

[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/evidence/main.py
~~~

Allow one minute. With `--quick` the blocks have length at most $2^5$ and the run
takes a few seconds. All arithmetic is exact, with rational numbers,
and the program needs no data.

It checks:

* for $r=1,-3,6,12,1/3,-5/9,2/27,20/9$ and $1\le w\le8$, the mean of
  the absolute count gap of $u$ and $u+nr$ at date $\nu_2(r)+w$, over
  three blocks of $2^w$ consecutive $n$ and over $u$, is exactly
  $w\binom{2w}w4^{-w}$. For $w\le4$ this is repeated by following both
  paths;
* the same mean for the intercepts $k/3^n$ with $0\le k<2^w\le3^n$, for
  $(w,n)=(4,3),(6,4),(8,6),(10,7)$;
* the closed form of the binomial mean and the bound by
  $\frac12\sqrt w$ for $1\le w\le200$;
* the intercept of the powers of three maps after conjugation by a
  power of $3x$, and the conjugation of $3x$ by $x+k$.

These are equation (4) of the
[[theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/_proof|proof]]
and its elementary steps. The program computes no value of $L$ and does
not test the limits in (a) and (c) or the upper bounds, which rest on a
theorem of the paper.
