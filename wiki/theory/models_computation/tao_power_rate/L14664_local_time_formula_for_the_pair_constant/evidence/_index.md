---
name: theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence
desc: |
  Exact enumeration checks the one-step relations of a pair,
  the two mean identities at the collapse date cut at a fixed
  date, and the example for two stopping times. The bound on
  departures after the collapse date is not checked.
tags: []
sources: []
created: 2026-12-24T10:39:31Z
updated: 2026-12-24T10:39:31Z
---

# theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence

[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|..]]

[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence/main.py
~~~

Allow one minute. With `--quick` the run takes a few seconds. The
program uses Python integers and fractions for the checks, floats for
printing only, and no external data. It checks:

* the transition of a pair $(a,I)$ under one bit against the two
  integer paths, and the two bounds for $|I|/3^a$ after one step;
* the inequality $\tfrac65\cdot\tfrac{16}{15}<\tfrac43$ behind the
  constant 5 in the collapse date;
* for seven pairs, by enumeration of all words, that the mean gap at
  the collapse date cut at a fixed date is the initial gap plus the
  mean number of departures from a tie, and that the mean square
  displacement of the signed gap is the mean number of moves;
* on the integer paths, that the digits before a date decide whether
  the gap changes there and that the two signs are equally frequent;
* the inequality for $\sqrt{x^2+t}$ on a rational grid;
* for ten choices of $n$ and $b$, the two bounds in the example
  that shows the exponents in clause (c) cannot be lowered.

The bound for departures after the collapse date and the limits of
infinitely many digits are in the [[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_proof|proof]] only.
