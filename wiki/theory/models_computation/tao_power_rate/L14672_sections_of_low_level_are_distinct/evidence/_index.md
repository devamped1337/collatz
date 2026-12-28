---
name: theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence
desc: |
  A search closes each of the 780 equalities of two sections
  under the rules of the proof and writes out a derivation. A
  separate routine checks every step of every derivation. The
  action on labels is compared with the map on integers.
tags: []
sources: []
created: 2026-12-24T10:42:38Z
updated: 2026-12-24T10:46:59Z
---

# theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence

[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_index|..]]

[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence/main.py
~~~

Allow one minute. With `--quick` only the 78 pairs of labels of
level at most two are treated, in a few seconds. The program uses
Python integers and the repository checker and reads no data.

The proof rests on this computation. It checks:

* the action of the five substitutions on labels against the
  shortcut map on integers, for levels at most 5 and
  $0\le n<24$. Lemma 1 of the
  [[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_proof|proof]]
  proves it in general;
* for each pair of different labels of level at most three, a
  derivation that ends at $(1,1)\sim(1,2)$ or at a pair treated
  earlier. The search and the check share only the list of the five
  substitutions. The check stores a label as a progression $An+s$ and finds the effect of a
  substitution by applying $T$ to two members of the progression;
* that all 780 pairs are reached;
* that the check rejects each copy of one derivation in which one
  label of one step has been altered.

The program prints the number of steps. The levels at which the
search closes a relation bound the search only. They are not part
of the claim. No instance of the claim itself can be tested on
$3x+1$, since no nonconstant invariant function of this map is
known. The control map $3x-1$ has such functions, and the
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/evidence/_index|evidence of L14559]]
checks that the 40 sections of its cycle labels are different.
