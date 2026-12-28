---
name: theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/evidence
desc: |
  The one-step contraction of the intercept, the constancy of
  the mean count gap through date N, the quotient states of
  the four maps and a bound on word lengths are checked
  exactly on finite ranges. Seeded estimates of the constants
  are printed and not checked.
tags: []
sources: []
created: 2026-12-24T10:34:28Z
updated: 2026-12-24T10:34:28Z
---

# theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/evidence

[[theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_index|..]]

[[theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/evidence/main.py
~~~

Allow one minute. With `--quick` the ranges are smaller and the run
takes a few seconds. The checks use integers and rational numbers, with
square roots replaced by rational upper and lower bounds, and the
program needs no data.

It checks:

* the contraction (2) of the
  [[theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_proof|proof]]
  at every state $(a,I)$ with $0\le a\le7$ and $|I|\le1500$ other than
  $(0,0)$, and at 960 seeded states with intercepts of up to 120 digits;
* for $1\le N\le13$ and nine intercepts each, among them
  $-5\cdot3^N$ and $8\cdot3^N$, the mean count gap from $(N,I)$ is
  exactly $N$ at every date through $N$;
* the quotient states of the six pairs among
  $\mathrm{id},t^{2N},t^N,s^kt^N$, and the bound of the normalized
  intercepts by $|k|$, for $1\le N\le24$ and seven values of $k$;
* the inequalities $1/\ln2+4(2+\sqrt3)\le17$ and $17\ln2\le12$;
* for the 2929 elements of word length at most 8, an element of length
  $n$ has intercept at most $n3^n$ in absolute value. The translations
  by $2,4,8,16$ have lengths $2,4,6,8$.

The last lines print seeded estimates of the mean count gap less the
initial gap at date 4000, for $N=60$ and one odd $k$ of 160 bits. They
are about $23$ at $(0,k)$ and about $3$ or less at $(N,k)$,
$(N,-3^Nk)$ and $(N,0)$, with standard errors near $2$. These are
observations at one finite date. No check reads them, and no part of the
proof rests on them. The program computes no value of $L$, and it does
not test theorem `pair_absolute_gap` of the paper, on which clauses (b)
to (d) rest.
