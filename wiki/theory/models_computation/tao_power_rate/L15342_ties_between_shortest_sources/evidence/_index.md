---
name: theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence
desc: |
  Use exact scaled-coordinate lifts to exclude earlier pairs and
  triples. Check positive examples by small intervals and verify
  every required closing word directly on integer starts.
tags: []
sources: []
created: 2026-12-26T02:57:51Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence

[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index|..]]

[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/main.py
```
The program uses only the repository environment and exact
integer and fraction arithmetic. Allow about fifteen seconds. The quick
option uses the pair ranges starting at 22, 31 and 50, omits
the padded examples and the triple graph, and uses one pair
construction sample.

The fixed seeds are in the lists `PAIRS` and `TRIPLES`. They come
from searches over duration lists and target lifts. Each is
checked directly, including the attained slope. The first seed
also occurs after one return in the example of [[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_proof|L14396]].
The program verifies all earlier exclusions and all positive
examples used in Sections 7 to 9 of the [[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_proof|proof]].
The two triple exclusions reached maximum row sizes 2251
and 3063. A lower proposed slope fails on each triple.

For the closing lemma in Section 5, the reverse search keeps
one least-cost word per state and first bit. It need only find
witnesses. An independent forward calculation applies the two
actual integer maps for each of the 2953 inputs, tests all
cost restrictions by fractions and checks the full meeting.
An invalid word is rejected. In the full run the three additional
construction examples had depths 123, 295 and 493. Those
examples check the construction hypotheses and actual paths.
The general optimality assertion uses Sections 2 to 4.

Two controls have equality only at the terminal index, a
single start at depth two and a tied pair at depth 31 at
slope $49/31$. A control with no admissible start checks
that a terminal equality alone cannot certify a duration.

For Sections 10 to 12 the exact gap strings are in
`assets/triple_words.txt`, one label and one sequence of
single-digit gaps per line. They were found by exploring
the normalized forward rows for prefixes, repeated states
and closures. The helper `util/triple_examples.py` checks the
four words from positive integer lifts. It tests the four
block comparisons, the width sum, the repeated set of ten
offsets and the depth-522 example with and without padding.
The helper `util/triple_graph.py` uses the forward search
with actual low bits and fails on any insufficient binary
precision or unresolved contact. The full mode checks graph
closure, deletion rounds, the finite delay, and both all-odd
exclusions. The arguments reducing arbitrarily many repetitions
to these checks are in the proof.

The full run passed 149 checks. No computational search here
proves an unbounded induction or exhibits a divergent trajectory.
