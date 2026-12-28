---
name: research/models_computation/relaxed_paths
title: "Where may a relaxed Collatz path change the rule?"
desc: |
  Relaxed paths at prescribed heights and counts, the cost of
  a change, and what those quantities detect about ordinary orbits.
tags: []
sources: []
created: 2026-12-26T23:11:08Z
updated: 2026-12-27T01:18:07Z
---

# Where may a relaxed Collatz path change the rule?

[[research/models_computation/_index|..]]

[[research/models_computation/relaxed_paths/halving_interval|halving_interval]]: For fixed endpoints the possible halving counts eventually
form an interval with a computable upper end. The lower end
equals the elementary lower bound outside a set of density zero.

[[research/models_computation/relaxed_paths/high_departures|high_departures]]: The largest permitted height threshold for an ordinarily missed
target is the ordinary maximum. A bound on upward moves per
octave gives analogous criteria for sums of decreasing costs.

[[research/models_computation/relaxed_paths/initial_words|initial_words]]: Every legal beginning can occur exactly for starts entering
another cycle. In this case at every sufficiently late date
it admits exponentially many completions.

[[research/models_computation/relaxed_paths/interval_visits|interval_visits]]: At the entropy exponent, a logarithmic factor makes the
weighted sum of visits finite on distinct paths. A centered
walk with a moving lower boundary gives the estimate.

[[research/models_computation/relaxed_paths/limiting_ratios|limiting_ratios]]: If the ordinary orbit reaches the cutoff, the limiting
ratios of legal words fill a half-line. On every compact
interval in its interior all sufficiently large counts work.

[[research/models_computation/relaxed_paths/matching_words|matching_words]]: A visitor to one has eventually polynomially many matching
words. Other cycles and escape give exponential growth. A
cutoff on the sites of changes distinguishes the latter cases.

[[research/models_computation/relaxed_paths/period_prefixes|period_prefixes]]: A finite prefix can create exponential growth even with
a rigid repeating tail. A finite graph separates exponential
growth from eventual polynomials on residue classes.

[[research/models_computation/relaxed_paths/periodic_words|periodic_words]]: A binary block either has a unique match at every power or
has exponentially many at large powers. Finitely many simple
cycles decide which. One case uses signed reachability.

[[research/models_computation/relaxed_paths/prescribed_counts|prescribed_counts]]: A positive proportion of inputs admit paths at the prescribed
counts. With exponentially few exceptions, even an arbitrary
endpoint requires more than one change per 214 halvings.

[[research/models_computation/relaxed_paths/signed_offsets|signed_offsets]]: For either sign of the odd offset in 3x+q, a sign condition
and a finite congruence classify paths with unbounded upward
counts. This includes the relaxed maps 3x+1 and 3x-1.

[[research/models_computation/relaxed_paths/survival|survival]]: Sum the weights of relaxed paths from one that have yet to
return. Universal return gives a zero limit, escape alone a
positive finite one, and another cycle exponential growth.

[[research/models_computation/relaxed_paths/weighted_matches|weighted_matches]]: Maximize the weight of early changes over a growing finite set.
The limit separates convergence to one, escape alone, and the
existence of another cycle.

[[research/models_computation/relaxed_paths/word_substitutions|word_substitutions]]: A surplus of odd over even departures before the last zero
gives exponentially many legal words with the same counts and
affine map. The estimate allows a cutoff on changes.

***

At an odd integer take $3z+1$ as usual. At an even integer
choose between $z/2$ and $3z+1$. The
[[../library/astra_2026_relaxed_collatz_conjecture/_index|source and its verification record]]
give a sufficient condition on the counts of the two moves.
The following questions retain different restrictions on
this choice.

* [[research/models_computation/relaxed_paths/high_departures|How high can all changes be made?]]
  The ordinary maximum controls the answer. Comparing costs
  to one, five, and 85 separates ordinary visits to one,
  entry into other cycles, and escape.
* [[research/models_computation/relaxed_paths/signed_offsets|Which other offsets permit such paths?]]
  For $3z+q$ with $q$ odd, a sign condition, the power
  of three in the target, and a residue orbit suffice.
* [[research/models_computation/relaxed_paths/limiting_ratios|What if both counts are specified?]]
  Above a sharp limiting ratio every sufficiently large
  count pair in a fixed compact interval admits many words.
* [[research/models_computation/relaxed_paths/prescribed_counts|Can the number of changes also be small?]]
  At some prescribed counts even a free choice of endpoint
  typically requires a linear number of changes.
* [[research/models_computation/relaxed_paths/halving_interval|Which counts actually occur between fixed endpoints?]]
  For each sufficiently large upward count the possible
  halving counts form a complete interval.
* [[research/models_computation/relaxed_paths/matching_words|How many words reproduce the ordinary counts and endpoint?]]
  At a fixed start, the growth rate and a restriction on the
  sites of changes distinguish all three ordinary outcomes.
  [[research/models_computation/relaxed_paths/weighted_matches|A weighted version]] allows the start to vary.
* [[research/models_computation/relaxed_paths/initial_words|Can any prescribed beginning be completed to such a word?]]
  This property characterizes entry into another cycle.
* [[research/models_computation/relaxed_paths/periodic_words|Which repeating binary patterns admit more than one word?]]
  A finite test works even for a [[research/models_computation/relaxed_paths/period_prefixes|repeating tail after a prefix]].
* [[research/models_computation/relaxed_paths/survival|What can we detect by starting at one and discarding returns?]]
  A single sum of path weights tends to zero on universal
  visits, to a finite positive limit on escape alone, and
  grows exponentially if another cycle exists.

These are research arguments. None proves ordinary
reachability of one.
