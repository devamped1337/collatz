---
name: theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/evidence
desc: |
  Compare the record cut and both stopping tests with
  forward visits on finite positive integer trees. Check
  the distinct offsets at each duration and odd count.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/evidence

[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|..]]

[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/evidence/main.py
~~~

or add `--quick`. Both modes take about a second or less.
The program uses integers and exact rational numbers.

At $1,2,3,5,7,11,17$ enumerate all admitted inverse bit
words through duration twelve. The counts including the
empty word are $177,243,13,160,109,215,233$. Split at
each possible inverse record and append strict suffixes.
Compare the resulting sources, slopes, cut dates, and
multiplicities with the cuts obtained by minimizing the
tilted weight in forward order along each actual trajectory.

At thresholds $1/4,1/2,3/4$ test the cap in both orders
and compare first passage on odd words with (10) of the
[[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof|proof]].
For odd words check the offset against the terminal value
minus the source times the slope, and check distinctness
for each duration and gap count. Independently iterate all
positive starts through $512$ and compare all positive-time
visits in range, including repeats.

Quick mode takes duration seven and starts through $64$.
The corresponding word counts are $33,46,8,34,23,43,48$.
These checks test finite identities in the proof. They
do not test the asymptotic estimates, the infinite path
laws, the regularity assertion, or the dimension.
