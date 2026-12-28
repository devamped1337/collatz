---
name: theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence
desc: |
  Check both adjustable gaps by actual shortcut orbits.
  At exact binary cutoffs build paths through one and
  check the final deficit and every prefix.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence

[[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/_index|..]]

[[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence/main.py
```
or add `--quick`. Both modes use only integer arithmetic
and take a few seconds or less.

For the final two inverse gaps of
[[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/_proof|L15868 §3]]
test all odd $1\le z\le53$ prime to three, representing
every unit class modulo 27. At each $19\le D\le54$
check uniqueness of the split in the stated range, the
source unit test, and both forward odd returns. Quick
mode stops at $D=36$. This gives 648 pairs in full mode
and 324 in quick mode.

Use $X=2^B$ for $B=72,75,\ldots,99$ in full mode and
$B=72,75,78$ in quick mode. Compute $N$ by the last
integer $n$ with $4^n\le X^2 3^n$. At each cutoff take
the first five heights at least $B-12$ of parity $N$.
For $y=1$ choose the first suffix duration in (4) and
build the first $j-2$ inverse gaps by taking the shortest
gap leading to an odd unit, requiring at least four steps
at one. Use the adjustable pair for the rest and prepend
two halvings. Check the source bound, the prescribed
visit and count, the endpoint after the suffix, the
final deficit, and the running barrier on all 50 paths,
or 15 in quick mode.

The examples test the duration adjustment. They do not
sample the entropy construction, estimate the asymptotic
rate, or test a hypothetical extra cycle.
