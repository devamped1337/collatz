---
name: theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence
desc: |
  Compare the mixed phase under every adjacent exchange with the
  full carry. Test the backward correction recurrence and the
  dyadic lift of an odd arrival on partial progression blocks.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence

[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|..]]

[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/evidence/main.py --quick
```
Both modes take about a second or less.

Use exact integers and rational numbers in
[[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_proof|Sections 1, 2, and 4 of the proof]].
For each length one through seven, or through four with
`--quick`, use all words. The phase tests include either
frequency zero, a shared denominator, and a prime power.
They compare every change from $10$ to $01$ with the separately
computed character of the whole carry. Backward tests include
a proposed total of zero, which allows negative ranks.

The progression test requires an odd endpoint followed by
an even bit. It compares enumeration from the starts with the
indices obtained by lifting words for steps $2q3^K$, with
$q=1,5,25,35$ and $K=0,1$. Neither mode tests decay of the
character sum, the level of distribution, or a limiting law.
