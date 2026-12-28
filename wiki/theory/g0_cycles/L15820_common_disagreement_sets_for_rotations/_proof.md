---
name: theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/_proof
desc: |
  Compare different phase paths after trimming the
  right ends of marked intervals. For short offsets
  use separate periodic references. Pass from a finite
  partition to a common set of dates.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/_proof

***

We first prove bounds for a fixed number of disjoint
marks as in the [statement](_index.md). On each mark
the letters agree with the letters at its chosen offset.
We then pass to neighborhoods for the entire family.

## Time and height on a lap

Use $h$ for shortcut time (the number of halvings)
and $r$ for the number of odd departures. For ordinary
steps use $(d,p,C)=(0,1,1)$ at an odd site and
$(1,0,0)$ at an even site in $2^d x'=3^p x+C$.
For an odd return use $(g,1,1)$. The total multiplier
of a positive lap is $3^r/2^h<1$ since there is a
positive affine addition. For integer laps in the three Collatz readings,
$$
             h-\theta r
        =\sum_{x\ {\rm odd}}\log(1+1/(3x))=O(\log(N+2)).       \tag{2}
$$
The odd departures are distinct, so the harmonic
bound applies. Thus all total exponents are $O(N)$
in the three readings. On an integer path of $N$ odd
returns with initial log $o(N)$ we likewise have
$h\le2N+o(N)$ from $3x+1\le4x$ and the final state
being at least one. On a shortcut lap $h=N$ even for
rational states. On a partial-step lap or path use
$(d,p,C)=(3,2,0),(7,3,11)$ for $P,R$.

The real log heights from above are $O(N)$ on every
lap used below, also for rational shortcut cycles.
At any cut the lap gives the state as an integer carry
divided by the positive integer $2^h-3^r$ with $h,r$
the step totals in that reading. The carry is at most
$O(N)2^h3^r$ by expansion. For the partial steps there
must be an $R$, since $P$ alone strictly increases.

## Offsets in one cluster

In each of the first three readings, unwrap the cluster
as offsets $d_0+e_i$ with $0\le e_i\le w=o(N)$.
Use the lap itself for $x$ and the lap starting at
offset $d_0$ for $y$. Cut at a marked start if there
are marks. Discard marks of length at most $w$. On each
remaining mark $[a_i,b_i)$ take the two intervals
$$
     [a_i,b_i-w),\qquad [a_i+e_i,b_i-w+e_i).
$$
All resulting marks lie in order inside their respective
laps.
The two positions on a matched pair are different
phases, so the starting states differ by minimality of
the lap. The two gap lengths between successive marks
differ by at most $w$ in this reading, including across
a seam if the laps are repeated. The total lengths lost
per lap are $o(N)$.

Repeat the comparison for $t$ laps, first keeping $t$
fixed. Use [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] with $c=0$ for shortcuts, $c=1$ for
odd returns and $c=1/(1+\theta)$ for ordinary steps.
The clock in each case is a positive constant times
the count of the letters in this reading. After applying
the estimate divide by $t$, take the upper limit as
$N$ grows and then let $t$ grow. This removes the two
initial heights $O(N)$ and preserves any denominator
charge per lap. The multiplicity of any departure is
at most $t$ on either path. No estimate uniform in $t$
is needed.

### Shortcut steps

Use the forward estimate with $Q=q$ and
$S\le\gamma$ times the odd count of the piece. Let $p$
be the matched odd count and $m=r-p$ the count in the
unmatched portion of either phase. Use $L$ for the
unmatched length, including trimming for now. This gives
$$
            N-L\le\gamma(r+m)+k\log q+o(N).
$$
Since $r<N/\theta$ and $m\le L$, this is the first
inequality of (1). Replacing $L$ by its value before
trimming costs $o(N)$.

### Ordinary steps and odd returns

Let $H,p$ count marked halvings and odd departures
and put $m=r-p$. Use (1) of [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] with $Q=1$ and
no optional omissions. In the comparison over $t$ laps
let $S_*$ be the sum of the suffix gains over both
lists of gaps and the marks once. Put $F_x,F_y$ for
the increments of $f$ over the full paths and $F_I$
for the total increment on matches once.
On each piece $V=S-\Delta f$. Thus the corresponding
sum of reverse costs equals $S_*-F_x-F_y+F_I$.
As the left side of (1) there is $tH+cF_I$, cancellation
gives
$$
          tH\le S_*-c(F_x+F_y)+O(N)+o_t(N).
$$
The endpoint term $O(N)$ has a constant independent of
$t$. By (2) here $|F_x|+|F_y|=O(t\log(N+2))$. For odd
returns the gain of a suffix is at most $\gamma$ per
odd departure. For ordinary steps the same holds with
an additional one per piece, since the suffix has at
least its number of odd steps minus one in even steps.
Consequently $S_*\le t\gamma(p+2m)+O(kt+1)$ and
$$
                         H\le\gamma(r+m)+o(N).
$$
Also $H\ge p-O_k(1)$ since there are no consecutive odd
departures on an ordinary path. Thus $m\ge br/\theta-o(N)$.
For odd returns $N=r$ and the unmatched length is $m$.
For ordinary steps use (2) to get
$$
   L=h-H+m\ge r+b m-o(N),\qquad N=(1+\theta)r+o(N).
$$
These give the clustered bounds.

## Short offsets

Use [[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]] on one path. For a cyclic mark unwrap a shorter
signed offset about zero. For an open path use the stated
positive offset and the continuation. The word between
the two starts gives a periodic reference of different
starting state because the actual starts are different.
For shortcuts, ordinary steps and partial steps the
period exponents are $o(N)$ immediately. For odd returns,
pass to a subsequence on which every marked length
divided by $N$ converges. Omit those with zero limit.
Each remaining mark contains a number of full copies of
its period tending to infinity. Since its total shortcut
duration is $O(N)$, the period duration is $o(N)$.
Omitting the other marks costs $o(N)$ odd dates, which
is all that will be counted in this reading.

For laps start at a marked boundary and repeat as before.
There are at most $kt$ marks, so the forward estimate of
[[theory/g0_cycles/L15819_separate_references_for_marked_intervals/_index|L15819]] gives, with the gaps now cyclic,
$$
                  H\le \sum_G S(G)+k\log q+o(N).                \tag{3}
$$
Here $H$ denotes the total marked exponent of two. In
each integer case $q=1$. A path of initial log $o(N)$
uses the same bound without repetition, adding any final
gap cost. With no marks the required lower bounds are
immediate.

- For shortcuts $H=N-L$ and $\sum_G S(G)\le\gamma L$.
  This gives the second bound of (1) and the integer
  assertion. A word with just one odd letter per $N$
  steps has returning state $1/(2^N-3)$ at the odd
  letter. The other states are its multiples by powers
  of two. The lap has least length $N$ and lag one gives
  just two adjacent disagreement dates. Taking their
  complement as one mark proves sharpness. For a fixed
  escape with log speed $g$, one has $\log x_j=gj+o(N)$
  uniformly through the horizon. Each suffix gain is at
  most the log increase there by positivity of the
  additions. Thus $\sum_G S(G)\le gL+o(N)$.
- At odd dates each marked letter costs at least one
  halving and each gap contributes at most $\gamma$ per
  unmarked letter. Thus $N-L\le\gamma L+o(N)$.
- At ordinary dates a suffix has at least its number
  of odd departures minus one in even departures. Thus
  $H\le\gamma m+o(N)$, $p\le H+O_k(1)$, so
  $\theta p\le\gamma r+o(N)$ and
  $H+p\le2\gamma r/\theta+o(N)$. On a lap divide by
  $N=h+r$ and use (2). On an open path use instead
  $H+p\le2\gamma m+o(N)$ and $2m\le L+O_k(1)$.
- In the partial-step reading only $P$ increases $f$,
  by $u$. Hence
  $$
     2\theta\,\#P(I)+7\,\#R(I)
                 \le u\,\#P(\text{whole word})+o(N).
  $$
  Every marked letter on the left costs at least
  $2\theta$. On a lap the negative total gain
  $uN-(4-\theta)\#R$ implies $\#R>\rho N$.
  This proves both partial-step bounds.

## A common set for all the offsets

Partition the circle or the unit interval into a fixed
number of cells of equal length less than $\epsilon/2$.
Whenever a cell contains a point farther than $\epsilon$
from one of the disagreement sets, mark all its dates
using that offset. All letters in the cell agree with
their shifted counterparts. The number of marks is
bounded solely in terms of $\epsilon$. The complementary
cells lie in $B_\epsilon$ and their total length agrees
with the unmarked fraction up to $O_\epsilon(1/N)$.
The preceding bounds prove the table and the path
assertions. For rational shortcuts with $\log q=o(N)$
the bounded number of marks absorbs the denominator
charge. In particular all sets in the family are
nonempty eventually under the assumptions of the
neighborhood bounds.

For a family of nonempty compact sets take the function
giving the maximum distance from a point to the members.
It varies by at most the Hausdorff distance of the
families. Upon convergence of families its sublevel
set at any fixed positive threshold contains those for
the approximating functions at half the threshold
eventually. Decrease the threshold to zero and use
continuity of measure from above. Conversely all the
sets are in a compact metric space, as are their
nonempty compact subsets in the Hausdorff metric and
the families in that metric once more. This compactness
follows by taking finite nets at scales tending to zero,
subsequencing for which net balls are met and taking
all limits of selected points. Any violation for a fixed
threshold would persist along a convergent subsequence
and the limiting intersection would lie inside all the
violating sublevel sets eventually. This proves the
equivalence.
