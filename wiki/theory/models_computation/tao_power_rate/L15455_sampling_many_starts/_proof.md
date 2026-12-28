---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof
desc: |
  Separate groups of exponents by comparing two or more
  count experiments. Transfer back to dyadic cells of the
  initial interval to induct on the number of rows.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof

***

For [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]] we first work on a fixed
nondegenerate compact interval $I\subset(0,\infty)$ with
uniform point $z$. Let $\theta=\log_2 3$,
$\gamma=1-\theta/2$ and put
$$
 x_i=\lfloor 2^b3^{d_i}(z+c_i)\rfloor,\qquad
 0\le c_i\le B,\quad d_i\in\mathbb Z,\qquad
 \max_i|d_i|=o(b^{.61}).
$$
Here $B$ and the number $k$ of rows are fixed. All estimates
hold along arbitrary sequences of the displayed data as
$b\to\infty$. A row height is $b+\theta d_i$.
Use the adjusted counts $d_i+J_t(x_i)$ and the adjusted
label including $(0,d_i)$ as in the statement. Write
$\mathcal P(d)$ for the partition by eventual agreement
of both sites and adjusted counts at a common time. Since
agreement persists it can be tested at arbitrarily late
dates. Let $P_j$ be averaging on the $2^j$ equal cells of
$I$ for $j\ge0$, so $P_0$ is the overall mean.

## Input estimates

Use `eng_pair_lemma` of
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
For fair low bits and a pair $x,3^g x+I'$ with $g\ge0$
integral, $I'\in\mathbb Z[1/3]$, the chance of failure of
site and adjusted count agreement by $m\ge1$ is at most
$$
 C\left(1+g+\sqrt{\beta'}+
       \sqrt{\ln(2+|I'|/(1+3^g))}\right)/\sqrt m,
 \qquad \beta'=\max(0,-\nu_3(I')),
$$
with $\beta'=0$ at zero. For integral intercepts the
absolute gap at any later date has expectation at most
$g+C\sqrt{\ln(2+|I'|/(1+3^g))}$ by `pair_absolute_gap` of
`paper/parts/p02_two_starts/pair_law.tex`. Its
`tracks_restart` compares one step on a real interval
with an independent parity and a rescaled interval, for
observations of both sites and counts after a delay.
The [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|transfer argument]] checks those
hypotheses at the one place where the two-row version
is needed. For single rows the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means|mean argument]] uses this restart, the base
label densities from `tracks_label_densities` of
`paper/parts/p02_two_starts/several_tracks.tex` and
the interval cube inequalities identified in the mean
argument.

## Tests and order of proof

A centered factor has the form
$$
 \beta_i^{d_i}g_i(x_i),\qquad
 g_i(x)=\alpha_i\beta_i^{x\bmod2}g_i(Tx)
                       \quad(x\notin F).
$$
Use either a base label indicator minus its limiting mass
with both roots one, or a single base label indicator
times a nontrivial character of its clock reading before
adjustment. In the latter case the lifted character is
$(t,j)\mapsto\alpha_i^t\beta_i^j$ with roots of unity.
The recurrence follows by following the first step.
These functions have modulus at most one.

We prove two successive assertions, each by induction on
$k$. The target estimates for $j=o(b)$ are
$$
 \|P_j H\|_2=o(1) \quad\text{for a marked test},\qquad
 \|(P_j-P_0)H\|_2=o(1) \quad\text{for an unmarked test}.    \tag{1}
$$

* First take $H$ to be an unrestricted product of centered
  factors, one on every row. These tests are marked. Require
  successive shifts in sorted order to be separated by a
  fixed $a>0$.
* Next permit arbitrary shifts. Fix a target partition and
  multiply its indicator by one centered factor on a chosen
  representative of each of any selected blocks. A test is
  marked if the selection is nonempty. Otherwise it is just
  the partition indicator.

Set tests to zero if any site is nonpositive. For each
induction the steps are as follows. First establish (1) at
large spread and a corresponding two-list assertion using
only smaller orders. Then prove (1) for fixed $j$ by the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means|means argument]], and for all $j=o(b)$ by
the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/ranks|rank comparison]]. For one row large
spread is vacuous. The one-row mean uses no higher-order
result, so the full one-row projection estimate is
available when treating higher-order means. The first
induction also proves the two-row **large spread**
assertion for arbitrary shifts, since every proper sublist
has size one. This will exclude meetings between separated
groups before the second induction.

## A common experiment on every sublist

At an even boundary $t$ write $w=b-\gamma t$, $p_i$ for
the current exponents, initially $d_i$, and $m=\min_i p_i$.
Choose an even length $n$ before the next draws. Draw a
fresh uniform $\phi\in[0,1)$ and independent fair low bits
of $Y$. Start the block at
$$
 X_i=3^{e_i}Y+\lfloor3^{e_i}\phi+C_i\rfloor,\qquad
 e_i=p_i-m,\quad C_i=2^w3^{p_i}c_i.
$$
At $0\le l\le n$ update $p_i$ to $p_i+J_l(X_i)-l/2$.
At the end replace $w$ by $w-\gamma n$.
The odd slopes in each unread quotient imply fair
conditional parities on every row. Thus exponents and
signed gaps are martingales, also across independent
block boundaries. At an odd date exponents are half
integers and gaps are integral. The filtration reveals
the fractional part with the first bit, never before
choosing a block.

Every sublist has its own block law. Raising the minimum
by $h$ replaces the two anchor variables by
$\{3^h\phi\}$ and $3^hY+\lfloor3^h\phi\rfloor$, again
independent uniform variables. We may also use any
smaller integral minimum. Translating all the shifts by
the same amount merely translates the anchor. The sublist
property for a whole schedule uses **deterministic** block
lengths shared across histories.

When a row is replaced by $x_i'$ with
$T^{n+l}x_i=T^l x_i'$ and $J_{n+l}(x_i)=a_i+J_l(x_i')$,
the original partition is the one at the new sites with
offsets $d_i+a_i$, since one may compare arbitrarily
late. If the matched prefixes avoid $F$, the old label
factor equals $\alpha_i^n\beta_i^{d_i+a_i}g_i(x_i')$.
Subtracting $n/2$ from all new offsets leaves just the
scalar $\prod_i\alpha_i^n\beta_i^{n/2}$ over marked
representatives. A common integer subtraction $h$ from
the exponents with height increase $\theta h$ is called
reanchoring and costs only $\prod_i\beta_i^h$.
Thus the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|block estimates]] apply to
all of these tests. A single block costs $O((\ln n)^{-.30})$
in the ordinary estimate, and the relative version there
is used on long schedules.

## Large spread and two-list comparisons

Say a gap separates if its absolute value divided by
$\sqrt b$ tends to infinity. At one induction step we
prove (1) when the spread $\max d_i-\min d_i$ separates.
For two lists at the same point, each with $k$ rows and
the same kind of test, suppose all cross gaps separate and
at least one list has separating spread. In this case
$$
 \mathbb E_z H_A\overline{H_C}
   =\begin{cases}
      o(1)&\text{if both tests are marked},\\
      (\mathbb E_z H_A)\overline{\mathbb E_z H_C}+o(1)
                                  &\text{if both are unmarked}.
    \end{cases}                                             \tag{2}
$$
In the unmarked case factorization also holds for several
lists totaling at most $k$ rows at separating cross gaps,
with no restriction on internal spread.

Pass to a subsequence where each absolute gap divided by
$\sqrt b$ has a limit in $[0,\infty]$. Group rows with
finite limiting distances. Each group is within one list.
For partition tests, the exclusion proved just below,
available before this induction, makes meetings across
groups negligible. A required block spanning groups
therefore gives a negligible test in second norm. Otherwise
the full test is the product of its induced group tests
up to a negligible error. For plain products this is exact.

Fix $0<\delta<1/2$ and put $L=\ln b$, $\zeta=.002$,
$R=b/L^{\zeta/2}$. Take the total even time $n$ nearest
to $(b-\delta b)/\gamma$ with deterministic even blocks
of lengths between $b/L^\zeta$ and $3b/L^\zeta$ up to
rounding. Use the ordinary comparison on the cells of
rank $j=o(b)$ or on the whole interval. If
$v=b-\gamma n$, the error summed over $O(L^\zeta)$
blocks is $o(1)$ at fixed $\delta$. Indeed the exponents
remain $o(b^{.61})$ outside negligible tails by the
marginal maximal inequalities. The least log length is
at least $v-j-o(b^{.61})+O(1)$ and the spread condition
in the transfer holds since $.61<.62$.

For group $G$ write $H_G^*(z)$ for its terminal function
averaged over its own count experiment, with the
deterministic scalar included. The transferred product
averaged over the common experiment differs from
$\prod_G H_G^*(z)$ by $o(1)$ in first absolute mean over
$z$. Indeed apply [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance|the covariance bound]]
at fixed $z$ with smoothing, duration $O(b)$ and smallest
cross-group distance much larger than $\sqrt b$. Its
integrated error tends to zero. Boundedness also gives
$o(1)$ in second norm. This argument applies to the
product on either list separately as well as to their
joint product.

To compare backwards, take $j_*=\lfloor v-R\rfloor$.
The same count schedule transfers each group's initial
$P_{j_*}H_G$ to $P_{j_*}H_G^*$ in second norm up to
$o(1)$, since the least log length still exceeds
$R-o(b^{.61})+O(1)$ and dominates the block lengths.
At the terminal point all row heights are
$v+o(b^{.61})$. By (3) on the transfer page two points
in the same rank-$j_*$ cell give the same test up to
$o(1)$ in first absolute mean, hence also in second norm.
It follows that
$$
              \|H_G^*-P_{j_*}H_G\|_2=o(1).
$$
For any group with fewer than $k$ rows, the upper limit of
$\|H_G^*\|_2$ for a marked test, or its distance from its
mean for an unmarked test, tends to zero as
$\delta\downarrow0$. Otherwise a diagonal sequence with
$j_*/b\to0$ violates (1) at a smaller order. In the
one-list case all groups are smaller, and in the marked
case at least one of them is marked. For (2) at least
one list splits into smaller groups, supplying a smaller
marked group when both lists are marked. When both tests
are unmarked at most one group can have size $k$.
Replacing every smaller group function by its mean makes
the two expressions in that case identical. This proves
all assertions by taking $\delta$ to zero. In particular
for a partition test split into sublists at separating
gaps its mean is the product of the induced sublist means
plus $o(1)$, or $o(1)$ for a spanning block.

## Excluding meetings before the partition induction

After the first induction two rows have independent
limiting augmented labels, in total variation, if their
shift difference stays away from zero or their gap
separates. In the latter case arbitrary shifts were allowed
in the large-spread proof at order two. To see the label
claim expand both atoms by finite Fourier inversion on
their respective clock groups, centering each trivial
term. Remove the deterministic $\beta_i^{d_i}$ factors
by their unit moduli. The one-row means and the product
estimate prove convergence on atoms. The countable
limiting law is a probability, so finite boxes suffice
for total variation.

Use this result with $F=\varnothing$. On each component
use a cyclic clock quotient of order $M$. On a periodic
component of period $p$ and odd count $q$, take
$(t,j)\mapsto(pj-qt)/\gcd(p,q)\bmod M$, surjective and
zero on the cycle vector. On a nonperiodic component use
the first coordinate modulo $M$. Counted agreement forces
the same component and equal readings after adding
$(0,d_i)$ to each. Under independent draws that event has
probability at most $1/M$, uniformly in these offsets.
Let $M\to\infty$. This proves the exclusion without using
any partition estimate.

## Completing the law

Once (1) has been proved by the two inductions,
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/means|the within-block comparison]] shows that
adjusted labels agree within blocks with probability
$1-o(1)$. Fix a partition and a label atom at a
representative of each block. In the Fourier expansion
of each atom the trivial character contributes the
base indicator divided by the group order. Subtract its
limiting mass. Every nonconstant term in the product is
now covered by the marked estimate of (1). The remaining
term uses the unmarked estimate, giving the exact
partition mass times the product of the limiting atom
masses, independently of the cell. The first norm of
each projected error is bounded by the second norm and
equals the sum of its absolute probability errors over
cells. Truncate the label space by the one-row tails.
This gives the claimed joint total variation comparison.

For $b=\log_2 X$, $d_i=0$ and $c_i=h_i/X$, the floors
are $\lfloor Xz\rfloor+h_i$. Passing to uniform integers
and the cell of $x/X$ changes the law by $O_I(2^j/X)$
from boundary points. This proves the integer statement.
The [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/simulation|finite experiments]] approximate
the remaining partition probabilities. The
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/residues|residue laws]] use the macroscopic case.
