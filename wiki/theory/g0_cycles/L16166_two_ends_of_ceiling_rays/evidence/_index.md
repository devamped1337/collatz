---
name: theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence
desc: |
  Check the two-ended charge, word injection and moving barriers
  on rational laps, and the constants for both denominator sums.
tags: []
sources: []
created: 2026-12-27T10:47:33Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence

[[theory/g0_cycles/L16166_two_ends_of_ceiling_rays/_index|..]]

[[theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence/main.py
~~~

Allow a few seconds. The program uses the repository checker,
Python integers and exact fractions, with the arithmetic from
`L16164_height_and_mechanical_edits/evidence/util/ceiling_words.py`
in this area.

**Shells.** Use the 201 primitive ceiling necklaces with one to
eight odd departures. For each $20\le p\le40$ also take the word
beginning with all $p$ ones and the word obtained by switching
the last one with the following zero. Both have length
$S=\lceil p\log_2 3\rceil$. Solve the cyclic equation and
choose the dyadic $u$ with $u/2<(2^S-3^p)/3^p\le u$.

For each odd numerator $v_i$, check that its date shifted by
$n_i=\lfloor\log_2 v_i\rfloor$ is distinct modulo the lap.
Check the uniqueness of the length-$n_i$ word at fixed denominator
across the entire sample. Sum the debits from both ends with
exact fractions and test retention of at least half the odd
reciprocal mass. For $S\ge32$ test the moving barrier at every
prefix of every word with positive remainder. Raising to the
power 32 clears the fractional exponent.

**Constants.** Integer powers test the entropy and tilt endpoints.
Rational comparisons check the constants for stopping, the
geometric sums, pooling the shells and summing over denominators.
With `--quick` keep the same constants, take the primitive
necklaces through four odd departures and use only $p=20$
for the longer examples.

These finite cases do not prove the walk inequalities or
the infinite sums. The estimates allow integer returns.
