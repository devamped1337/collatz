---
name: theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence
desc: |
  Check word records across every cut, gap recovery,
  reflection and exact endpoint classes on a translated
  interval.
tags: []
sources: []
created: 2026-12-26T08:10:41Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence

[[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|..]]

[[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

Use integers only. For all $2^n$ words of length $n$ split
at each of the $n+1$ possible cuts. Check that combining the
two records of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]] gives the full record, with
$(h,L)=(0,0)$ and $(2,3)$. For each nonempty set of ones
recover the reversed positions from the high quotient,
low ternary digits and length. Compare counts by maximum
with reflection at all $n+1$ ceilings. Full mode takes
$n=12$ and checks $106496$ joins. Quick mode takes $n=8$
and checks $4608$.

Next use the interval $(113,113+2^{2d}+37]$. Compare
the direct count by class modulo nine, record and exact
site at date $d$ with a sum over the affine endpoint
progressions for all words. Removing the interval shift
while retaining the residue changes at most two endpoints
per word and class. There are ten changes in full mode
at $d=8$ and three in quick mode at $d=5$.

These checks concern finite word identities. They do not
test the entropy estimates or the stopped limiting laws.
