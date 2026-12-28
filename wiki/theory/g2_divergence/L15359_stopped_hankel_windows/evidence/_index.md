---
name: theory/g2_divergence/L15359_stopped_hankel_windows/evidence
desc: |
  Enumerate the legal starts under each cap, find the terminal
  pivots and check the orders and the five-column comparisons.
created: 2026-12-26T05:32:42Z
updated: 2026-12-26T05:32:42Z
---

# theory/g2_divergence/L15359_stopped_hankel_windows/evidence

[[theory/g2_divergence/L15359_stopped_hankel_windows/_index|..]]

[[theory/g2_divergence/L15359_stopped_hankel_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root with the evidence dependencies installed.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15359_stopped_hankel_windows/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15359_stopped_hankel_windows/evidence/main.py --quick
~~~

Allow a few minutes and 1 GiB for the full run and seconds for
the quick run. The program needs NumPy and uses signed 64-bit
array arithmetic for the rounded subset sums, with unbounded
Python integers for exact reconstruction. It uses no input files.

Both modes check the $5/4$ example and the effect of reading past
termination. They count by first illegal digit through $d=5$
for both bases. A separate count by last one covers $d\le7$
in full mode and $d\le4$ in quick mode. These are finite checks
of the steps in the probability proof.

Full mode enumerates the native lists through $n=48$ and verifies
the terminal rows, the two minima at 48 and the six-row rank
histogram. It checks 990 ratios and 235 additional rank deficiencies,
including the exact minimum ratio on the shorter range and every
minimizer. Quick mode stops at $n=18$, checking 105 ratios and
85 additional deficiencies. Direct digit lifting and the split
subset sums must agree at depths 16 through 20 in full mode and
16 through 18 in quick mode.

The [proof](../_proof.md) justifies the rounded search, the omitted
rows and the law for all sizes. No finite sample checks the proposed
doubling for all orders.
