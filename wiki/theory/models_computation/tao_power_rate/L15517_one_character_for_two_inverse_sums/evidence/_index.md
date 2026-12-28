---
name: theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/evidence
desc: |
  Compute rational endpoint rows using shortcuts and odd
  returns. Check the direction of the sign at three and
  the equality of durations after a balanced meeting.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/evidence

[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|..]]

[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/evidence/main.py
```
or add `--quick`. Each mode takes about a second or less
and uses integers and rational numbers.

The full check uses odd inputs through $127$ at depths
one through ten. Quick mode uses inputs through $31$ at
depths one through four. One calculation uses odd returns
and the sign of the input. Another multiplies the individual
corrections on shortcut paths and uses the sign of that
rational product. Check the positive rows, the common
phase at each endpoint, and the period test. In this
sample the only short-period endpoint is one.

At depth two on odd inputs through $15$, the positive
and signed squares on list one are respectively
$545836/12006225$ and $1784672/12006225$. On list two
with one included they are $98596/38025$ and $135424/38025$.
Deleting one leaves list one unchanged and empties list two.

For $x$ odd through $2047$ there are $245$ pairs $3x,3x+1$
meeting with equal counts by shortcut date $20$. Quick
mode has $24$ through $255$. Test two subsequent durations
for each meeting. The comparison with $x=1$ also checks
that equal endpoints alone do not suffice. The
[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_proof|character proof]] requires the density
estimate, which these counts do not test. No sample
verifies attainment of a leading constant.
