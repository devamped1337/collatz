---
name: theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence
desc: |
  Ties, distinct images, and the failure of a
  lower estimate on translated intervals.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence

[[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_index|..]]

[[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence/main.py
~~~

Allow two seconds. On finite odd runs, the checker takes
the last minimum of a potential with ties, tests the
subsequent path, and checks the count of distinct starts.
It also tests the interval example by comparing the two heights directly.

The limits require the [[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_proof|proof]].
