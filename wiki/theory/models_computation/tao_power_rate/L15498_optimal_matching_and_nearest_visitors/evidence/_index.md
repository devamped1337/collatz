---
name: theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/evidence
desc: |
  Compare each aligned block capacity to the mass in a single
  coupling. Check the word bijection, first contraction bounds,
  reversed ternary offsets and the entropy signs by integers.
tags: []
sources: []
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/evidence

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|..]]

[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/evidence/main.py|main.py]]: ...

***

From the repository root with the project environment, run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/evidence/main.py
```
or append `--quick`. Both modes take less than a second here.
The program uses Python integers and the repository checker.

For every nonconstant binary labeling of $n$ sites, let $k$
be the number of ones. Give each one mass $n-k$ and each zero
mass $k$. Construct the [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_proof|coupling]] once by
matching unused masses in dyadic blocks. Test its final mass
in each block against the smaller of the two original masses
there. Include shortened final blocks and stop at the first
level containing all sites.

For each length $t$, run every start $y$ in $[[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/windows|2^t,2^{t+1})$.
Check that all parity words occur, and compare the direct
iterate with the reversed-word numerator and the circle
congruence of [the window argument]]. At every
first crossing of a positive integral width exponent $L$, use
integer comparisons to check the offset bound and (8) for
$x=y-2^L+1$, the largest displacement. The coverage is

| Mode | Sites | Assignment and level pairs | Bits | Words | First crossings |
| --- | --- | --- | --- | --- | --- |
| Quick | 2 to 7 | 936 | 1 to 8 | 510 | 941 |
| Full | 2 to 10 | 9612 | 1 to 12 | 8190 | 22830 |

Both modes bracket $q_*$ between $6090/10000$ and $6091/10000$.
At $q=k/n$ the sign of $H(q)-q\log_2 3$ is the sign of
$n^n-(3k)^k(n-k)^{n-k}$. Check also $3^k<2^n$ at both endpoints.

These tests cover finite reductions. They do not check the
distributional limits, imported theorems or the existence of
a start missing one.
