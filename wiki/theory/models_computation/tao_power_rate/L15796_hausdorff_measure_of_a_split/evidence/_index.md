---
name: theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/evidence
desc: |
  Compare a variable-depth cover with terminal gap sums.
  Count walks killed at zero. Check the two branch formulas
  used to recover a binary input from its partition.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/evidence

[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|..]]

[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/evidence/main.py|main.py]]: ...

***

Run at the repository root with Python and the shared
tools. Allow a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/evidence/main.py --quick
~~~

These finite checks concern the
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_proof|proof]].
They do not prove the limiting density, the Hausdorff
measure assertion or the almost sure existence of a
witness to the low bit.

## First stops

For $x,3^a x+z/9$ take
$(a,z)=(0,9),(0,-27),(-2,5),(1,0),(2,-7)$.
Use every $x\bmod 2^n$ with $n=12$ (quick mode 8).
Use the finite test $D_t^2\ge t$ from date four, with
integer charge $\lceil\sqrt t\rceil$ per lift of a
first stop at depth $t$. This lets the check test
the cover argument without approximating logarithms.

Check that the first stops and the remaining unmerged
words are disjoint and include every nonzero final gap.
On each stopping cylinder compare the signed sum at
the final date with the stopping gap times the number
of lifts. Check the total charge against the terminal
absolute sum and the full signed sum against $2^n a$.

## Reflected walks

For starting gaps one through eight, propagate counts
by nearest-neighbor steps killed upon hitting zero.
Through 72 moves (quick mode 20) compare every positive
endpoint with the difference of unrestricted binomial
counts. When the reflected count is positive and the
endpoint at least the initial gap, verify the product
of consecutive ratios by cross multiplication.

## Branches

For each $-2\le a\le2$ and $z\in\{-8,1,9\}$ test
the same full input range with $h(x)=3^a x+z/9$ and
$F(x)=3x+1$. Failure of $h,Fh$ to merge in one step
forces $x\equiv z\bmod2$. Check the bit and require
exactly half of each full period to fail. For both
bits $i$ and $x=2v+i$, the even preimage row
$3^a x+2z/9-3^a i$ must give $h(v)$ after one step.
