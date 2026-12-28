---
name: theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/evidence
desc: |
  For every residue modulo 2^9 the program checks separation
  and translation of classes and invariance of trace counts on
  seven maps. It checks the cocycle relation on triples and
  the norm identity on pairs.
tags: []
sources: []
created: 2026-12-24T10:32:18Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/evidence

[[theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/_index|..]]

[[theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/evidence/main.py
~~~

Allow one minute. With `--quick` the date is 6 and the run takes a few
seconds. All arithmetic is exact, with rational numbers, and the
program needs no data.

For a family $S$ of seven maps, with degrees from $-1$ to $2$ and
intercepts such as $1/3$ and $-5/9$, the program forms the classes of
$S$ at date 9 from every residue $u$ modulo $2^9$: two maps are in one
class if their paths agree in site and adjusted odd count. It checks:

* a pair that has not coalesced is separated by exactly two classes and
  a pair that has coalesced by none;
* for four translations $\eta$, among them maps of negative degree and
  with denominators, the classes of $S$ at $\eta(u)$ are the classes of
  $S\eta$ at $u$ moved back by $\eta$, and $u\mapsto\eta(u)$ permutes
  the residues;
* the number of residues at which a given subset of $S$ is the trace of
  a class does not change when $S$ is replaced by $S\eta$.

For the same residues and each of the sixteen pairs of translations
the program checks $b(\eta\zeta)=b(\eta)+\pi(\eta)b(\zeta)$ on
the classes of $\{\mathrm{id},\eta^{-1},(\eta\zeta)^{-1}\}$. For
each $\eta$ the sum of $b(\eta)^2$ on the classes of
$\{\mathrm{id},\eta^{-1}\}$ over all residues is twice the number
of failures of the pair $\mathrm{id},\eta$.

These identities concern the classes at one finite date. They are the
finite-date counterparts of the invariance of the measure of
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
and of the cocycle relation and the norm in clause (a). The program
does not compute that measure. Clauses (b) and (c) are proved on the
[[theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/_proof|proof page]]
and are not tested.
