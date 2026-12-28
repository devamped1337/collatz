---
name: theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/evidence
desc: |
  Compare signed measures at every mark and label by direct
  iteration, by tilted cuts and at the box boundary. Check
  the first crossing intervals of the parity words.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/evidence

[[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_index|..]]

[[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

At each $B=9,17,32,81,243$ compare the exact signed
difference of consecutive rows for $1\le n\le5$ in the
[[theory/models_computation/tao_power_rate/L15451_marks_at_the_first_exit_from_a_box/_proof|proof]].
One calculation starts with $x\le B2^j$ at each date $j$.
A second enumerates suffixes from their candidate minima,
then takes the difference of strict inverse prefixes.
Compare $2^i(T^iv)^{128}$ with $v^{128}$ in integers,
reserving ties for the earlier site. A third calculation
enumerates inverse paths from the incoming and outgoing
boundaries. The comparison uses the full signed tables of
rational masses by label and product, so it includes every
threshold. Separately check the corrected weight at each
boundary site against the ternary recursion.

For first exits through step ten compare iteration from the
octave with a count from the affine intervals of all words.
At a given word its final numerator being divisible by the
denominator $2^j$ fixes the starting class. Record the date,
label and exact $B(1-D_B)$ with weight $1/(2y)$. The tables
have respectively $2,6,7,21,65$ atoms. Quick mode uses
$B=9,32$, signed differences through date three and first
exits through date six, giving $2,7$ atoms.

The examples $5$ and $7$ at $B=9$ distinguish a cycle label
with zero mark from an exit above the box even though the
latter orbit also reaches one. These checks do not estimate
the limiting error or decide escape.
