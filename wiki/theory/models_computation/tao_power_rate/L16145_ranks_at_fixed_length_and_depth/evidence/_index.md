---
name: theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence
desc: |
  Enumerate the interval for short prescribed words, lift long
  words one parity at a time, and check length, depth, affine
  offsets, increasing visits, and repetitions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence

[[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence/main.py
```

Allow a few seconds using Python integers and the shared checker.
For [[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/_index|the class of starts]]
enumerate the entire prescribed interval with $10\le L\le15$
and every $4\le N\le L-2$. Compare the class obtained by lifting
one bit at a time with direct parity tests. Check all its starts
for affine offsets, the number of selected dates, the length,
the depth, and the bound on repetitions. Test the final-date
repetition criterion also at starts one through 128 for 16 steps.

At $L=256,512,1024,2048$ take $N=L-2$ and test the representative
with the prescribed parity word. Find the length of a longest
strictly increasing subsequence among selected sites and count
how many sites exceed an earlier site with the same residue
modulo three and parity of the binary digit sum.

Add `--quick` to stop the exhaustive range at 12 and the long
examples at 512. These tests cover finite examples of the
construction, leaving the universal assertions on labels,
partitions, and ranks to the proof.
