---
name: theory/g2_divergence/L16211_meetings_on_specified_rises/evidence
desc: |
  Reconstruct the four odd trees, certify completeness by
  checking the excursions above the cutoff, and verify
  every visitor's time, peak, and affine coefficients.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16211_meetings_on_specified_rises/evidence

[[theory/g2_divergence/L16211_meetings_on_specified_rises/_index|..]]

[[theory/g2_divergence/L16211_meetings_on_specified_rises/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16211_meetings_on_specified_rises/evidence/main.py
~~~

Allow several minutes on one core. The program runs the
[odd path and slope check](../../../../../paper/checks/meetings.py)
and compiles the [tree and excursion check](../../../../../paper/checks/meetings.cpp)
in a temporary directory using C++20 with unsigned 128-bit
integers. No input files beyond those programs are needed.

With `--quick` the program checks every word and slope obtained
below the peak bound in a few seconds but omits the forward
verification of completeness. The default checks both halves
and fails if any search truncates. Compare the exact counts
and the meaning of a skipped block with the
[[theory/g2_divergence/L16211_meetings_on_specified_rises/_proof|proof]].
The programs give the finite data. The density conclusion
uses the separate transfer theorem.
