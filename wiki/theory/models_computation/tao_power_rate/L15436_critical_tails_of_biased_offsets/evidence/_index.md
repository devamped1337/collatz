---
name: theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/evidence
desc: |
  Enumerate the cut and the two ladder parsings. Test the
  integer displacement on every small compatible pair.
tags: []
sources: []
created: 2026-12-26T08:08:29Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/evidence

[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/evidence/main.py
```

or add `--quick`. Each mode takes about a second or less.

Choose $x=1/\sqrt2$. All comparisons use integers. For every
nonempty bit word through length twelve, or eight in quick mode,
check that the maximum gives a record followed by a negative
walk. Compare successive maxima over positive dates of that
walk to first descents read from the right. For records check
$D(w)<12\cdot3^{d(w)}$, since $x>2/3$ gives $2/3^x<97/100$
in the geometric bound of [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_proof|the proof]].

Group the records by count and root residue. For each pair
with different first bits compare the predicted displacement
to both parity strings and final states by direct shortcut
iteration. The full run gives 216 records and six such pairs.
The shorter run gives 33 records and two pairs. These checks
do not test the decay of the meeting probabilities or any
infinite-tail assertion.
