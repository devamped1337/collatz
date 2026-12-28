---
name: theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence
desc: |
  Check binary record pairs and their cross comparisons, one
  simultaneous binary and ternary pair, and three target visits.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence

[[theory/g2_divergence/L16109_record_pairs_force_a_clique/_index|..]]

[[theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16109_record_pairs_force_a_clique/evidence/main.py
```

Allow a few seconds. Both modes use exact Python integers and
the shared evidence tools. Add `--quick` for three binary stages
instead of four.

For [[theory/g2_divergence/L16109_record_pairs_force_a_clique/_index|L16109]] use a machine with states
$(a,b)$ of two bits. On paired digits $(s,t)$ it adds $(st,t)$
modulo two. On a padded digit $t$ it adds $t$ to $a$ and sets
$b$ to $t$ modulo two. Each nonempty padded transformation
has image size two.

Starting with prefix $11$ as an integer, reconstruct the binary
examples by lifting the two copies of the old parity prefix with
the odd runs and residue lifts specified in the program. Check
the minimum and record by iteration, then test the delay through
the target bit length. Evaluate each ending on all four states.
The cross comparisons must reproduce the later final state
exactly when the selected preimage first bits agree. The
different-bit pairs serve as controls.

The mixed example starts at $3^{502}(2^{40}+58)-1$. Check the
eight-step record and the transformations in both bases.
Extend the input backwards by the long odd run and 22 inverse
steps. Check all suffix slopes and the 530 ones needed for
the target's ternary length. Finally, independently of the
digit tests, invert a specified word ending at each of
$1,5,11$ times a power of two, and iterate through the visit.

These are finite tests of the constructions. They do not
establish the unbounded choices of lengths or the clique.
