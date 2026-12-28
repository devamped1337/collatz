---
name: theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence
desc: |
  Test the residue update against direct iteration.
  Compare squared count differences with Hamming
  distances over every common suffix.
tags: []
sources: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence

[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_index|..]]

[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence/main.py
```
or add `--quick`. The program uses exact Python
integers and the shared evidence tools. Allow a few
seconds.

For [[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_index|L16011]]
take every padded word of each length $1\le n\le10$
or through $6$ in quick mode. Include zero. Check
that the departure words form a permutation. At
each new prefix, compare the reader's count and
reduced site with direct iteration from that prefix.
Check the strict site bound in (1) of
[[theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/_proof|the proof]].
Keep all counts to test the update before trimming.

At each cut group the prefixes by count. For each
unordered pair of distinct prefixes in a group, read
the remaining departures from the full trajectories.
Sum their Hamming distances over all common suffixes.
Compare with the sum of squared differences of the
two remaining counts, testing the first equality of
(3) before averaging over prefixes. This includes the
empty suffix and pairs with equal residues.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Reader updates | 4,072 | 240 |
| Prefix pairs | 168,559 | 760 |
| Disagreeing departure bits across all pairs and suffixes | 130,072 | 396 |

These checks do not establish the entropy estimates,
the tail bound or asymptotic optimality.
