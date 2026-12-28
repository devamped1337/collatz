---
name: theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence
desc: |
  Enumerates all residues to a finite date for a family of five
  maps. Checks that partitions coarsen, that each restarted
  family reproduces the original paths, and that the count behind
  the constant grows with the restart date. The printed scaled
  probabilities are observations and prove nothing.
tags: []
sources: []
created: 2026-12-24T10:36:37Z
updated: 2026-12-24T13:14:23Z
---

# theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence

[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|..]]

[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/evidence/main.py
~~~

Allow two minutes. With `--quick` the dates are smaller and the run
takes a few seconds. The checks use exact integers and fractions. Only
the printed estimates use random numbers, from a fixed seed.

**What is checked.** The family is $x$, $x+1$, $x+3$, $3x+2$, $3x-1$. The
program follows it from every residue modulo $2^{13}$ and records the
partition at every date. These are the finite steps of the
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_proof|proof]].

* The partition through date 8 depends on the residue modulo $2^8$
  only, partitions only coarsen, and an earlier partition that differs
  from the final one has more blocks.
* At $t=2,5,8$ the sites are $3^PV+c$ with the stated $P$ and $c$.
  Choose one map from each block on each residue with at least three
  blocks. The restarted family then has the same number of survivors,
  with the same sorted counts, as the original family. This also holds
  after the restart from the site of least count. The elementary bound
  for the new intercepts holds.
* For each partition $Q$ with at least three blocks the number of
  residues with $\pi_t=\pi_n=Q$ does not decrease in $t$. For the family
  $x$, $x+1$, $3x+2$ and the partition into single maps it does not
  depend on $t$.

**What is printed.** For four consecutive starts and all partitions
into three classes together, the program prints at several dates $n$ an
estimate of $n^{3/2}$ times the probability and of $c_3$ times the mean
product of the count differences. By the theorem both have the same
limit. Both still grow at the largest date, and the first exceeds the
second there, so at these dates the numbers do not confirm the limit.
No check reads these numbers. The program does not test the limits or
the exponents.
