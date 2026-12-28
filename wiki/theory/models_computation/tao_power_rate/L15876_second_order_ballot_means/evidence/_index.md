---
name: theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence
desc: |
  Check the negative gap throughout initial intervals,
  the first tilted minimum after one odd departure, and
  the late pair of scores against the decreasing map.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence

[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_index|..]]

[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence/main.py
```
or add `--quick`. Both modes take about a second and use
integer arithmetic.

For each $1\le p\le52$, check the crossing of the barrier
from $-x$ at every $1\le x<2^{\gamma(p+1)}$. The upper
endpoint is irrational for odd $p+1$ and nonintegral for
even $p+1$. Squaring and using the integer square root
gives all 15236 cases. Quick mode stops at 32 with 835 cases.

For each positive start through 2048, or 256 in quick
mode, require a visit to one within 512 steps. Compare
tilted values by raising to power 128. Check the fertility
of the head after the first odd departure and when the
two minimizing dates differ. On odd starts reaching the
ordinary minimum later, check the strict arrival inequalities.
Compare the score pair one and two steps past arrival with
the terminal exponent computed by the decreasing map.

Split the score just after the first odd departure and
at the restricted minimum. Try the maximum excess through
each cut and the whole-path maximum as initial allowances.
Test the cut date, the later of cut and arrival, and two
and three steps past arrival. Check the centered split,
including killed continuations, and the phase formula
after arrival at the full allowance. In this sample the
additional cut at the first odd step supplies the killed
cases. These tests establish no limit or bound on delays
outside the sample.
