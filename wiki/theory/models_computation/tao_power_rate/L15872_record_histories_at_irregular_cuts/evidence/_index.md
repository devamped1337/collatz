---
name: theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence
desc: |
  Recover the two marks across a split and compare
  conditional digit statistics before and after revealing
  one gap. Test the ternary carry at every gap split.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence

[[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/_index|..]]

[[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
using the repository tools and Python integers and fractions.

For [[theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/_proof|the proof, Sections 1 and 3–4]],
use every binary word of lengths one through eight,
or through five in quick mode. For every cut, join
observations across the midpoint and across each split
in the leading zeros. Compare with measuring the two
pieces directly.

Use five and six independent gaps, or five in quick
mode, with probabilities $8,4,2,1$ divided by 15 on
$1,2,3,4$. Check the residue sum modulo $3^{p+1}$ for
every split of $p$ gaps. For digits $h=2,3$ condition on
the total, marks, and lower trits. Use the split argument
at digit $h$ with one right gap. Revealing that gap
leaves the statistic for digit $h-1$ on the left,
uncut if the cut is in the revealed gap and otherwise
with the cut shifted by the gap length. At every cut
compare the exact statistic with this upper bound
averaged over the gap and with the lower bound from
forgetting the cut. Test the uncut split too. Require
some strict upper bounds and some cuts whose statistic
lies strictly between the uncut value and one.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Mark comparisons | 11822 | 846 |
| Strict upper bounds | 49 | 14 |
| Intermediate cut statistics | 41 | 12 |

The finite gap distribution tests the split calculation.
It does not test the entropy estimate or any limit.
