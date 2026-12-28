---
name: theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence
desc: |
  Recompute four integer upper bounds for the fixed trees.
  Check the scalar inequalities and the exact weights of
  signed differences in finite examples.
created: 2026-12-26T20:17:45Z
updated: 2026-12-26T20:17:45Z
---

# theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence

[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_index|..]]

[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/evidence/main.py --quick
~~~

The full check takes about ten seconds of CPU time on the
machine used for the calculation. It needs the repository
Python tools and Clang with unsigned 128-bit integers and
the undefined behavior sanitizer. It compiles util/binary.c
in a temporary directory. The quick check omits the four
tree evaluations.

## What is checked

The two modes check the coding with odd terminal state for
$c=-9,-1,1,3,7$. All words of length seven (four in quick
mode) are compared to the actual parities. A second test
compares the counts of all ordered pairs with the weighted
counts of all signed words. The direct examples check
conventions. They do not prove the coding for all lengths.

Both modes enclose natural logs of $x\in[1,3]$ using
$z=(x-1)/(x+1)$. Sum $2z^j/j$ over odd $j$ through 81 and
add at most $2z^{83}/(83(1-z^2))$ for the tail. With the
four stated upper numerators, the tests check the strict
length and exponent inequalities of
[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_proof|Section 4]],
the comparison of deadlines and the box dimension.
Only the full mode verifies those four numerators.

## How a tree is specified

Take $n=2000$. The first profile is used at rank 862, the
second at ranks 919, 992 and 1102. At every node the decision
to split and the cut size in the function **bound** use only
the profile, dimension $d$, rank $t$, number of right turns
and remaining depth. Start at depth 11 and stop after at
most five right turns. Every split checks $0<a<t\le d-a$.
The left depth is limited by the entry of **lcap** indexed
by the number of right turns. A left turn does not increase
the support width. A right turn maps width $w$ to at most
$2w-1$, hence starting at three the width stays at most 65.

This specifies the same tree for all digit positions and
weights of a given rank. The early returns on a zero array
or singleton are valid for every subtree. These facts are
necessary for the Hölder step in Section 3.

## Why the evaluations give upper bounds

Array entries are numerators at scale $S=2^{50}$. Divide by
the maximum, rounding each entry up. For each nonzero
normalized entry $z$, choose an integer $i$ between 2 and
980 by the rule in **bound**. Use
$$
 V=z^{id/(1000a)},\qquad b=z^{(1000-i)d/(1000(d-a))}.
$$
These give $V^a b^{d-a}=z^d$. The choice of $i$ may use the
weights since the cut size was fixed before this choice.
A zero entry uses both values zero. Equal reflected entries
with the same $i$ may share their powers. Compute the left
bound for each nonnegative shift $s$. Its value also bounds
the negative shift because the underlying product array is
a translate. Apply the right tree to the resulting upper
array and restore the maximum after evaluating (3).

This works by monotonicity and homogeneity of the exact
functional. No monotonicity of the choice rule is assumed.
At leaves, **folded** sums entries by index modulo nine and
evaluates the required norm after division by its maximum.
Changing the first index permutes the classes.

Multiplication rounds up after a 128-bit product. The square
root uses integer Newton iteration from above, checking
the two adjacent squares. To raise a nonnegative input to
$p/q$, round the exponent in units of $2^{-40}$ up for
inputs above one and down for inputs below one. Compute the
integer and binary fractional parts by products and repeated
ceiling roots. Each operation bounds its exact counterpart
from above. Zero is handled separately.

All inputs to a product fit in 64 bits. Rescaling shifts
by 50 bits after multiplication, while division by a peak
uses at most a 114-bit numerator before the ceiling increment.
The sum of 65 normalized entries is at most $65S$.
The exponent numerator and denominator are each at most
$4\,000\,000$, so the scaled exponent calculation fits
in 64 bits. Narrowings of the nonnegative arithmetic results
are checked. The remaining signed parameter calculations
use $d,t\le2000$, depth at most 11, coefficients of absolute
value at most 1000, and ratios scaled to at most 1000.
Their products fit in signed 64 bits. These bounds are
separate from the sanitizer checks.

Neither check proves the phase separation, the induction
over all trees or the limit as the interval grows.
