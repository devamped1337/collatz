---
name: theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes
desc: |
  Charge each retained bit by the inverse square of one plus
  the gap in odd counts. Deleting a vanishing fraction of
  surviving neighbor words can change the connection exponent.
  Actual disagreements of a Boolean mark of positive variance
  attain the full exponent under the Subspace Theorem.
tags: []
sources: []
id: L16159
statement: |
  For T(2u)=u, T(2u+1)=3u+2 read x from low bits, tracking
  x,x+1. Write g_t for the absolute difference of their odd
  counts before date t. S_t consists of t-bit prefixes with
  no simultaneous equality of sites and counts through t.
  Lift earlier events by all continuations. For fixed integer
  b>=0 and B>b let F be a deterministic subset of S_(B-b)
  at depth B. Let R be the probability of a path to F with
  every edge retained independently. P denotes fair bits.
  (a) If P(F)>=c/sqrt B for fixed c>0 and edges to depth j
  have probability p_j in (0,1], R is comparable uniformly
  to 1/sum_(j=0)^B sqrt(1+j)/(2^j p_1...p_j). The upper
  bound needs only containment.
  (b) Use instead exp(-lambda/(1+g_t)^s)/2 on edges from t,
  lambda,s>0 fixed. Under the same size bound R has order
  B^(-3/2) for s>2. For s=2, R>=B^(-3/2-2lambda-o(1)).
  For s<2, -ln R<=B^(1-s/2+o(1)). Each of the last two
  exponents is attained on some subsets of S_B missing a
  vanishing fraction of S_B.
  (c) For s=2 put q=(1+sqrt(1+16lambda))/2. Then
  R=B^(-1-q/2+o(1)) for F=S_B. The same holds with only
  containment and P(F|v)>=c g_m/sqrt B for every prefix v
  at m=floor(B/(ln B)^4) with sqrt(m)/ln B<=g_m<=sqrt(m)ln B,
  for some fixed c>0 and all large B.
  (d) Assume the finite-place rational Subspace Theorem.
  For Boolean f on positive integers with f(Tx)=f(x) above
  a fixed threshold and natural mean strictly between zero
  and one, take F to be the low B bits of 2^B<=x<2^(B+1)
  with f(x)!=f(x+1). Both size and continuation conditions
  hold for some b,c. This includes the indicator of ever
  reaching one if any positive integer misses one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14401, L14559, L15406]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_proof|_proof]]: Compare the fair and distance-weighted laws at two
deadlines. Estimate the move frequency on short blocks.
A power change of measure supplies a flow to the
prescribed leaves under the inverse-square penalty.

[[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/_index|evidence/]]: Enumerate connected leaf sets and test three schedules
against the energy bounds. Check the killed gap and
stopped likelihood on every word through twelve bits.

***

**An arbitrarily small fraction of the surviving words can
determine the exponent.** Under the inverse-square penalty the
decay exponent for the whole tree is $1+q/2$. Deleting a
vanishing fraction of its leaves can raise this by $(q-1)^2/2$.

## Statement

Let $T(2u)=u$, $T(2u+1)=3u+2$. Track $x,x+1$ on the binary
integers. Let $J_t$ count odd sites at dates $0,\ldots,t-1$,
$$
 D_t=J_t(x+1)-J_t(x),\qquad g_t=|D_t|.
$$
A vertex at depth $t$ specifies the low $t$ bits of $x$. Its
children add the next higher bit. It is **live** if the two
sites and counts have yet to agree simultaneously through
date $t$. Write $S_t$ for the live vertices and lift earlier
events by all continuations. Let $P$ denote fair bits.

For fixed integer $b\ge0$ and $B>b$ take any deterministic
set $F=F_B$ of leaves at depth $B$ with $F\subset S_{B-b}$.
Retain the edges independently with prescribed probabilities.
Let $R=R_B(F)$ denote the probability of a retained path from
the root to some leaf in $F$. The size condition is
$$
                 P(F)\ge c/\sqrt B                                      \tag{1}
$$
for some fixed $c>0$. All logarithms written $\ln$ are natural.

**(a) Probabilities by depth.** If each edge to depth $j$ has
probability $p_j\in(0,1]$ and (1) holds, then
$$
 R\asymp_{b,c}
 \left(\sum_{j=0}^B\frac{\sqrt{1+j}}{2^j W_j}\right)^{-1},
 \qquad W_j=\prod_{i=1}^j p_i,\qquad W_0=1.                            \tag{2}
$$
The upper bound uses only containment. The schedule may vary
with $B$. For a single infinite schedule the live tree has a
retained infinite path with positive probability exactly when
the infinite sum converges. For constant $p$ this means
$p>1/2$. At $p=1/2+\epsilon$ the probability is of order
$\epsilon^{3/2}$ as $\epsilon\downarrow0$.

**(b) Probabilities by gap.** Fix $\lambda,s>0$. Give each
edge from a parent at depth $t$ probability
$$
       \tfrac12\exp\{-\lambda(1+g_t)^{-s}\}.
$$
Under (1), uniformly in the choice of leaves, we have
$$
 \begin{array}{ll}
 s>2 & R\asymp B^{-3/2},\\
 s=2 & R\ge B^{-3/2-2\lambda-o(1)},\\
 0<s<2 & -\ln R\le B^{1-s/2+o(1)} .
 \end{array}                                                            \tag{3}
$$
Constants and errors may depend on $b,c,s,\lambda$.
In each of the last two cases some $F_B\subset S_B$ with
$|F_B|/|S_B|\to1$ attains the stated exponent. For any
fixed $0<\rho<1$ it is also attainable with
$|F_B|=\lfloor\rho |S_B|\rfloor$ for all large $B$.

**(c) The full tree.** When $s=2$ and $F=S_B$,
$$
 R=B^{-1-q/2+o(1)},\qquad q=\frac{1+\sqrt{1+16\lambda}}2.              \tag{4}
$$
More generally (4) follows from containment and the next
condition alone. At $m=\lfloor B/(\ln B)^4\rfloor$, require
$$
 P(F\mid v)\ge c\,g_m/\sqrt B\qquad
 \text{whenever }\sqrt m/\ln B\le g_m\le\sqrt m\ln B                    \tag{5}
$$
for every prefix $v$ of depth $m$, with fixed $c>0$ for
all sufficiently large $B$.

**(d) Actual disagreements.** Assume the finite-place
rational Subspace Theorem. Suppose $f$ is Boolean on the
positive integers, $f(Tx)=f(x)$ for all sufficiently large
$x$, with natural mean $p\in(0,1)$. Use the low $B$ bits of
the integers
$$
 2^B\le x<2^{B+1},\qquad f(x)\ne f(x+1).
$$
This set satisfies containment, (1) and (5) for some fixed
$b,c$, hence (2)–(4) in their respective models. In particular
if any positive integer fails to reach one, the indicator of
ever reaching one has these conclusions.

## What it says

At constant retention $1/2$, knowing just the size in (1)
and containment fixes the order $B^{-3/2}$. Charging small
gaps changes this. At $s=2$, a typical live path incurs a
penalty near $2\lambda\ln B$ in the logarithm of its retention
probability beyond the cost of fair bits. Paths with lower
penalties improve the connection exponent. Condition (5)
preserves enough of these paths even when the terminal choice
is deterministic.

## What it does not give

No estimate here forces the basin boundary to be empty.
The extra edge randomness is part of the experiment. It
supplies no independence assumption about the two orbits.
Part (b) gives a worst possible exponent for $0<s<2$ and
leaves the corresponding full-tree exponent open.

## What was on file and what is new

The pair survival estimates and the split measure control
the cost of reaching a depth and the mass of a cylinder.
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796(a)]]
gives the latter measure in a Hausdorff gauge. Here the target
is a finite set of connected paths after independent edge
deletions. The uniform comparison under arbitrary leaf
deletions in (2) and the distinct exponents in (3),(4) concern
that experiment. The finite energy comparison in the proof
is classical. For context see Russell Lyons and Yuval Peres,
*Probability on Trees and Networks*, Chapter 5. We prove the
comparison needed here directly.

**The search behind "new".** A search of claim statements and
paths for percolation, retained paths, edge retention and
inverse-square costs led to no matching neighbor-tree claim.
The comparison included the affine pair, label and split
results cited here. This is a comparison within the corpus.
No outside priority claim is made.

## Standing

GPT-6 authored this card from the working proof *Percolation
on the low bits of surviving neighbors*. The proof uses
two nearby survival horizons to control the terminal gap.
The inputs below are used at their recorded standing.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds survival uniformly after a restart.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the relative fair survival law and, only in (d), the
relative two-label estimate in a prescribed ternary class.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559(a)]]
gives the positivity of both basin densities in the case of
a miss. Equations (3),(4) in the
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|proof]]
of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
give the excess distance and intercept drift for integer
intercepts. Part (d) assumes the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals at infinity, two and three as used for
labels. The library record checks its statement. Its proof
is assumed. Parts (a)–(c) use only fair-bit pair estimates.

## How to verify

In the [[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/_proof|proof]]
check the simultaneous estimates for all depths in §2, the
factor $1/2$ for the move frequency in §3, both directions
of the likelihood bound in §5 and the fair suffix after
the change of measure in §7. The
[[theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/_index|finite checks]]
compare connection probabilities with direct enumeration and
check the stopped change of measure on actual neighbor words.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/main.py
~~~

## Roadmap

The bounds are complete at the stated inputs. Under the
assumption in (d), an upper bound $R\le B^{-1-q/2-\eta}$
for the boundary of the basin of one along any unbounded
sequence, with fixed $\eta>0$, would imply convergence for
all positive starts. Obtaining such a bound is open.
