---
name: theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence
desc: |
  Decode the next block at every cut of a binary period.
  Compare three local expansions with the rational heights
  of forward and reversed multiplier paths.
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence

[[theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/_index|..]]

[[theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence/main.py --quick
~~~

Allow ten seconds. The program uses the shared tools and
exact integer and rational arithmetic.

For every binary input of length 14, or 8 in quick mode,
and every cut leaving a nonempty suffix, recover the
state by reversing the true endpoint and parities. Recover
the state residue separately starting from zero at the
last date and solving the same inverse branches modulo
the suffix modulus. Use the prefix and the odd multiplier
to decode the remaining input digits.

For $|u|,|v|\le5$, or at most two in quick mode, try all
three-step itineraries with $0,\ldots,|u|$ ones per step.
Compare the product of the three maximal local expansions
to the largest rational multiplier times the least common
denominator, computing the rational products in both
directions from one.

These check finite steps of the
[proof](../_proof.md). They do not sample an escaping
orbit or a large cycle. The splitting and the passage
to entropy rates require the analytic argument.
