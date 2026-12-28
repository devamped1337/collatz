---
name: theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/_proof
desc: |
  Compare positive averages by stopping a height walk.
  Weight a multiple cover before summing, then unfold
  two clock readings by their difference.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15942_rotations_of_closed_visitor_sets/_index|statement]].
All lengths on the circle are normalized. All counting
measures below give zero weight to starts outside the
specified selection.

## Stops and tails

The earliest minimum of $2^{i/16}T^ix$ occurs by
$16\log x$. Its date is the first entry in $D$.
Indeed an earlier member of $D$ would have tilted value
at most that minimum. Thus the stop with $S$ included
also satisfies $|M|\le t\le16\log x$. Every stop outside
$S$ is a strict visit. A strict visit to $y$ in (b) or
(c) stops there, since an earlier site in $D$ would
contradict strictness and $z$ is never visited.
We need only this inclusion.

In $[2^h,2^{h+1})$ with integer $h$ large, membership
in $D$ requires $J_h\ge .59h$. Indeed
$T^ha\le3^{J_h}(a2^{-h}+1)$ by expanding the affine
recursion, and $15/(16\theta)>.59$. The parity words
of length $h$ occur once each by successive binary
lifting. The binary entropy at $.59$ is less than
$.977$, so the count is $O(2^{.977h})$. By
`strict_uniform_upper` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
the count of strict visits to each $u$ through $X$ is
$O(X/u)$. Thus uniformly
$$
 X^{-1}\#\{x\le X:v>R,\ v\notin S\}\ll R^{-.023}
 \qquad(R\ge1).                                             \tag{1}
$$

Stops by $.26h$ cost exponentially little in the octave.
For any designated target this follows by counting at
most two parents per step. At a date $i\le .26h$ of
entry into $D$, take the next $\lfloor h/4\rfloor$
steps. Throughout them the sites are at least
$2^{.49h}$. The total log correction from odd factors
$1+1/(3T^j x)$ is exponentially small, so membership
requires an odd fraction at least $.58$ in that block.
The fair binary bound and a union over $i$ suffice.
Both arguments apply also to single-target visits
without the extra stopping rule, using just the parent
count in that case.

## Positive averages

Let $B_g(w)$ be the mean through $\lfloor2^w\rfloor$
of a test $0\le g\le1$ of the selected phase. For one
stopping label we may also test its integer clock,
writing $g_j(e,M)=g(e,M+j)$. For a phase test alone
set $g_j=g$. Uniformly for phase Lipschitz constants
at most $2^{w/50}$ at each clock, for any fixed $A>0$,
$$
 B_g(w)=\tfrac12 B_{g_1}(w-1)
        +\tfrac12 B_{g_{-1}}(w+\theta-1)
        +O_A(w^{-A-2}).                                    \tag{2}
$$
A discarded prefix of $d$ steps before entry costs
$O(d2^d/x)$ in phase by the odd correction factors,
and adds its exact clock. Ignore starts below
$2^{.8w}$ and early entries with exponentially small
loss by the octave estimates. Split off one step.
The even image is uniform up to rounding. In the odd
image remove the class modulo three by comparing the
state and odd count after $\lfloor w/8\rfloor$ further
steps with those from the full interval. This uses
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with multiplier one, delay fraction $1/10$ and exponent
$A+2$. Early entries again cost exponentially little
on both samples, the class costing at most a constant
factor. The discarded corrections remain exponentially
small after the Lipschitz loss. The endpoint and count
determine the remaining test with the required clock
shift. Rounding costs $O(2^{-w})$.

Iterate (2) from higher heights until crossing down
to height $w$ or below. The walk has drift $-\Delta/2$
and lands in $[w-1,w]$. Errors sum to $O_A(w^{-A})$,
since at height $s>w$ the expected increase of
$s^{-A-1}$ is at least $(A+1)\Delta s^{-A-2}/2$ by
convexity. Telescope first at bounded time, then use
almost sure crossing. This works for all shifted tests
with Lipschitz constant at most $2^{w/100}$.

For fixed Lipschitz phase tests the means have a limit.
Indeed for $|u|\le1$ choose integers $i,l$ of size
bounded in terms of $\epsilon>0$ with
$|u-l+\theta i|<\epsilon$, by irrationality and
compactness. Iterate (2) from $w,w+u$ for respectively
$n=\lfloor w/2\rfloor,n+l$ steps. Both heights stay
above $w/3$. Couple the fair binomial counts with
difference $i$ except at cost $O_\epsilon(w^{-1/2})$,
since a unit translation costs the peak atom by
unimodality and extra trials mix bounded translations.
On agreement the heights differ by less than $\epsilon$,
so the cutoff laws differ by $O(\epsilon+2^{-w/3})$.
Send $w$ to infinity and then $\epsilon$ to zero.
The crossing comparison now makes the means Cauchy.
Lipschitz approximation on the compact circle gives
the claimed weak limits.

For nonnegative phase tests of Lipschitz constant
at most $2^{w/100}$ the numerator is nondecreasing in
the cutoff. Crossing down from arbitrarily high starts
to $w$ and separately to $w+1$ therefore gives
$$
 \tfrac12\mu(g)-O_A(w^{-A})\le B_g(w)
       \le 2\mu(g)+O_A(w^{-A}).                            \tag{3}
$$
Finally, on any one label the mean of $|M|^4$ with
zero weight elsewhere is $O(w^2)$. Iterate (2) down
to $\sqrt w$, testing $\min(1,|M|^4/(16w)^4)$ with
large $A$. The crossing time has exponentially small
tail beyond $Cw$ by the fair binomial bound. Up to
$Cw$ the maximal absolute fair sign sum has fourth
moment $O(w^2)$ by the maximal inequality, and the
remaining clock is at most $16\sqrt w$. The same
estimate for all labels together follows by the same
recurrence with every label accepted.

## The weighted cover

Use the line mark $D(x)$ at the selected target and
$a(x)=D(x)/x$. By the
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_proof|proof of L15106]]
the marks lie in $[D_*,1]$ with $D_*>0$ absolute.
Extend $G(s)=g(-\log s\bmod\Delta)$ from $[D_*/2,2]$
by constants. Put $\epsilon=C2^{-H}$ for a sufficiently
large absolute $C$. For each positive remaining odd
count $p$ take the union $U_p$ of intervals
$$
 [D(x)-La(x),D(x)]
$$
over selected odd starts with this count and
$2^{h_0}\le x\le L/\epsilon$, $h_0=\lfloor H/10\rfloor$,
where $L\ge1$ is the absolute block constant of L15106.

Outside length exponentially small in $H$, every point
of the closed line mark neighborhood of radius
$\epsilon$, shifted left by $3\epsilon$, belongs to
$\gg H$ different $U_p$. Here we use “A positive
fraction of the dates” and “On a single path” of
L15106. To see why the restrictions are valid, choose
a selected witness with mark exceeding the shifted
point by between $\epsilon$ and $5\epsilon$. All
suffixes through its visit are selected, also under
first stopping. The exceptional sets for bad blocks
are bounded using all first visitors. The good block
starts above $\epsilon^{-1/4}$ in octave $h$ and has
length at most $h/2$. Thus its contributing sites
have log height at least $h/2\ge h_0$. Their remaining
odd counts are distinct and the residual bound in
that proof gives the required upper cutoff.

For each point of each union choose a shortest witness.
In octave $h$ put $k=\lfloor\alpha h\rfloor$ for a
sufficiently small fixed $\alpha>0$. Discard starts
where either $x$ or $x+1$ enters by $k$, of exponentially
small fraction. If both agree in site and odd count
at $k$, then $j=\operatorname{ord}_2(x+1)<k$ since
$x$ is odd. Both starts have the same selection,
duration and count. Removing $j$ halvings from $x+1$
gives a shorter selected odd witness no larger than
$x$. Even a designated even site cannot interfere,
since both paths avoided entry through $k$. Its interval
$$
 [D(x)+(1-2^j L)a(x),D(x)+a(x)]
$$
contains the original one. This contradicts minimality
unless the new witness lies below the lower cutoff.
That exception requires $j>h-h_0$. Include all classes
with $2^{\min(k,h-h_0)}$ dividing $x+1$. Together with
disagreement classes modulo $2^k$ their fraction is
$$
 O(h^{-1/2}+2^{-\min(k,h-h_0)})
$$
by [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
at displacement one and zero offset. Agreement depends
only on the class by the affine formula.

In every such binary class with $i$ odd departures,
the images after $k$ steps form one class modulo
$q=3^i$ in an interval of $n=q2^{h-k}$ integers
starting at $n+O(q)$. Compare after $\lfloor h/4\rfloor$
more steps with the full interval by L13897 with
exponent $A+2$ and delay fraction $1/10$. Choose
$\alpha$ small enough for the modulus bound and
$\alpha<.005$. Early stops on the original class
through the total delay cost exponentially little
even after the loss $2^k$, by decreasing $\alpha$.
On the full image interval the same argument works
even charging $O(3^k)$ for a restriction, since the
octave indices are at least $h-k-O(1)$. Corrections
on discarded prefixes cost $O(h2^{H/100000+k+h/4-h})$
after weighting. Thus by positivity and (3) at the
upper endpoint the selected mean in the class is
$O_A(\mu(g)+h^{-A-2})$.

Each interval costs $O(2^{-h})$ times its endpoint
weight up to exponentially small total error by the
Lipschitz bound. Enlarge the last octave to a full
one for counting. Each start occurs in one group,
and the fractions sum to $O(\sqrt H)$ through
$h\le H+O(1)$. Therefore
$$
 \sum_p\int_{U_p}G(s)\,ds\ll_A
         \sqrt H(\mu(g)+H^{-A}).
$$
Divide by the multiplicity. Shifting back costs
$O(\epsilon 2^{H/100000})$ on a bounded interval.
Every nearby phase lifts to the line neighborhood
by multiplying a mark by a factor between
$2^{-2^{-H}}$ and $2^{2^{-H}}$. The bounded Jacobian
and positivity prove (a).

## Unfolding the two samples

Fix a rotation $r$. On the second side always use
$F_z,\rho_z$ translated by $r$. On the first use
$F_y,\rho_y$ in (b), and $K_u,\nu_u$ for any one
$u\in P(y)$ in (c). Write $I(H)$ for the intersection
length of the two closed neighborhoods at depth $H$.
Every visitor stops by the visit. A label visiting
the target determines a fixed suffix from that label
to the target. Appending it adds a constant phase
since the two marks multiply. The possible label sets
on the two sides are disjoint.

Take $w=1000H$ and replace each measure for the moment
by a sample through $2^w$. Use the floor of a uniform
real in $[0,2^w)$, ignoring zero and the bottom partial
integer or top rounding errors at cost $O(2^{-w})$.
Retain the octaves
$$
 w-j-1\le s<w-j,\qquad 0\le j\le\lfloor20\log H\rfloor
$$
of the real log $s$, losing $O(H^{-20})$. Use the
phase
$$
 c_v+M-s\pmod\Delta
$$
where $c_v$ is $\log v$ plus the suffix phase and any
rotation. This differs from the true phase by
$O(2^{-w/2})$, since $t-\theta J_t=M+\Delta J_t$.
The resulting laws have densities for $m$ by partition
into fixed labels and clocks.

In (b) further restrict both sides to labels through
$R=H^{.04}$ plus $S$, and $|M|\le K\sqrt w$ with
$K=H^{.04}$. By (1) and the fourth moment this costs
$O(R^{-.023}+K^{-4})$. In (c) use no further cut.

For the two resulting densities $b_1,b_2$ we have,
uniformly in the additional translation $\beta$,
$$
 \int b_1(e)b_2(e+\beta)\,dm(e)
 \ll
 \begin{cases}
 R^2 K &\text{in (b)},\\
 1 &\text{in (c)}.
 \end{cases}                                               \tag{4}
$$
Indeed fix an octave pair, labels and clock difference
$d$. Matching the phases prescribes $s'-s$ modulo
$\Delta$ with only $O(1)$ possible lifts on these
octaves. Each lift is a translation with Jacobian one.
At given $s,s'$ the individual clocks are determined,
so summing the pairs with this difference costs no
further factor. The log densities are $O(2^{-j})$
and $O(2^{-j'})$. With these factors removed, dominate
the allowed part by the entire first octave using
$U=2^{s-(w-j-1)}$, whose log Jacobian is bounded.
The scales have ratio with log $O(\log H)$ and minimum
log comparable to $w$. In (b) sum $O(w^{-1/2})$ over
$O(K\sqrt w)$ differences and $O(R^2)$ label pairs.
In (c) the first label is fixed. Sum the assumed
bound over all differences for cost $O(a_v)$ at
second label $v$, then sum in $v$. Finally sum the
geometric octave weights.

## Comparing lengths

Convolve both densities with the same symmetric
triangular probability kernel of radius $2^{-2bH}$
for fixed $b=10^{-6}$, obtaining $f_1,f_2$. Estimate
(4) persists by averaging translations. Their supports
lie in the respective depth $bH$ neighborhoods because
of the flooring error. Convolve the indicator of
$f_1\le f_2$ with that kernel to get $g$, of Lipschitz
constant $O(2^{2bH})$. Use $g$ and $1-g$ respectively
in (a), translating tests as needed. They sum to one
on the intersection. Bound each limiting integral
above by twice its sample mean plus $O(H^{-5})$ by
(3). The flooring error after testing is negligible.
The sum of the retained integrals is exactly
$\int\min(f_1,f_2)\,dm$ by symmetry. Thus by
Cauchy-Schwarz and (4),
$$
 \sqrt H I(H)\ll
 \begin{cases}
 R\sqrt{K I(bH)}+R^{-.023}+K^{-4}+H^{-5}
       &\text{in (b)},\\
 \sqrt{I(bH)}+H^{-5}&\text{in (c)}.
 \end{cases}                                               \tag{5}
$$
Part (a) with test one bounds $I(bH)$ by $O(H^{-1/2})$.
Thus in (b) we obtain $I(H)\ll H^{-.5009}$. In (c)
we obtain $I(H)\ll H^{-1}$ by induction since $H I(H)$
is bounded by a fixed multiple of
$1+\sqrt{bH I(bH)}$.

For (b), majorize the second neighborhood by a linear
ramp equal to one there and zero outside depth $H-1$.
Use (3) to bound its first measure by the sample at
$w=1000H$ with error $O(H^{-5})$ and a constant factor.
Now truncate only that sample at $R=K=H^{.00025}$.
For each retained label and clock its translated log
density is bounded by a constant, since each octave
wraps boundedly often and its weight is geometric.
After flooring errors the tested part lies in the
intersection at $H-3$. Hence the required mass is
$$
 \ll RK\sqrt H\, I(H-3)+R^{-.023}+K^{-4}+H^{-5}
 \ll H^{-.000005}.
$$

## Removing the clock cutoff in (c)

Set $A(H)=\nu_u(r+F_z[H])$. Let $T(H,K)$ be the
supremum over $|w-1000H|\le2$ of the fraction through
$2^w$ stopping at $u$ with phase in $r+F_z[H-1]$
and $|M|>K\sqrt w$. Use the same ramp and single-clock
density estimate as in (b). Since $I(H-3)\ll H^{-1}$
and only one first label occurs, for $K\ge1$,
$$
 A(H)\ll K/\sqrt H+T(H,K)+H^{-4}.                          \tag{6}
$$

For the tail take a phase majorant supported at depth
$H-2$, linear across the gap from depth $H-1$. Iterate
(2) down to $w/2$. The landing height $w'$ is within
two of $1000H/2$. The chance that the fair accumulated
clock exceeds $K\sqrt w/10$ in absolute value is
$O(K^{-4})$ by the maximal fourth moment. Indeed the
crossing time has exponentially small tail after $Cw$,
whose contribution even to its fourth moment there
is negligible. On this exceptional event the remaining
phase test costs $O(A(H/2)+H^{-4})$ by (3), using its
support. Otherwise the residual clock must exceed
$1.2K\sqrt{w'}$ in absolute value. Bound the remaining
test directly by the corresponding indicator to get
$$
 T(H,K)\le T(H/2,1.2K)+C K^{-4}A(H/2)+O(H^{-4}).            \tag{7}
$$
The first coefficient is one. Iterate to a scale in
$[H^{1/4},2H^{1/4}]$. The remaining tail is empty for
large $H$ since $1.2^{(3/4)\log H}/H^{1/8}\to\infty$
and $|M|\le16w'$ at that scale. The summed errors
cost $O(H^{-1})$. In (6) this bounds $\sqrt H A(H)$
by $O(K+1)$ plus
$$
 C'K^{-4}\sum_{j\ge0}2^{(j+1)/2}1.2^{-4j}
     \sup_{1\le h\le H/2}\sqrt h A(h).
$$
Choose $K$ fixed large enough to make the coefficient
below one half. Induction gives $A(H)\ll H^{-1/2}$,
uniformly in $u$ and the rotation. For unrestricted
visitors to $y$, retain labels through $\sqrt H$
plus $S$. The discarded mass is $O(H^{-.023/2})$
by (1), also in the limit by testing continuous
functions. Sum the single-label bound with each
fixed suffix phase appended. There are only
$O(H^{.977/2})$ retained labels by the octave entropy
count for $D$, so this too costs $O(H^{-.023/2})$.

For finite samples use a ramp at depth
$\min(H,N/1000)$ and the upper comparison of (3)
at height $N$. The wider neighborhood costs only
a constant factor in each bound since $N\ge H$.

## The finite optimum

For fixed odd units $y,z$ as in (c), the modulus-one
case of [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
supplies $\gg 2^N/y$ strict visits by $5N$ for all
large $N$, taking a fixed central time window since
$2/\Delta<5$. The single-label bound thus gives the
upper estimate.

Set $q=\lfloor(H-\log z)/\Delta\rfloor$ and
$\ell=(3/4)^q/z$. Then
$2^{-H}\le\ell<(4/3)2^{-H}$. By “The lower estimate
and uniformity” of L15106 on the full mark interval,
the row $(t,J_t)=(2q,q)$ gives $\gg_z2^H/\sqrt H$
first visitors to $z$. The row constant is positive
since $3\nmid z$ and the marks are bounded below.
All satisfy $x=D_z(x)/\ell\le2^H$ and $2q<6N$.
The marks are spaced by at least $\ell$. Taking logs
preserves this up to an absolute factor and gives
a bounded range. Thus the circular neighborhoods of
radius $2^{-H}$ have bounded overlap. Their union
has length $\gg_z H^{-1/2}$. Averaging its rotations
against the first list proves the matching lower bound.
