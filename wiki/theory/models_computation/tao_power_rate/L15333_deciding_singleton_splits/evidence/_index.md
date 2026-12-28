---
name: theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence
desc: |
  Exercise the residual and completion rules, fixed costs and
  depth bounds. Check the exact witnesses and exceptions for
  the nine affine rows and all their sublists.
tags: []
sources: []
created: 2026-12-26T05:34:08Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence

[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_index|..]]

[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence/main.py
```

The [program](main.py) uses the repository environment and
exact integer and fraction arithmetic. A full run takes a few
CPU seconds. The [singleton checks](util/singleton.py) exercise
both child and parent rules, tests of the costs and directed
mergers, completion at two neighbors and the examples requiring
many bits. The quick option reduces the numerical ranges.
These are finite controls on the proof of the general bounds.

The [nine-row checks](util/nine.py) run in full in either mode.
The two data files are explicit inputs from finite searches
for this example. They retain certificates, so reproducing the
search that found them is unnecessary.

* Each line of [the prefix list](assets/two-class-prefixes.txt)
  gives a mask, a length and the low-bit residue. The checker
  computes all nine counted sites at that date. It then tests
  the restrictions to every nontrivial sublist split.
* [The rational inputs](assets/nine-split-examples.tsv) give
  the row mask, numerator and denominator. They were obtained
  by setting one remaining row to zero or to a one-odd-step
  ancestor of zero, with separate inputs for the two constant
  patterns. The program tests every entry at all nine rows,
  checks the masks on all sublists and compares the exceptions
  with the two orientations of each missing split.

The final tests use every odd residue modulo eight, the four
exceptional arguments, all edges of the five small cycles, and
the resulting classes at date 13. Section 8 of the
[proof](../_proof.md) explains why no later step can attain
the missing splits and why the residue tests cover all inputs.
