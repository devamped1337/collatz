---
name: theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence
desc: |
  Check centered character digits, the displacement at
  a cell, and equality under every later translation
  for finite lists of common inputs.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence

[[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_index|..]]

[[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full run takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/main.py --quick
~~~

These are integer tests of the
[[theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/_proof|proof]].
They verify neither the exceptional scale count nor
the probability estimates.

## Digits

Take $n=32$ (quick mode 24) and substitute margin 12
for $B$. Test every signed nonzero frequency with
$2^{12}|r|\le3^{n/2}$. Compute centered residues by
modular powers. Check both bounds at the first nonzero
digit and (2) for lengths one through six. At every
nonzero digit check that one of the two character
arguments has absolute value at least $1/7$.

## Later translations

Use $n=11$ (quick mode nine) and every $0\le y<2^n$.
For rows $y-11,5y+1,9y+4$, translate $y$ by all nonempty
subset sums of $(4/3)^p$ for $p=1,2,3$. Work on exact
numerators over $3^5$. Check (4) at date two and test
agreement of site and count at date eight. For each
agreement, add each subset sum for $p=4,5$ to both
inputs and require equal sites and counts at date $n$.

| Check | Quick | Full |
| --- | ---: | ---: |
| Digit prefixes | 1,548 | 126,108 |
| Meetings | 356 | 1,424 |
| Failures to meet | 10,396 | 41,584 |
| Continuations | 1,424 | 5,696 |
