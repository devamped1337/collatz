---
name: theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence
desc: |
  Test every reference phase on small words, scan eight pairs
  of costs and compare prefixes across denominator classes.
tags: []
sources: []
created: 2026-12-27T11:49:38Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence

[[theory/g0_cycles/L16193_phase_edits_and_rational_counts/_index|..]]

[[theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence/main.py
~~~

Allow a few seconds. Use integers, exact fractions and the shared
word routines in
[[theory/g0_cycles/L16191_spread_from_eight_sums/evidence/_index|the spread checks]].

**Phases and costs.** Take every binary necklace with $1\le p\le8$
ones and length $S$ equal to the bit length of $3^p$. Include
powers. With `--quick` stop at five ones. The full census gives
204 necklaces and 2,410 choices of reference phase, counting
repeated phases. Against each rotated mechanical reference,
compute edit cost by the minimum over deleting, inserting or
pairing the final bits of two prefixes. For exchange bounds use
the sum of distances of prefix count differences from their
median. This tests the necessary flow bound without constructing
an exchange sequence.

Check the numerator change for each internal $10$ to $01$
swap in the least rotation. Test both boundary conventions for
convergent blocks and the full denominator of the coprime
mechanical base. For primitive words check visibility of
distinct labels, the incoming gap test, variation in phase
order and distance to a neighboring shift. Test the local
mismatch and growth bounds for one copy of the phase grid.

In both modes scan costs from zero for all eight pairs
$(S,p)$ in the proof. Use $q=1$ and compute the visibility
parameter by integer comparisons. At each exchange cost $K$
maximize the allowed length over every integer depth from
zero to $\lfloor\sqrt K\rfloor$. Compare the first surviving
costs with the table, including 199 edits and 592 exchanges
at $(24727,15601)$. These are necessary bounds only.

**Rational counts.** For every marked primitive site solve the
rotated return $x$ of reduced denominator $q$. Let $Q$ be the
least power of two at least $q$. Pool the length
$\lfloor\log_2(Q^2x)\rfloor$ prefixes by $Q$, including their
length in the comparison. All 2,386 full-mode keys must be
distinct. Check injectivity of the shifted odd dates and the
half-mass inequality after debiting both ends of each window.

Use integer powers for the entropy and tilt comparisons.
Check the constants for the moving boundary, stopping estimate,
two ends and geometric sums over denominator scales. These
finite checks do not prove the walk estimates, the asymptotic
costs or the infinite weighted counts.
