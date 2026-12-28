---
name: theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence
desc: |
  Compare balanced words and actual paths, check reflection
  counts with and without the height condition, and factor
  strict arrivals at their first drop.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence

[[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with the shared tools.
The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/evidence/main.py --quick
~~~

The checks use integers throughout. For the notation
see [[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_index|the statement]]
and [[theory/models_computation/tao_power_rate/L15696_positive_suffixes_on_a_balanced_count/_proof|the proof]].

* At every even $n$ from 4 through 16, scan the entire
  period and independently decode the balanced words by
  inverting their affine numerators modulo $2^n$. Compare
  starts and final suffix heights exactly. Check the cut
  identity and odd multiplier bound on the trajectories.
* Check the reflection count for the last
  $\lfloor n^{1/3}\rfloor$ letters before requiring balance.
  For $A_n$ compare the count with
  $$
   \sum_{\substack{m/2<i\le m\\(2i-m)^{20}\ge n^9}}
    \left(\binom{m-1}{i-1}-\binom{m-1}i\right)
                  \binom{n-m}{n/2-i}.
  $$
  The difference counts suffixes by reflection after
  their first reversed step. The last factor balances
  the entire word.
* At $n=4,16$ the cutoff for $B_n$ is rational. Check
  every selected lift by direct iteration through that
  range and compare with the complete periods plus the
  last partial period. The larger test covers 15,724
  selected starts through 654,620. Print both sides of
  each split using $x3^{n/2}\le2^n$ for the lower side.
* For each target 1 through 24 and length 1 through 11,
  enumerate strict inverse paths. Compare first drops
  from forward iteration with all concatenations of a
  first drop and a strict remainder. Check uniqueness
  and compare tilted heights by sixteenth powers.
  There are 1,478 strict paths, with 357 first drops
  later than date one.

Quick mode ends the period checks at 12 and the inverse
checks at length 7. The finite samples have empty lower
selections and give no evidence for a nonzero limiting
density. These checks test identities in the argument,
without testing the uniform errors or either limit.
