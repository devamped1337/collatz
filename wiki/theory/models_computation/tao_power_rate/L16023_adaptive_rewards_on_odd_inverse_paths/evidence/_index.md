---
name: theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence
desc: |
  Enumerate inverse gap lists and compare their binary
  weights with forward counts. On a finite tree compare
  two ways to pay for the leaves, retain paths with enough
  credit, and test conservation and the budget.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence

[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence/main.py
```
or add `--quick`. Both modes use integers and exact fractions
and take a few seconds or less.

For $q=3,5,9,15$ enumerate every list of $d=1,2,3$ positive
gaps of total at most ten. The quick bounds are two and six.
For each list test all odd sites in a period $2\cdot3^d q$.
Check the unique admission class modulo $3^d$, the fixed
binary class of the inverse modulo $2^d$, and the complete
uniform distribution of that inverse modulo $q$.
This includes the loop, as in
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|the periodic average (8)]].

Compare the binary weights of all retained lists to direct
iteration on every odd class modulo $2^{11}$, or $2^7$ in
quick mode, keeping the same bound on the total gap.

| Mode | Gaps | Lists per modulus | Retained starts |
| --- | ---: | ---: | ---: |
| Full | 1 | 10 | 1023 |
| Full | 2 | 45 | 1013 |
| Full | 3 | 120 | 968 |
| Quick | 1 | 6 | 63 |
| Quick | 2 | 15 | 57 |

For the path test delete the loop. Grow the odd tree to
depth six at gap limit nine, or depth four at gap limit
eight. Give unit children probabilities proportional to
their ranks in increasing gap order. For $x$ at depth
$i\ge1$ take its ancestor $v$ at depth $\lfloor(i-1)/2\rfloor$.
The reward is $((\lfloor x/2\rfloor+v)\bmod30)/29$.
Set the root reward to zero.

At every earlier unit compare the conditional expected
payment on rays to the direct reciprocal sum of the
descendants' rewards divided by that unit's probability.
At price $1/3$ use the midpoint of the smallest and
largest required initial credits over all terminal paths.
Test conservation and the charged amount at every unit
above the terminal level after retaining solvent paths.

| Mode | Terminal unit paths | Retained | Conditional comparisons |
| --- | ---: | ---: | ---: |
| Full | 462 | 96 | 347 |
| Quick | 38 | 11 | 34 |

The finite law is chosen to test the identities. These
checks do not compute the limiting flow, test the almost
sure limit, or establish the infinite supremum.
