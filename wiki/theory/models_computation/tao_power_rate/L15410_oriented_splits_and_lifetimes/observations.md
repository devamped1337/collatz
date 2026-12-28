---
name: theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations
desc: |
  Counts and affine relations at spaced dates transfer to an
  integer experiment at the last date, together with permanent
  agreement, labels and bounded visits. This identifies the true
  mass at infinite lifetime.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T15:18:50Z
---

# theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/observations

***

Use the integer hypotheses of [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]].
We use its [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|fair path and selection estimates]]
and the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|fixed-list odd residue estimate]],
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|prefix comparison]] and
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases|separated scales comparison]] of L15409.

## What can be observed

At any date $a$ take the least index $L$ of minimum count.
Record all counts and the intercepts
$$
 T^a(x+k_i)-3^{J_i(a)-J_L(a)}T^a(x+k_L).
$$
These are known from the low $a$ bits by the word formula and
determine the classes of equal $Z_i(a)$. At $m$ use the following
**terminal experiment**. Take a fair prefix through $m$, then
choose the lowest row uniformly among the integers in its actual
interval
$$
 2^{-m}3^{J_L(m)}([X,2X)+k_L)+U_L .
$$
Recover the remaining sites from the intercepts and continue on
positive integers with the recorded counts. Use arbitrary terminal
data on exceptional prefixes with an empty integer interval or
where a required site is nonpositive. For first visits use the
terminal future with prefix clocks added. The discarded branches
below include every possible earlier visit to a fixed bounded set.

For bounded $r$ take observation dates through $m$, including
$m$, with successive spacings at least $B^{0.76}$. Replacing the
original integer experiment by this one costs $O_C(B^{-C})$ for
each fixed $C>0$ in total variation for the joint record of

* counts and intercepts at the observation dates,
* the indicator of permanent disagreement and all labels of L15409,
* the visits at or after $m$ to any fixed $[1,K]$ with sites,
  dates and odd counts.

In the last item one can retain the entire list. Once the first
visit is known the rest follows by iteration. All visits before
$m$ to this bounded set may be reported as absent within the
same error. One may instead ask for just counts and intercepts
at any two dates through $m$ without a spacing restriction.

In the growing range one may retain the entire prefix through
the selection date $l$, select a pair by any rule on that prefix
and take all subsequent records and terminal tests for the pair
alone, using its own lowest row. Require the first subsequent
observation to be at least $N^{1-\eta/4}$ dates after $l$, with
at least $B^{0.76}$ dates between later observations. The
two-date comparison for any one fixed row or pair needs no
selection.

## Proof of the comparison

In the bounded case telescope the node experiments of L15409,
now using all rows. Cut the fair tree early when any count
differs from half the date by more than $B^{0.51}$. The total
fair probability of these cuts is smaller than every inverse
power of $B$ by binomial tails. Bound any continuation test by
one there. On the remaining tree the minimum log length $w$ is
at least $B^{0.90}/2$, each interval begins at least at its own
length, and the count spread is at most $2B^{0.51}$. Thus all
rows avoid any fixed bounded set through the delays below.

Put $u=\lfloor B^{0.60}\rfloor$, $v=\lfloor B^{0.70}\rfloor$.
At a step whose child is at least $u$ dates before the next
observation pass to a fair child as in L15409. The new lowest
row has one prescribed trit or none since the minimum count
increases by at most one. Apply erasure at that child with
delay $u$ and $\rho=0.95$. The largest log slope is
$O(B^{0.51})=o(u^\rho)$. Sites and counts at that delay determine
all subsequent tests including eventual agreement by persistence
and all requested visit data by avoidance. The earlier records
are held fixed.

When the next observation is $a\le u$ dates away read the entire
block at once. The lowest integer has uniform low $a$ bits up
to $O(2^{a-w})$. They determine the record at the observation
date. Given the bits the new lowest row is uniform in its new
interval in a class modulo $3^b$, where $b\le a$ is the increase
in minimum count. Indeed the old progression of step $2^a$ maps
to a progression of step $3^b$, and all remaining rows follow
by their exact affine relations. Apply erasure with delay $v$
and $\rho=0.95$ since $u=o(v^\rho)$. It ends before the next
observation. At $m$ itself all future tests are still determined
after this delay, including all visits since no site can reach
$[1,K]$ through the delay. The count and intercept record at
$m$ is preserved by the replacement. If date zero is requested
its record is deterministic. All errors telescope over $O(B)$
steps for arbitrary bounded tests, which gives the claimed total
variation bound.

For just two records separated by less than $B^{0.76}$ use one
block from at most $u$ dates before the first through the second.
Its length is at most $u+B^{0.76}$ and no erasure is needed at
its end. For wider separation the previous argument stops at the
second record without terminal tests.

In the growing range read the actual low $l$ bits, fair within
$O(2^{l-B})$. All sites stay large through this prefix since
$l=o(B)$. After pair selection the lower site has at most $l$
prescribed trits and the log length is at least $B-l$. Use
erasure on the pair with delay $\lfloor N^{1-\eta/4}\rfloor$
and fixed $\rho<1$ so close to one that
$\rho(1-\eta/4)>1-\eta/2$. Both log slopes and the log modulus
are $O(l)$. The delay fits before the first subsequent record
and is $o(B)$. From the unrestricted pair experiment at $l$
telescope the bounded-list argument. After the initial erasure
only the two selected rows remain. The delays $u,v$ above fit
each later spacing of at least $B^{0.76}$. The cut mass is negligible
since under the common fair continuation we may impose count
bounds on all $r$ original rows. This proves the comparison
without any growing-list erasure assumption.

## Interpolating the grid

Use a grid ending at $m$ with spacings between $B^{0.79}$ and
$2B^{0.80}$ by dividing the remaining interval into nearly equal
integer lengths. In the bounded case start at $l$. In the growing
case start at $a_0=l+\lceil N^{1-\eta/4}\rceil=o(B)$ and retain
the prefix through $l$.

On each grid interval the centered count of each row differs
from its value at the left endpoint by at most $B^{0.45}$
outside probability smaller than every inverse power of $B$.
Apply the two-date comparison separately on each row to the
left endpoint and each intermediate date. Use the binomial tail
and sum over rows and dates. On fair bits the same bound is
immediate. The maximum gap through $l$ is $o(\sqrt N)$ except
on mass $o(C_I/\sqrt N)$ by the fair maximal estimate and the
low-bit comparison. In the growing case extend this bound to
$a_0$ by the same low-bit comparison and the binomial maximal
bound on each row, since $a_0=O(N^{1-\eta/4})$. Hence on the
survival scale the grid paths interpolated from zero differ from
the original paths by $o(1)$ in uniform norm. The same argument
controls the increments of either selected centered count after
$l$, with initial value read at $l$.

Take a grid date $t'$ with $t'/N\to s>0$. The probability of
integer survival there with three or more classes at $l$ is
$o(C_I/\sqrt N)$ by the fair estimate summed over surviving pairs
and the comparison. In the growing case test each possible pair
separately with the prefix event and sum. On exactly two classes
at $l$, the selected pair represents the whole family thereafter.
The two representatives also give the label vector since all
rows avoid the fixed set through $l$. Thus on survival to $t'$
the fair path and cut result transfers to this grid with mass
$(1+o(1))2C_I/\sqrt{\pi sN}$. For now record a lifetime through
$m$ rounded up to the next grid date if finite by $m$, and the
symbol infinity if still running. Persistence makes this
observation possible from the partitions alone.

## The mass at infinity

On fair bits the probability of survival to $m$ is asymptotic
to $2C_I/\sqrt{\pi N}$. Among its survivors the selected gap at
$m$ exceeds $B^{0.48}$ in absolute value with probability tending
to one by the Rayleigh endpoint law. Impose the count bounds
above through $m$ and $U_i(m)\le B^{14}$ at cost $o(C_I/\sqrt N)$
by binomial tails and the first moments. The remaining intervals
at $m$ are within fixed positive multiples of their lengths.
The log lengths equal $B^{0.90}+O(B^{0.51})$ and the gap is at
most $2B^{0.51}$. It exceeds the square root of the smaller log
length by a factor tending to infinity. The large-gap comparison
of L15409 gives permanent disagreement with probability $1-o(1)$
uniformly in those terminal experiments. In a class the intervals
coincide since the counts and affine sites agree. Thus the lowest
row of a bounded family gives the same experiment as that of
its two representatives. The comparison yields
$$
 \Pr_{\rm octave}(m<\tau_I<\infty)=o(C_I/\sqrt N).
$$
In particular the symbol in the rounded lifetime and the
indicator of a true infinite lifetime can be used jointly.
On the fair side replace every lifetime exceeding $m$ by infinity.
The limiting $\zeta$ has no atom at one, even for conditioning
duration one. This gives exactly $\zeta_*$ and its infinity
indicator. The rounding mesh and the final interval from $m/N$
to one vanish. Continuity of the scalar limiting path controls
the constant extension there uniformly over the repeated entries.

For arbitrary $t\le m$ of the card bracket it by grid dates.
The masses differ by $o(C_I/\sqrt N)$ by the survival estimates.
On survival through the later date the classes are unchanged
from $l$ to that date up to negligible conditional error. The
modulus bound and absence of a limiting zero gap at $s$ give
the same orientation at $t$ with probability tending to one.
For $t>m$ use the bound on finite late agreement directly.
The events of survival through $m$ and of infinite lifetime
therefore have relative symmetric difference $o(1)$.
The same is true of having more than one **site** at $m$.
This follows from the log-ratio bound below without transferring
the sites themselves at $m$.

## Logarithms and labels

Impose $|J_i(a)-a/2|\le B^{0.51}$ through $m$ in the actual
integer experiment by the two-date comparison for individual
rows, a binomial tail and a union bound. The word formula gives
$$
 T^a(x+k_i)\ge 2^{B-\gamma a-\theta B^{0.51}}
               \ge2^{B^{0.90}/2}.
$$
The total correction to the increments $-1+\theta e$ of the
logarithm along any row is $O(B2^{-B^{0.90}/2})$, since each odd
step contributes $\log(1+1/(3z))$ at site $z$. The initial log
ratios are $o(1)$ since $\log(1+k_r)=o(B)$. This proves the
vertex replacement for the whole matrix. It also shows that
the two different counts at $m$ give different sites on the good
integer histories. A single counted class always gives one site.

On retained histories an absorbed family at $m$ has one common
label since no row could have visited the fixed set earlier.
The terminal interval differs from its octave
by relative $o(1)$, so the law is $\nu+o(1)$ in total variation
after adding known clock readings. On survival at $m$ the two
representatives have normalized intercept at most $1+2B^{14}$
by the word formula, since
$2^{-m}3^{J_i(m)} k_r=o(1)$ there. The gap $g$ lies between
$B^{0.48}$ and $2B^{0.51}$ outside negligible relative mass.
Use the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_proof|small-pair terminal argument of L15409]].
Replace the lower interval by its octave and the upper site
$3^gY+I$ by $3^gY+R$ with $R$ uniform in $[0,3^g)$ independently.
The translation bound costs $o(1)$ at a quarter of the minimum
log length since $\log(2+|I|)=O(g+\log B)$. Separated scales
then give $\nu\otimes\nu+o(1)$ uniformly. The terminal errors
are multiplied by survival mass at the conditioning grid date.
The large-gap result permits the same assignments jointly with
the true lifetime and indicator. This proves the label assertion
in the discrete metric even for a varying family size.
