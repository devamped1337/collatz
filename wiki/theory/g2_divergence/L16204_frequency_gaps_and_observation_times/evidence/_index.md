---
name: theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence
desc: |
  Check record words, taper differences, time separation and reverse selectors.
tags: []
sources: []
created: 2026-12-27T11:49:49Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence

[[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_index|..]]

[[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers, exact
fractions, the repository checker, `scripts/collatz_controls.py`
and `odd_paths.py` from the evidence utility directory of L16203.
Use `--quick` for the smaller ranges below.

**Record arithmetic.** Integer powers check the tilt
inequalities, the entropy estimate at $94/149$, the exponent
sum in the trit recursion, and the finite inequalities for the
strip and density constants. From every binary word through
length 11, including the empty word, recover the start modulo
the corresponding power of two. Check the departure bits,
affine numerator, terminal residue modulo the corresponding
power of three, mean normalized offset and binomial counts.
Quick mode takes lengths through seven.

The program tracks the maximum of
$(1-2^{-14})t-J_t\log_2 3$ through entrance into
$[1,2^{24}]$ from the 4096 starts immediately above the
floor. It compares dates by rational slope brackets and
uses integer powers when the brackets do not decide the
comparison. Every sample must enter within 200 steps.
The largest maximizing date is 132. Quick mode uses 256
starts and checks the upper bound only.

**Tapers.** Multiply the first taper by its scale $h$ and
the second by $k=\lceil\sqrt h\rceil$. The absolute sums
of second differences must both be four. The first ranges
over $1\le h\le128$ and the second over $9\le h\le1024$.
Quick mode ends these ranges at 16 and 128. At lengths
10 and 11 the short ramps meet below full height.

**Observation dates.** Both modes split $[2,4]$ into
20,000 intervals of width $1/10000$. On each interval
they bound each linear numerator factor of the separation
function by the larger absolute endpoint value and take
the denominator at the left endpoint. They check the
coefficient bound at $14/5$ and the comparison giving
exponent 62. For one through three blocks of six reverse
positions, they take one position per block and count each
unit class modulo $3^j$ for $j$ blocks. Every unit must
occur $3\cdot2^{j-1}$ times.

These checks do not establish the limit law, its error
estimate, the energy conclusion on frequency sets or the
existence of an escape. The samples do not certify a
positive descent floor.
