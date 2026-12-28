---
name: theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence
desc: |
  Test affine restarts on binary prefixes, both signs on
  switched profiles, reflection of a killed walk and the
  occupation factor for a lazy walk of variance rate 1/2.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence

[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_index|..]]

[[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/main.py|main.py]]: ...

***

Run at repository root. Allow several seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/main.py --quick
~~~

Use $n=8$ in full mode and $5$ in quick mode.
The [[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof|proof]]
uses the following finite calculations.

- On all prefixes of depth $n+1$ compare $u$ with
  $u+1,3u,u/9,u/3-4/9,9u+7/9$. Check the word offset,
  ordered intercept after denominator clearance, signed
  gap sum and the remaining affine map through two further
  bits. Full mode checks 10,240 lifts, with 206 unmerged
  count ties and 417 mergers among the parent pairs.
- Try all profiles with $n$ free labels and constant tails
  zero on the left and one on the right. Test the section
  shift and both bounds on (8) at every integer shift
  through $n$ in absolute value, 8,704 comparisons.
- For a simple walk started from $1$ through $2n$ compare
  each surviving upper tail through $2n$ moves with an
  interval of the unrestricted law by reflection. There
  are 4,608 comparisons.
- For all $4^n$ paths with equally weighted options
  $-1,0,0,1$ per step, count pre-step visits to the running
  minimum. Full mode gives 306,508 visits and 76,627
  total units of decrease of the minimum. Each visit has
  conditional mean decrease $1/4$. This tests a discrete
  counterpart of the factor in §9.

These are exact finite tests. They do not establish
convergence or approximate the Hausdorff measure.
