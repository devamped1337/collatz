---
name: theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence
desc: |
  The halving identity is checked through 12 steps after the
  halvings on a grid of 36 shifts. The program also checks
  the mean logarithm and the comparison chain. It estimates
  the mean gap from tie departures for four 512-bit shifts.
tags: []
sources: []
created: 2026-12-24T10:39:31Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence

[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|..]]

[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence/main.py
~~~

Allow two minutes. With `--quick` the run takes a few seconds. The
program uses Python integers and fractions and no external data. It
checks:

* the sum of $|J_m(x+k)-J_m(x)|$ over $x$ modulo $2^m$ against the
  recursion of the pair $(0,k)$;
* for $k=2^vq$ on a grid of 36 shifts, that the mean gap at date $v+m$
  is the binomial average of the mean gaps at date $m$ for $3^bq$,
  for $0\le m\le12$ (through 8 with `--quick`);
* the identity $\mathbb E\log_2(3^B|q|)=\log_2|k|-\gamma v$ as an
  identity of integer powers;
* along every word of a fixed length, that the normalized intercept
  stays below the comparison chain.

The last lines estimate the mean gap at collapse for four shifts of
512 bits, from 4000 seeded runs each. They average the number of
departures from a tie before collapse. This has the same expectation
as the gap by L14664, though the two can differ on a single path.
All four estimates lie below $\sqrt{2H/(\gamma\pi)}$. No check reads
these estimates. The constant $C_\varepsilon$ in the claim is not
explicit, so no finite run can test clauses (b) and (c). They are in
the [[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_proof|proof]] only.
