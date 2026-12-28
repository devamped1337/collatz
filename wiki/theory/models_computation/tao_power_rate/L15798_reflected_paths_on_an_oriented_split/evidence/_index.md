---
name: theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence
desc: |
  Check the transpose of the two walk kernels at adjacent
  and separated sites. Compare forward absorption against
  a common reflected cut for every short sequence of moves.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence

[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_index|..]]

[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/evidence/main.py --quick
~~~

These are finite checks of the
[[theory/models_computation/tao_power_rate/L15798_reflected_paths_on_an_oriented_split/_proof|reflection argument in Sections 4 and 5]].
They use integer arithmetic and do not test any
asymptotic law.

## Reversal

For each outer gap from one to 30 lattice steps (six
in quick mode), put the lower site at zero and enumerate
all interior half-integers. Double coordinates to count
all six moves with multiplicity, including stays.
For each triple compare the forward count to the
reverse count for every ordered target within one
lattice step in each coordinate. Require four surviving
reverse attempts at gap one and six at larger gaps.

## Common cut

Start with outer positions zero and $g$ for every
$1\le g\le6$ and enumerate all length-five words in
the six moves of the free drivers. Quick mode takes
$g\le3$ and length three. Kill on outer contact.
Otherwise start a forward test at every integer
between the bounds, including both ends. Follow the
same free increments until hitting either bound and
then follow that bound.

For each terminal half-integer cut, reverse the test
increments and project the cut onto the allowed
half-integers at every step. Compare the two decisions
for every starting test. The total number of decisions
per initial gap summed over words is $6^l g(g+1)$
at length $l$. Indeed the gap stopped at zero has
mean $g$ and a surviving word has as many terminal
cuts as its final gap.

| Check | Quick | Full |
| --- | ---: | ---: |
| Starting triples | 21 | 465 |
| Ordered pairs of triples | 430 | 11,842 |
| Surviving words across gaps | 488 | 38,528 |
| Killed words across gaps | 160 | 8,128 |
| Test comparisons | 4,320 | 870,912 |
