---
name: theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence
desc: |
  Verify the count bound for all three intervals of
  width nine. Intersect the admissible cuts of the
  compressed supports with at most five ones.
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence

[[theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/_index|..]]

[[theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence/main.py|main.py]]: ...

***

Run from the repository root with the shared tools package.
The program uses integer arithmetic. Allow a minute on
an unloaded host for full mode and several seconds for
the shorter check.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence/main.py --quick
~~~

**Full mode only.** Group the 512 low starts at every
date from zero through 1015 by endpoint and odd count.
Use the earliest representative in each group, as in
[Section 2 of the proof](../_proof.md). Cover 2,750,976
continuations. Stop at an upper bound of 571 charging
every unused step, or use the exact remainder. For
a state $4096v+r$ use the count $j$ and endpoint $z$
of $r$ in twelve steps. The new state is $z+3^j v$.
For every positive state below 4096 also verify settlement
by date 256 by direct iteration. With $d$ steps left
after that date the extra count is
$\lfloor(d+[T^{256}r=1])/2\rfloor$.

**Both modes.** Test the 230,778 capped patterns outside
the three intervals. In a row after the low strip, let
$k$ be the excess of the number of ones over five. For
$k>0$ a successful strip of width $w$ must cover some
$k$ consecutive ones in their ordered list. If their
extreme positions are $i,j$, the possible cuts are
exactly $j-w+1$ through $i$ for that choice. Intersect
the unions over the five positive row exponents. Check
the surviving lists, their odd parts, and the counts
from those starts. Also test all 33 rows for $689\cdot2^9$,
the prefix witness for 571, the strict integer comparison,
and the disjoint tagged paths including their exits for
$4\le h\le8$.

The quick run cannot certify the universal count.
Both runs rely on the mathematical reductions. Neither
establishes unbounded growth of the minimum cost.
