---
name: theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence
desc: |
  Enumeration of integers and residues checks the coalescence
  dates of the two triples and the finite form of the additive
  distances. A search over triples in a finite range finds a
  certificate of positive weight for every other split.
tags: []
sources: []
created: 2026-12-24T11:12:42Z
updated: 2026-12-24T11:12:57Z
---

# theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence

[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_index|..]]

[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence/main.py
~~~

Allow one minute. With `--quick` the ranges are smaller and the run
takes a few seconds. The program uses Python integers and the
repository checker. It reads no data and uses no random numbers.

**Dates.** For every integer $|v|\le2^{16}$ it checks clause (a): the
partner of $3v+1$ at date 1, and for $v\ne-1$ the date
$\nu_2(v+1)+2$ of the first coalescence among $v,3v+2,9v+8$ and that
$3v+2$ is in it. From $v=-1$ the three paths stay at $-1$ with
distinct counts through date 50.

**Residues.** For every residue modulo $2^{15}$ and every date
through 15 it checks that the outer two maps never coalesce while the
middle one is apart, that the first triple has three classes at date
0 only, and that the second has three classes at exactly two residues
modulo $2^j$ at each date $1\le j\le15$. At every date through 15 the
sum over all residues of the absolute count gap of the outer pair is
twice that of the first two maps. This is the finite form of the
equalities $L(2,4)=2L(1,1)$ and $L(2,8)=2L(1,2)$, which follow from
L14558 (e) and express weight zero in the two lists of clause (b).

**Four maps.** The split of $v,v+1$ against $3v+1,3v+4$ is crossed at
date 1 for both parities of $v$.

**Other triples.** The range is the $463203$ triples that contain the
identity and two other maps $3^av+I$ with $0\le a\le3$ and
$|I|\le120$. For each split the program looks for a rational point
that cuts it out in the sense of
[[theory/models_computation/tao_power_rate/L14658_splits_cut_out_by_the_basin_of_zero/_index|L14658]],
which proves positive weight. It finds one in all cases except the
splits isolating the middle map of $v,3v+1,9v+4$ and of
$v,3v+2,9v+8$. This is finite evidence for the second question in the
Roadmap of the claim. Every triple of integer maps is, up to
composition on the right in the affine group, one that contains the
identity and two integer maps of exponent $a\ge0$. By
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
such a composition keeps the weights.

Clause (d) and the statements for all dates rest on the
[[theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/_proof|proof]].
