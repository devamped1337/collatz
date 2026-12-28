---
name: theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/evidence
desc: |
  Check the strict rows, the partial summation, and signed
  tests on overlapping path segments using exact fractions.
tags: []
sources: []
created: 2026-12-26T08:31:40Z
updated: 2026-12-26T08:31:40Z
---

# theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/evidence

[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|..]]

[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses the project harness and exact integers and
fractions from the standard library.

For terminals $1\le v\le120$ and durations through ten, invert
strict arrivals at tilt $1/128$ by raising the comparison to
the power $128$. Check the all-even lower bound and equality
at multiples of three. Use the four starting sets $\{1\}$,
$\{2\}$, $\{3,5,27\}$, and $\{7,9,11,17\}$, discounting a
first visit after $j$ steps by $1/(1+j)$. This rational test
satisfies the same product inequality as the function in
[the proof](../_proof.md). Check the partial summation,
monotonicity, and error bound for every terminal and test.
The quick run uses terminals through 30 and duration five.

For dates $3\le n\le7$ use the segments from date $n$
through $2n-1$ of starts through 128 that miss one through
$2n$. Check their signed test by inverting every preimage
at the two dates and separately running all starts through
$4^n$ forward. Apply the common cutoff $2^n$ and compare
the sum with the bound from the largest positive entries.
The quick run stops at date five.

These are finite identities. The discount only tests partial
summation and the finite truncation. It does not test absorption
of the error, uniform strict tail estimates, limiting class
masses, or the existence of a path missing one forever.
