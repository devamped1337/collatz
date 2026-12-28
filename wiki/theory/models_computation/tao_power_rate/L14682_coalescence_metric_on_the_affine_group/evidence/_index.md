---
name: theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/evidence
desc: |
  Exact enumeration on eight maps with negative degrees and
  intercepts outside the integers checks the quotient state,
  right invariance, the triangle property and negative type
  at every date through 9. The stopped trees of 810 states
  are built in full.
tags: []
sources: []
created: 2026-12-24T10:28:28Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/evidence

[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|..]]

[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/evidence/main.py
~~~

Allow one minute. With `--quick` the enumeration stops at date 6 and
the run takes a few seconds. All arithmetic is exact, with rational
numbers, and the program needs no data.

It checks:

* for 810 states $(a,p/3^n)$ with $0\le a\le4$, $1\le n\le3$ and
  $|p|\le40$ prime to three, the tree of successors stopped at
  integral intercepts is finite, its weights have sum one, and at the
  root at most one successor keeps the denominator. The deepest tree
  has depth 28. The leaves of $(0,1/3)$ are $(1,0)$ and $(1,1)$;
* the finite sums over the leaves give the failure count and the sum
  of the absolute count gaps at date 14 for a smaller grid;
* for the 28 pairs of a family of eight maps, with degrees from $-2$
  to $2$ and intercepts such as $1/3$ and $-5/9$, both paths are
  followed from every residue modulo $2^9$. The failure counts and gap
  sums at every date equal those that the one-step relations give at
  the quotient state. At equal degrees the inverse translations have
  the same failure count at date 9;
* right composition with four further maps, three of them outside the
  monoid, keeps the failure counts;
* agreement of two pairs gives agreement of the third at every
  residue, and the counts satisfy the negative-type inequality with
  weights $(1,1,-1,-1)$ on every four of the maps;
* agreement through date 7 depends on the residue modulo $2^7$ only;
* the mean gap is nondecreasing through date 11 at the states
  $(a,p/3^n)$ other than $(0,0)$ with $0\le a\le3$, $0\le n\le2$,
  and $|p|\le9$. The program checks the lower bounds of (d) at
  dates 0 through 10, for $a=0$ only after the first differing digit.

These are the finite-time forms of clauses (a), (c) and (d), and of
three properties of $d$ that
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]]
proves: right invariance, the triangle inequality and negative type.
The
[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_proof|proof]]
passes to the limits; the program does not, and it computes no value
of $L$.
