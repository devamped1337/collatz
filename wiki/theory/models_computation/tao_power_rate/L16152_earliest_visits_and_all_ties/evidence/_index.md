---
name: theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence
desc: |
  Enumerate finite windows on both clocks. Construct
  inverse prefixes at two larger window lengths and
  test exact first visits by forward iteration.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence

[[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/_index|..]]

[[theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16152_earliest_visits_and_all_ties/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or
less. All comparisons use integer arithmetic.

For $B=4$, $L=5$ take every integer $512\le x<1024$.
Compute the first contraction of every start, testing
the count, endpoint allowance and the prefix bound.
Check the site offsets using both the initial octave
and the later blocks of length two. For each target
$\{1\}$, $\{5,13\}$ and $\{9\}$ run both maps to a
first visit or repeated site. Compare the complete
shortcut record with its continuation from the
first contraction and check the ordinary clock by
direct iteration. Reaching a search limit without a
decision fails the test.

Among the 1536 window and target pairs, 677 have a
shortcut tie and 480 have no visitor. The winning sets
differ between the two maps in three cases. At $x=737$
with target $\{5,13\}$ the shortcut winners are
$738,739,768$ at date nine. Their ordinary dates
are $11,11,10$. This checks the distinction between
a finite equality and equality with probability
tending to one. Quick mode uses
$x=512,737,767,768,1023$ with all three targets.

Build the inverse supply with $(B,L,q)=(4,55,4)$
and $(8,74,6)$. Use every eligible inverse gap from
two through seven, prepend the required even prefix,
and trace each distinct start forward. Check strict
inequalities before the site, the site, the odd count
and the first visit to one. The two runs give 256
starts at site $6869$ and 2048 at site $710663$.
Their common first visits in the respective runs are
at dates 129 and 217. Quick mode keeps the first run.

These tests concern the integer comparisons. They
neither estimate the visiting density nor test a
limiting Brownian law.
