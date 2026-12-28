---
name: theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/negative_walk
desc: |
  An extra moment after conditioning on a negative walk.
  The Fourier estimate uses complete Bernoulli blocks. The
  trit comparison uses a separate conditional law of ladder words.
tags: []
sources: []
created: 2026-12-26T08:03:27Z
updated: 2026-12-26T08:17:16Z
---

# theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/negative_walk

***

For [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_index|L15436]]. Use $P,Q,x,L,a,G$ and $h$ from
[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_proof|the word cut]]. We show $h\in L^u$ for some
$u>r$ when $\theta>\log_3 2$. The calculation uses the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|path estimate]] and
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|selection argument]] of L15435.

## 1. The negative walk as independent words

A ladder word has negative total $L$ and every proper nonempty
suffix has positive $L$. Read backwards it ends at the first
strictly negative partial sum. Hence the $P$ weights of ladder
words sum to one and their length has an exponential tail by
negative drift and bounded increments. Concatenations are
uniquely parsed from the right.

Under $P$ given $E_-$ the bits are independent successive
ladder words with these probabilities. Indeed take the maximum
over positive dates. The first word through that date is a
ladder word. Conversely such a word followed by a path in
$E_-$ realizes that maximum. Every proper nonempty prefix
has sum below the total, by the suffix condition. The
probability of this event before conditioning is $P(w)c_-$,
which gives the assertion by iteration.

Each descent undershoots by at most $x$. In a concatenation
of at most $k$ ladder words every prefix sum is nonpositive
and the total at least $-kx$. Thus each suffix of length $j$
has count at least $xj-kx$. The same real sum as for records
gives $Y(w)\le C_x3^{kx}G(w)$, so the multiplicity at a
given root for fixed length and count is $O_x(3^{kx})$.

## 2. Long blocks

Here is a useful extension of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
for fixed $v>1$. Use probability weights $w_i$ on each block
of ordinary strings as there. Let $k_i$ count $O$ letters and
$\mu_I$ be the offset probability vector for an interval of
blocks through their full count. In counting norms pay

$$
 c_i=\max(\|w_i\|_v^v,3^{-(v-1)k_i})
$$

when $k_i$ is bounded by a fixed constant. One may also admit
blocks with no count bound by paying $c_i=\|\mu_{\{i\}}\|_v^v$.
For ordinary length $d_I$ the excess

$$
          E_I=\ln\left(\|\mu_I\|_v^v/\prod_{i\in I}c_i\right)
$$

still satisfies $E_I\le o(d_I)$ uniformly. For nonnormalized
weights multiply each cost by the $v$th power of the block
mass after using the normalized law.

Indeed $E_I$ is subadditive. At a cut the lower trits have
the left law and on each occupied residue the remaining trits
have a mixture of translates and unit dilates of the right
law. Use convexity on each residue. Each single block has
excess at most a fixed $C_0$, and every cost is at least
$3^{-(v-1)k_i}$. If the upper limiting excess per length were
$\beta>0$, take lists of length $d$ with excess $\beta d+o(d)$.
Every sublist has excess at most
$(\beta+\epsilon)d_I+C_\epsilon$. Isolate blocks of ordinary
length above $R$, total length $T_R$, and use this bound on
the intervening gaps. There are at most $d/R$ isolated blocks.
Thus

$$
 \limsup_{d\to\infty} T_R/d\le
 \frac{\epsilon+(C_0+C_\epsilon)/R}{\beta+\epsilon}.
$$

It tends to zero as $R$ increases and then $\epsilon$ decreases.
Now condition on the actual strings in the long blocks.
Split those into individual fixed letters of weight one.
There are no new adjacent $O$'s. Apply L14301 with count bound
$R$ and average using convexity. Every short block costs at
most $c_i$, since merging atoms and taking a mean both give
lower bounds for the second kind of cost. Hence the total
excess is at most $o_R(d)+(v-1)(\ln3)T_R$, a contradiction.

## 3. A subexponential estimate

Let $W_j^-=P_j h$, with $P_j$ the trit projection.
For $v$ in an open interval about $r$ there is $\zeta>0$ with

$$
        \sum_{w\ \mathrm{ladder}}P(w)a(w)^{v-1}e^{\zeta |w|}<1.
                                                                    \tag{1}
$$

At $r,0$ the sum is the probability of ever descending below
zero under $Q$ by reversal. It is strictly below one by
positive drift, using a long initial run of ones followed by
an exponential supermartingale. The part at length $H$ is
$O(e^{-cH})$ by bounded independent increments and positive
drift. Since $|\ln a(w)|=O_p(H)$, continuity gives (1).

We claim $\ln\|W_j^-\|_v=o(j)$ for such $v>1$.
Stop at the first ladder word bringing the total count to
at least $j$. Apart from probability at most $3^{-2j}$,
both the number of words and total duration are at most
$C_1j$ for large fixed $C_1$. Use an exponential moment of
minus the count, which is positive with positive probability,
then a positive exponential moment of the duration over that
many draws. The discarded density is at most $3^{-j}$.

At fixed number of words group them in batches of $k$ with
a possible shorter end. Split each batch by bit length $H$
and count $d$. Restrict the last batch to crossing on its
last word without renormalizing. This condition is local
once previous batch counts are specified. Unique parsing
makes the bit strings distinct. At each specified pair
their total weight is at most one and (1) gives

$$
 3^{(v-1)d}\sum_w P(w)^v
       =\sum_w P(w)a(w)^{v-1}\le e^{-\zeta H}.
$$

Expand bit zero as $E$ and one as $EO$. For $H\le Rk$ pay
the first cost in Section 2 with bound $Rk$, contributing
at most one to the Haar norm after conversion. For $H>Rk$
the actual residue cost contributes at most

$$
              C'_x3^{kx(1-1/v)}e^{-\zeta H/v}
$$

by the multiplicity bound. Choose fixed $R$ large enough
that the sum of this over $H>Rk$, $0\le d\le H$, is
$O(e^{-c k})$. The whole list has ordinary length between
$j$ and $2C_1 j$ and projection down to $j$ trits contracts
the norm. The triangle inequality therefore gives an upper
bound for the retained norm of

$$
 C_1j\exp(o_{R,k}(j))
  \left((Rk+1)^2+O(e^{-ck})\right)^{\lceil C_1j/k\rceil}.
$$

Let $j$ increase, then $k$, proving the claim.

## 4. Observing a fixed depth in a long bit string

Choose $u_+>u>r$ in the interval of Section 3 close enough
to $r$ to take

$$
 (1-1/u)/2<\alpha<1-1/r,\qquad \alpha\le1/2.
$$

Suppose $\|W_n^-\|_u$ is unbounded. For any law $\mathbb P$
of $n$ trits $X$ supported where $W_n^->0$, let
$K=D(\mathbb P\Vert U_n)$ with $U_n$ uniform, and
$L_-=\mathbb E_{\mathbb P}\ln W_n^-$.
By the finite entropy identity as in
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|the extremal law calculation]],
the limiting supremum $a_*$ of $L_-/K$ as $K\to\infty$
over all depths and laws satisfies

$$
 1/u\le a_*\le 1/r,\qquad
             \sup_j\ln\|W_j^-\|_{1/(a_*+\epsilon)}<\infty          \tag{2}
$$

for small $\epsilon>0$. Indeed $L_-\le K$, and
$W_n^-\le P_n f/c_-$, with $f\in L^s$ for every $1<s<r$
by L15435. Take a sequence with $K\to\infty$ and
$L_-/K\to a_*$.

Use a deterministic number $N$ of complete $t$-bit blocks
under $P$, with independent Haar remainder, observing only
$n$ trits. First fix $t$ large. For the binomial count $d$
and $v=1/(1-\alpha)<r$,

$$
 \mathbb E_P(3^d/\tbinom td)^\alpha
       \le(t+1)^\alpha B_v^{t/v}<1
$$

by Hölder, giving the path test. The common ternary scale
exponent is zero by the count-one words whose first two
possible positions give difference $2^{t-2}$.
Use the original numerators in the Fourier recursion here.
The reference subtractions in L15435 change each mask by
a phase and leave its modulus unchanged.

Let $W$ be the observed density in this experiment. For
each $n$ take $N$ so large that $W\ge P_n f/2$ on the
support of $P_n f$. Indeed the probability of fewer than
$n$ ones tends to zero, and the quotient is finite.
All estimates below are independent of this choice of $N$.
Thus $L=\mathbb E_{\mathbb P}\ln W\ge L_-+\ln(c_-/2)$.

Given $X$, sample the full count list $D$ by its posterior
in this finite Bernoulli experiment, then sample the reverse
Fourier path of [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|Sections 3 and 4 of the mixed norm argument]].
Use the partial-segment formula there at the first crossing
of depth $n$. Subsequent original blocks contribute forced
zero lifts in reverse. If the total count falls short of $n$,
assign the unused trits test one. The entropy penalty thus
applies to exactly $N$ dates with the full count law.

Let $H_D$ denote this conditional density on the $n$ trits.
The posterior identity and data processing give

$$
 L=\mathbb E\ln H_D-K_D-I(X;D),\qquad K_D\le K-L .
$$

Indeed the joint divergence from the true count and trit law
is $K-L$, since its posterior is unchanged. Write $S,C_{\rm ph},B_{\rm ph}$
for the path entropy, mask cost, and energy. Squared prefix
values telescope as before, but now

$$
 2L=S-C_{\rm ph}-2K_D-I(X;D)
            +\left[\mathbb E\sum_i\ln T_i-I(X;D,E)\right],         \tag{3}
$$

with carries $E$ and local trit tests $T_i$.
Here $I(X;D,E)$ compares the conditional trit law given both
lists to $\mathbb P$ alone. For fixed lists factor both laws
over the same trit segments. The bracket is at most $K$ by
comparison to uniform, and is also at most

$$
 C_t\mathbb E\sum_i\sqrt{k_{j_i}h_i},\qquad
 k_j=D(\mathbb P(X_{j:\min(j+t,n)}\mid X_{<j})\Vert
                                       U_{\min(t,n-j)}).
$$

Use the mean-one test and Pinsker as in (5) of the mixed norm
argument. Sum only over segments of positive visible count,
with $j_i$ their first physical trit, starting at zero. These
indices are distinct. Write $k_j^{(1)}$ for the one-trit
cost. By the chain rule $k_j$ is the conditional expected
sum of these costs over the next at most $t$ trits, and
$\mathbb E\sum_j k_j\le tK$.

By the path penalty at $\alpha$, the first bracket bound,
$K_D\le K-L$, and eventual positivity of $L$,

$$
 B_{\rm ph}+K_D+I(X;D)+\mathbb E\sum_i h_i=O(K).
$$

Here the lift entropy bound and localization on
$\mathcal A_{m,\kappa}$ follow from Sections 2 and 3 of
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|the path estimate]]. The divergence of $D,X$
from independent reference labels times uniform trits is
$K_D+I(X;D)+K=O(K)$.

## 5. Marking the observed trits

In reverse block dates use centered intervals $[i-m,i+m)$
inside $[0,N)$ at centers of positive visible count. Let
$J$ be the physical trit interval of those blocks, capping
cumulative counts at $n$. Put $i\in E_0$ if some suffix in
physical order of $J$ has

$$
        \sum_j\ln(3\mathbb P(X_j\mid X_{<j}))\ge\delta m/(8t).
$$

At fixed labels each such test has reference probability
at most $2tm e^{-\delta m/(8t)}$ given preceding trits.
These bounds multiply for disjoint block intervals, since
their visible trits are disjoint.

Under the changed law the expected number of centers with
$\sum_{j\in J}k_j\ge\delta m$ outside $E_0$ is
$O_\delta(e^{-c_\delta m}K)$. To avoid conditioning on
label-dependent intervals first consider every deterministic
trit interval of length at most $2tm$. For each length the
expected number reaching cumulative $k_j$ of $\delta m/2$
is $O_{t,\delta}(K)$ by overlap. Stop after reaching this
cost. For the relevant event the remaining cost is at least
$\delta m/2-t\ln3$. Conditionally at that stop, except with
exponentially small probability this forces remaining
one-step cost at least $\delta m/(4t)$. Indeed

$$
 k_j-\sum_{j\le h<\min(n,j+t)} k_h^{(1)}
$$

is bounded, has mean zero given $X_{<j}$, and is known by
date $j+t$. Use the bounded martingale difference estimate
in each residue class modulo $t$, allowing $O_t(1)$ across
the last endpoint. The one-step log likelihood then falls
below the test threshold only at exponential cost by the
conditional exponential bound of
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|Section 5 of the mixed norm argument]].
Each physical interval arises from at most $2tm$ centers
since their visible starts are distinct and inside it.
This and the number of lengths cost only polynomial factors.

Apply [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|the interval selection estimate]].
The expected lift entropy on unmarked successful centers
divided by $K$ tends to zero in the sequence limit and then
$m\to\infty$. Take the expanded and merged windows for the
marks, specifying their trit endpoints as well. Their trit
schedule $\mathcal S$ has expected number of components
$O_\delta((1+K)/m)$, expected length $O_\delta(1+K)$, and
entropy $O(1)+o_m(1)K$.

## 6. Moving the cuts to whole ladder words

Given $X$, independently of the previous labels and lifts,
sample an auxiliary ladder sequence by its posterior under
$\mu_-$, the law given $E_-$. Its joint divergence with the
trits from its own reference is $K-L_-=O(K)$.
Call a cumulative count of whole ladder words a renewal point.
Expand each component of $\mathcal S$ out to the nearest
renewal points, leaving endpoints already hit unchanged.
Clip at $0,n$ and merge overlapping or touching intervals.

The resulting schedule $\mathcal R$ satisfies the same
three bounds as $\mathcal S$. To see this fix a schedule $s$
with $b_s$ components. For a prescribed ordered disjoint
list of consecutive-renewal intervals of positive lengths
$l_i$, its reference probability is at most
$\prod_i C e^{-c l_i}$. At the first hit of each prescribed
left endpoint the next positive increment has an exponential
tail even after skipping zero words. Iterate using independence
at each hit, allowing touching intervals. Let $V_s$ be the
total length of distinct intervals straddling endpoints.
Specify each interval once, at its first straddled endpoint,
by length $l$ and one of at most $l$ offsets. Give a null
symbol elsewhere. Summing the preceding bound with half the
exponential rate gives $\mathbb E_{\rm ref}e^{cV_s/2}\le
(1+\sum_{l\ge1} Cl e^{-cl/2})^{2b_s}$.

The mean divergence of the ladder law given $\mathcal S$
from its reference is at most $K-L_-+H(\mathcal S)$.
Hence $\mathbb E V_{\mathcal S}=O_\delta(1+K)$.
The extra description costs $O(b_s+\sum_i\ln(2+l_i))$ bits.
Use $\ln(2+l)\le\omega l+C_\omega$ and decrease $\omega$
after increasing $m$ to prove the entropy estimate. Expansion
does not increase the number of components.

## 7. Likelihood at the cuts

For a fixed final schedule $s$ let $H_s(X)$ be the joint
density of the trits and the event of hits at all **interior**
partition boundaries under $\mu_-$. Since the auxiliary
sequence has its original posterior given $X$,

$$
 \Pr(\mathcal R=s\mid X)\le H_s(X)/W_n^-(X),\qquad
 L_-\le\mathbb E\ln H_{\mathcal R}(X)+H(\mathcal R).
$$

Factor $H_s$ over successive pieces. At a piece use only
the trits and required hits through its endpoint, divided
by the corresponding quantity at the preceding endpoint.
The trits through a hit are known at the first such hit.
The continuation after it is fresh. Dropping the next hit
requirement majorizes the conditional subdensity by a
mixture of translates of unit dilates of the fresh $W_j^-$
at the piece length $j$. This argument also works at the
last piece where no hit at $n$ is required.

Given the final schedule let $K^*$ be the total mean trit
divergence and $K^*_{\mathcal R}$ its part on the expanded
intervals. Then $K^*\le K+H(\mathcal R)$. Use (2) on gaps
and the bound $\ln\|W_j^-\|_{u_+}\le\tau j+C_\tau$ of Section 3
on the intervals. The entropy inequality on each piece gives

$$
 \begin{aligned}
 L_-\le{}&(a_*+\epsilon)K^*
     -(a_*+\epsilon-1/u_+)K^*_{\mathcal R}\\
 &+\tau\mathbb E|\mathcal R|
     +O_{\epsilon,\tau,\delta}(1+(1+K)/m)+H(\mathcal R).
 \end{aligned}
$$

Divide by $K$, take the sequence limit, then $m\to\infty$,
then $\epsilon,\tau\downarrow0$. Since $a_*>1/u_+$,
$K^*_{\mathcal R}/K$ tends to zero in the first two limits.
The sum on $\mathcal R$ of the expected conditional $t$-trit
costs is at most $tK^*_{\mathcal R}$ plus $O_t(1)$ per
component by the chain rule. The expected divergences from
the unconditioned kernels summed over **all** $t$-trit starts
are at most $t I(X;\mathcal R)$. Uniform entropy continuity
and Pinsker as in Section 6 of the mixed norm argument now give
$\mathbb E\sum_{j\in\mathcal R} k_j=o(K)$ in the same limits.

## 8. Removing interference

Partition into bins of $m$ reverse dates as in that section.
At most $2\sum|x_{i+1}|^2/(\kappa m)$ bins meet
$\mathcal A_{m,\kappa}$, and a tested center interval includes
all visible starts of its bin. Thus bins with a tested sum
below $\delta m$ cost at most $2\delta B_{\rm ph}/\kappa$
in expectation. Ignore at most $2m$ end dates. On other
centers use the exponentially small exception in Section 5,
negligible lift entropy on unmarked successes, and negligible
trit divergence on the marked ones by Section 7.
Cauchy–Schwarz on these parts and on the complement of
$\mathcal A_{m,\kappa}$ gives $o(K)$ for the interference
bound in (3). Take successively the sequence limit,
$m\to\infty$, $\delta\downarrow0$, and $\kappa\downarrow0$.

By (3), the path penalty, and $1/\alpha-2\ge0$,

$$
 2L\le(1/\alpha-2)K_D+o(K)
                   \le(1/\alpha-2)(K-L)+o(K).
$$

Thus $a_*\le\limsup L/K\le1-2\alpha<1/u$, contrary to (2).
The bounded $u$-norms of the trit projections prove the
extra moment.
