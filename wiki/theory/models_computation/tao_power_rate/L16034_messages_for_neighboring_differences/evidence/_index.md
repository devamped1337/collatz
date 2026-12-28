---
name: theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence
desc: |
  Check four rows through a common stopping time.
  Test the late lifts, the six unsigned products,
  and all binary partitions for short threshold tests.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence

[[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_index|..]]

[[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence/main.py|main.py]]: ...

***

From the repository root run
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/evidence/main.py
~~~
Allow a few seconds. The program uses the shared
checker, exact Python integers, and rational arithmetic.
For [[theory/models_computation/tao_power_rate/L16034_messages_for_neighboring_differences/_index|L16034]]
it tests the following finite steps.

For each $u$ from one through six, or through five
with `--quick`, take all unordered pairs of different
nonwrap words with the same two prefix counts and
nonzero gap. Stop at the first within-pair count tie
or the end of $u$ further dates. Sum the squared
contrast of gaps and the signed combination of six
move counts over all suffixes and compare, as in (10)
of [the proof](../_proof.md). The counts of word
pairs are $0,0,2,3,15,42$ by successive cut lengths.

At the same lengths take $B=8u$, all $2^u+1$ low
inputs including the wrap endpoint, and the first
$2^u$ high words of the octave. Compare the lifted
sites computed directly and from the prefix record at
indices $u$ through $u+8$. Check the six-product test
on all $144$ ordered pairs from the eleven live words
of length eight and the zero word.

For $B=5u$ sum the products of two signed threshold
contrasts over every threshold and compare with the
four absolute count differences in
[the prediction argument](../prediction.md).
Use every high word in its octave. Optimize over all
bit partitions of surviving words up to complementation.

| Cut | Surviving words | Fraction attained by the sign bit and optimal |
| --- | ---: | ---: |
| 1 | 2 | $1$ |
| 2 | 4 | $1175/2292$ |
| 3 | 7 | $142789/327228$ |

Quick mode omits the last row. Both modes also check
the integer bounds on $\rho$ and two rational
inequalities in the kernel tail calculation.

These checks do not establish the limit law, message
costs, or asymptotic optima. They make no assumption
that there is a positive integer missing one.
