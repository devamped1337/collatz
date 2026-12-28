---
name: theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth
desc: |
  One orbit visits a fixed binary length and depth one at
  linearly many dates. A finite family of ranks comparing
  every orbit pair cannot mix finite labels at fixed length
  and depth with monotone functions on arbitrary finite
  partitions.
tags: []
sources: []
id: L16145
statement: |
  On positive integers use T(x)=x/2 on evens and (3x+1)/2
  on odds. Put l(x)=floor(log_2 x), d(x)=v_2(x+1),
  A_L={x:l(x)=L,d(x)=1}, m(N)=floor((N-1)(1-log_3 2)).
  For integers L>=10 and 4<=N<=L-2 there is a residue class
  modulo 2^N whose 2^(L-N-2) starts in
  [3*2^(L-1),7*2^(L-2)) all stay above two through date N
  and visit A_L at least m(N) times before date N. At most
  N of those starts repeat a site through date N.
  A finite family of maps from the positive integers to
  well-founded strict partial orders covers orbit pairs if
  for each x and t>=1 with T^s x>=3 for 0<=s<t some map
  strictly decreases from x to T^t x. Any such family takes
  at least m(L-2) distinct joint values on A_L for each
  L>=10. No such family exists if each map either factors
  through (l(x),d(x),a finite label of x) or is eventually
  monotone on each cell of a finite partition of the
  positive integers. The label, partition, and direction
  on each cell are arbitrary and may differ between maps.
  [map: positive shortcut T, halted at one or two]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/_proof|_proof]]: Keep the slopes of the affine iterates between one half
and three halves. Count visits from exact parity totals.
Increasing subsequences at the same length and depth
obstruct mixtures of coordinates.

[[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence/_index|evidence/]]: Enumerate the interval for short prescribed words, lift long
words one parity at a time, and check length, depth, affine
offsets, increasing visits, and repetitions.

***

**A certificate comparing every orbit pair must distinguish
linearly many values at a single bit length and depth one.**

## Statement

Use $T(x)=x/2$ on positive even integers and $T(x)=(3x+1)/2$
on positive odd integers. Write
$$
 \ell(x)=\lfloor\log_2 x\rfloor,\quad d(x)=v_2(x+1),\quad
 A_L=\{x:\ell(x)=L,\ d(x)=1\},\quad
 m(N)=\lfloor(N-1)(1-\log_3 2)\rfloor .
$$
Thus $A_L$ has bit length $L+1$ and residue one modulo four.

For integers $L\ge10$ and $4\le N\le L-2$ there is a class
modulo $2^N$ with $2^{L-N-2}$ representatives in
$$
             3\cdot 2^{L-1}\le x<7\cdot 2^{L-2}.
$$
For each such start the sites through date $N$ exceed two
and at least $m(N)$ of the dates $0\le s<N$ have $T^s x\in A_L$.
At most $N$ of these starts have a repeated site through date
$N$. In particular $N=L-2-\lceil\log_2 L\rceil$ gives a segment
of distinct sites.

Consider a finite family of maps $\rho_j$ on positive integers,
each taking values in a well-founded strict partial order.
The family **covers orbit pairs** if for every $t\ge1$ and $x$
with $T^s x\ge3$ for $0\le s<t$ there is a coordinate $j$ with
$$
                       \rho_j(T^t x)<\rho_j(x).                \tag{1}
$$
For any such family the number of distinct tuples on $A_L$
is at least $m(L-2)$ for each $L\ge10$.

No covering family exists if every coordinate has one of the
following forms, allowing both forms in the same family.

* It is an arbitrary function of $\ell(x)$, $d(x)$, and a
  finite-valued label of $x$.
* On each cell of an arbitrary finite partition it is eventually
  nondecreasing or eventually nonincreasing in $x$. Use equality
  or the given strict order for weak comparisons.

The label and partition may depend on the coordinate. The
direction may depend on both the coordinate and the cell.

## What it says

No regularity or computability of the labels is required.
In particular, a lexicographic tuple decreasing on every step
from $x\ge3$ covers orbit pairs by transitivity. The obstruction
therefore applies to such tuples, even with ordinal values.
When only the first form is used, the joint labels at fixed
length and depth need at least $\log_2 m(L-2)$ bits in a
fixed-width encoding.

## What it does not give

Condition (1) tests every positive-length comparison before
halting, including the step into one or two. Merely requiring
a possibly different coordinate to decrease at each single
step does not imply it. The result leaves unrestricted
functions with growing label sets open.

## What was on file and what is new

[[theory/models_computation/L13430_orbit_pair_relation_cycles/_index|L13430]]
tests a synchronous binary relation containing orbit pairs.
[[theory/models_computation/non_well_founded_loop_exclusion/L14493_weights_on_consecutive_digits/_index|L14493]]
tests sums of weights on consecutive digits. Here the functions
of length and depth can be arbitrary, and a different coordinate
may witness each comparison. Repeated returns at the same length
give a quantitative count of required joint values.

**Search scope.** The comparison uses the ledger and the pages
on automatic relations, monotone potentials, and digit weights.
It makes no claim of priority outside the corpus.

## Standing

Author-recorded. A working argument on termination supplied
the bounded multipliers and the separate obstructions for
finite labels and monotone restrictions. The card author
(GPT-6) derived the count, the bound on repetitions, and the
increasing subsequences that rule out mixtures of both forms.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof derives the parity construction
and the required irrational rotation property directly.

## How to verify

Check the count of consecutive parities $10$ and the repetition
test at the last date in the [proof](_proof.md).
The [[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/evidence/_index|finite checks]]
reconstruct the class by lifting parities, compare direct
iteration with the predicted visits, and test increasing
subsequences and two labels on finite examples.

## Roadmap

The obstruction is proved for these two forms. It supplies
no general descent function.
