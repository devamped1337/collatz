---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/ranks
desc: |
  Compare two projection norms on one deterministic schedule.
  Continue unmarked means after early stops so all unsummed
  errors are charged to exits.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/ranks

***

We prove the step from fixed ranks to all $j=o(b)$ in
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|the proof]] of [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]].
At this induction step (1) there is available at fixed
ranks, at every short rank for smaller lists and at large
spread for the current size. We also have its two-list
estimate (2).

It suffices to treat bounded spread divided by $\sqrt b$
by subsequences. Reanchor at row one. For the iteration
allow $d_1=0$ and
$$
 S(0)=\sum_{i>1}|d_i|\le2\sqrt b L^{.03},\qquad
 L=\ln b,\quad \zeta=.002,\quad \eta=10^{-5}.
$$
Compare upper and lower ranks
$$
 b/L^{2\zeta}\le p=o(b),\qquad q=\lfloor b^{1-\eta}\rfloor .
$$
All little-oh bounds are uniform for $p/b$ under a fixed
upper envelope tending to zero and at least $3L^{-\zeta}$.

## The three comparisons

Use deterministic even block lengths with $w=b-\gamma t$
at each boundary $t$, without reanchoring within the
schedule. Choose each next length in
$[.01v,.02v]$ with $v=w/L^\zeta$, stopping at the first
boundary $n_*$ of height at most $q/2$. The number of
blocks is $O(L^{1+\zeta})$. Let $t_s$ be the first
boundary at height at most $s(1+2/L^\zeta)$ for
$s=p,q$, and $t_*$ the first at height at most $qL^\zeta$.
Then $t_p<t_*<t_q<n_*$ and the switch heights at $t_s$
are at least $s(1+1/L^\zeta)$ since the fractional
decrease lies between $.001L^{-\zeta}$ and
$.005L^{-\zeta}$. The last height is at least $q/3$.

An exit of one list is the first boundary after time
zero through $t_*$ with
$$
 S(t)=\sum_{i>1}|p_i(t)-p_1(t)|>\sqrt w L^{.03}.
$$
Write $\pi$ for its probability under the full schedule.
It is defined even on paths where comparisons end earlier.
In a pair of lists either exit counts, with probability
at most $2\pi$ by sublist consistency. Draw the full
schedule in every experiment, even after stopping a
comparison.

1. For $\|P_p H\|_2^2$ take two copies, independent through
   $t_p$, then common. At a first exit before $t_p$ end
   immediately if $w\ge pL^\zeta$, otherwise defer the
   end to $t_p$. At a first exit from $t_p$ onward end
   immediately. With no exit continue to $n_*$.
2. For $\|P_q H\|_2^2$ use the same construction switching
   at $t_q$. End at a first exit without deferral or else
   at $n_*$.
3. For a single copy on cells of rank $q$, end at a first
   exit or at $t_*$.

Before a switch the two points in one cell are independent,
and the block update applies separately to their two cell
averages. At the switch, including a deferred end there,
use a single common point henceforth. The cost integrated
over cells is $O(L^{-\zeta/2})$ by (3) in the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|transfer argument]]. Indeed the row
heights are between $s$ and $s+O(s/L^\zeta)$. Exponents
exceeding $b^{.56}$ in modulus at any boundary can be
discarded at cost smaller than every inverse power by
marginal tails, independently of the cells. Subsequent
transfers use the entire interval. Before the switch
$w-s\ge w L^{-\zeta}$ for large $b$, so the log length
after losing $s+O(b^{.56})$ still exceeds ten block
lengths. This holds also for the single copy until $t_*$.
Every retained total spread is at most $2b^{.56}$, within
the allowed power $.62$ of ten block lengths. The two
anchors have identical shifts. Deterministic scalars
cancel between the copies with the second conjugated.

## Auxiliary comparisons for unmarked lists

For an unmarked test write $m_{A,t}$ for the current
whole-interval mean in list $A$. Write
$$
 U_{A,t}=\mathbb E[m_{A,n_*}\mid p_A(t)]
$$
for the **unrestricted** continuation on the same schedule,
also defined on any sublist with the induced partition.
When a two-copy comparison ends early, including a deferred
end at $t_p$, start a separate comparison of means for
each list from that boundary. None is needed for the third
comparison. The auxiliary roots have total mass at most
$8\pi$. Their purpose is to bound the first mean of
$|m_{A,t}-U_{A,t}|$ summed over those roots.

At an auxiliary boundary with $S_A\le\sqrt w L^{.03}$,
use a single transfer on $I$. The error in the comparison
of means is at most the transfer error plus the conditional
expected error at the next boundary. Otherwise split the
ordered exponents at consecutive gaps exceeding
$\sqrt w L^{.03}/k^2$, where $k$ is the original number
of rows. There is at least one cut and every child meets
the small-distance condition at this same boundary.
The [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|large-spread argument]] gives
$m_{A,t}=\prod_G m_{G,t}+o(1)$ for a partition respecting
the split, and $o(1)$ if a block spans children.

The same factorization holds for $U_{A,t}$. In the
remaining $O(w)$ steps every cross-child gap stays above
half the threshold except at conditional cost
$O_k(L^{-.06})$ by the maximal inequality. At terminal
height those gaps still separate and exponents are
$o((q/3)^{.61})$ outside negligible tails. Factor the
terminal mean by the same large-spread argument. Then
factor the expected product of terminal means by the
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance|covariance estimate]], including its
smoothing step. The squared threshold dominates $w$, and
the schedule meets the size and number conditions there.
By consistency the factors are precisely the $U_{G,t}$.
Thus a split costs $o(1)$ plus the sum of the children's
errors, or just $o(1)$ for a spanning block. Each root
admits at most $k-1$ splits, so all qualitative costs are
$o(1)\pi$. These bounds are uniform over all admissible
future schedules. The values of $U$ are used in the proof
only after the lengths are fixed.

## Choosing the common lengths

At each boundary first process all endings and splits.
Use the laws of all active comparisons, primary and
auxiliary, at their actual masses. These depend only on
previous deterministic choices. In a two-list comparison
count the two internal distance sums, whether the next
blocks are separate or common. Exclude cross-list distances.
Their exclusion is the reason for the two-anchor form of
the real estimate.

Keep each contribution $S/\sqrt w$ frozen when its list
ends, splits or is discarded, and add the new lists'
contributions separately. At every deterministic boundary
the total expectation, including these frozen quantities,
is $O_k(L^{.04})$. Before an exit this follows from the
threshold. The excess on an exiting block costs at most
a constant times the largest centered count increment
divided by the square root of its starting height. Its
first mean is $O_k(\sqrt{\ln L})$ by conditional subgaussian
tails and a union bound over $O_k(L^{1+\zeta})$ blocks,
including branches. A deferred end proceeds from below
$pL^\zeta$ to at least $p$. After $t_*$ without an exit
the continuation goes from at most $qL^\zeta$ to at least
$q/3$. In either stretch each gap changes in first mean
by $O(\sqrt{w_{\rm start}})$ by the conditional second
moment, and the denominator loss is $O(L^{\zeta/2})$.
Thus auxiliary roots too have the claimed integrated
bound. Their children start within threshold, and there
are at most $2k-1$ lists including ancestors per root.
This proves the expectation estimate, also at intermediate
stages of selecting the lengths.

For $M_l$ the integrated internal distance after a temporary
fresh block of length $l$, the ratio condition for (6)
of the transfer argument now follows from
$M_l\ll\sqrt w L^{.04}$ and $w/v=L^\zeta$. Use that
length choice simultaneously. In the potential just
described each active numerator increases weakly in
expectation, and $\sqrt{w/w'}\ge1+cL^{-\zeta}$ for the
next height $w'$. Thus the total expected increase is
at least $cL^{-\zeta}M_n/\sqrt w$ for the chosen length
$n$, including blocks on which an exit occurs. Additions
of lists never reduce the potential. Summing (6) over
the entire schedule costs at most
$$
 O\left(L^{-3+\zeta}+L^{-.08+.04+3\zeta/2}\right)
                  =O(L^{-.03}).                         \tag{3}
$$
This includes all auxiliary transfers. Applying the
auxiliary inequalities backwards from zero error at $n_*$
bounds the sum over auxiliary roots of the first means
of $|m_{A,t}-U_{A,t}|$ by $O(L^{-.03})+o(1)\pi$.

## Removing the stops

For $s=p,q$ let $Y_s$ be the expected product, second
factor conjugated, of the two unrestricted terminal tests
at one common uniform point. The count experiments are
independent through $t_s$, then common. We claim
$$
 \left|\|P_sH\|_2^2-Y_s\right|
 \ll (s/b)^{1/3}+L^{-\zeta/2}+\epsilon(b)\pi,              \tag{4}
$$
where $\epsilon(b)\to0$ uniformly in the chosen envelope.

At the switch all cross gaps are at least $2d_s$ in
modulus, $d_s=\sqrt b(s/b)^{1/3}$, except with probability
$O((s/b)^{1/3})$ by the maximal atom bound for independent
binomial counts through $t_s\asymp b$. The gaps then
remain above $d_s$ except at additional cost
$O(s/d_s^2)$ by the martingale maximal inequality. These
are unconditional errors. From the first internal exit,
at least one gap of size $\sqrt{w_{\rm exit}}L^{.03}/k$
or greater remains above half that size in modulus until
the end except at conditional cost $O_k(L^{-.06})$,
since only $O(w_{\rm exit})$ steps remain. Thus one list
has separating spread at every later retained boundary.
The last error is multiplied by $O(\pi)$.

For a stop before the switch the height exceeds
$sL^\zeta/2$ and the stopped integral is an inner product
of rank-$s$ projections. Replace the exiting projection
by zero for marked tests or by its mean for unmarked
tests, by (1) in the large-spread case. The result is
zero or the product of the two current means. At or after
the switch including a deferred end, the point is common
and $d_s/\sqrt w\to\infty$. By the two-list estimate (2)
in the main proof we obtain the same conclusion. The
error is $o(1)$ per retained exit, uniformly since
$w\ge q/3$ and $b^{.56}=o(w^{.61})$.

Apply that same two-list estimate at the terminal date
on all histories with early ends. In the marked case
this discards their contribution to $Y_s$. In the
unmarked case we get the product of terminal means.
Condition at the later of the switch and the early end.
At that boundary with cross gaps at least $d_s$, factor
the conditional expectation of this product by the
covariance estimate at cost
$O(s/d_s^2+b^{-\eta})$. This uses only current gaps.
The exceptional set can be dropped in first mean before
averaging back. If the early end preceded the switch,
the two experiments between those dates are conditionally
independent given the ending data. Thus in both cases
averaging to the end date $t$ gives
$U_{A,t}U_{C,t}$. The auxiliary bounds replace these by
the current means at total cost $O(L^{-.03})+o(1)\pi$.
Together with the switch error and (3) this proves (4).

For the unrestricted $Y_s$ use the covariance estimate at
the switch with terminal functions at fixed $z$, including
smoothing and integration. The errors are
$O((s/b)^{1/3}+b^{-\eta})$. By independence through the
switch the resulting two factors have precisely the two
marginal count laws under the full deterministic schedule.
They are the same at both ranks. Subtract (4) to get
$$
 \|P_pH\|_2^2-\|P_qH\|_2^2
 \ll (p/b)^{1/3}+L^{-\zeta/2}+\epsilon(b)\pi.             \tag{5}
$$

## Iteration toward fixed ranks

For a fixed positive integer $J$ let
$D(b,d,p;J)=(\|P_pH\|_2^2-\|P_JH\|_2^2)_+$.
If $J<q$, the third comparison gives, uniformly on cells,
$P_qH=\mathbb E[\chi P_qH_{\rm end}]+O(L^{-.03})$ with
$|\chi|=1$ and zero contribution on discarded histories.
Apply $P_q-P_J$ and Jensen's inequality. On an exit the
projected norm tends to zero by the large-spread case,
using $\|(P_q-P_0)H_{\rm end}\|_2$ in the unmarked case.
Indeed $q/w\le2L^{-\zeta}$ there. On retained nonexits
reanchor at $t_*$, giving
$$
 b'=w+\theta p_1(t_*)\sim q L^\zeta,\qquad
 d_i'=p_i(t_*)-p_1(t_*),\qquad
 \sum_i|d_i'|\le2\sqrt{b'}(\ln b')^{.03}.
$$
Thus (5) bounds $D(b,d,p;J)$ by
$$
 C((p/b)^{1/3}+L^{-\zeta/2}+\epsilon_1(b)\pi)
   +\mathbb E[\mathbf1_{\rm retained,\ no\ exit}
                       D(b',d',q;J)]                      \tag{6}
$$
with $\epsilon_1(b)\to0$. If $q\le J$, drop the last term
by monotonicity and (5).

Start with $p=\max(j,\lceil b/L^\zeta\rceil)$. After the
initial step the rank divided by the new height is
$O((\ln b')^{-\zeta})$ and at least $(\ln b')^{-2\zeta}$.
Log heights decrease by a factor at most $1-\eta/2$ for
large heights. Iterate until the next lower rank is at
most $J$ or the comparison ends. The inverse powers in
(6) after the initial ratio sum to
$O((\ln J)^{-\zeta/3})$ by geometric summation backwards.
The exit probabilities weighted by the probabilities of
reaching their respective comparisons sum to at most one.
Indeed the continuation mass from each parent is at most
$1-\pi$, including possible discards before exits. A final
application with no continuation may use all remaining
mass. Thus the terms with unspecified rates cost at most
$C\sup_{u\ge J}\epsilon_1(u)$. Let $b\to\infty$ and then
$J\to\infty$. The fixed-rank assertion and monotonicity
give (1) of the main proof.
