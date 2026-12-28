---
name: theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof
desc: |
  Pass strict arrival estimates to ternary targets. Split
  at the last tilted maximum to control all inverse words.
  Compare long blocks with independent gaps after that cut
  and use the offset grids to bound local dimensions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|fixed-target and path laws]].
We use the strict arrival estimates of L13814 and the ternary
estimates of L13756 and L13779. The first-visit measure and
the strict real section enter only in Sections 4 and 9.

## 1. Strict lists

The inverse gap $g$ consists of $g-1$ doublings followed by
an inverse one. Write $z_G$ for the ternary endpoint of $G$.
With the notation of the statement, a list of $j$ gaps is
admitted precisely on the cylinder
$$
 z\equiv U_j=\sum_{i=1}^j3^{i-1}2^{-h_i}\pmod{3^j},
 \qquad z_G=(z-U_j)/w_j .                                      \tag{5}
$$
Indeed the first trit tests the first branch, and applying
it leaves the analogous congruence for the remaining gaps.
Consequently $R_j$ is the density on depth-$j$ cylinders
of the ternary series with independent gaps of mass $2^{-g}$.
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
the densities converge almost everywhere and in $L^p(m_3)$
for $1\le p<2$. Every $R_j$ is the cylinder average of the
limiting density. We still need its value at individual points.

Put $\sigma=1/128$, $\theta=\log_2 3$, and
$\tau=\theta/(1-\sigma)<8/5$. Tilt each prefix weight
by multiplying it by $2^{\sigma h_i}$. A strict list has
tilted weights below one at every nonempty prefix, equivalently
$h_i>\tau i$. For bits require the test at every date. This
is the same test on the completed gaps, since a zero decreases
the tilted weight. Write $W_n(F)$ for the sum of $w_G$ over
strict lists of length $n$ at $y$ satisfying $F$, and $W_n$
for their full mass.

There is a continuous function $s_0(z)$, zero on nonunits
and comparable to one on units by absolute constants, such
that, uniformly in $y$,
$$
 \begin{aligned}
 W_n&=s_0(z)+O(n^{-6}),\\
 3^e W_n(z_G\equiv u\bmod3^e)&=s_0(z)+O(n^{-6})
                       &&(0\le e\le\beta n),\\
 W_n(P_G y\in B)&\longrightarrow m(B)s_0(z),\\
 t\#\{G\text{ strict}:w_G>t,\ P_G y\in B\}
    &=m(B)s_0(z)/(2c)+o(1) &&(t\downarrow0).
 \end{aligned}                                                  \tag{6}
$$
Here $\beta>0$ is absolute, $u$ is arbitrary, and $B$ in
the last two lines is a fixed product cylinder. The last
line holds with $\ge$ too, with error $o(m(B))$ even for
$d,e\le\eta\log_2(1/t)$, where $B$ fixes $d+1$ binary digits
and $e$ trits and $\eta>0$ is sufficiently small.

To see this, approximate $y$ by positive odd integers $v$
tending to infinity and tending to $y$ in both local
coordinates, using the Chinese remainder theorem. On each
admitted finite list the physical inverse sites are
$x_i=(v-U_i)/w_i$. Admission and endpoint cylinder tests
stabilize. The physical strict tests of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Sections 1 and 3]]
are $w_i2^{\sigma h_i}<1-U_i/v$. They stabilize too, since
a positive power of three cannot equal a rational power
of two. On these physical lists $v/x_n\ll w_n$ by the
product bound there. The sum of the weights before admission
at fixed length $n$ is $3^n$. Dominated convergence therefore
passes each fixed row, with any fixed digits, to the sums above.

In L13814, proof (7), take the constant test one. With
$d=e=0$ this compares physical row masses at $n+1,n$ with
error $O(n^{-7})$ uniform in the integer target. Their limit
is $\kappa_v=2c b_v$ by Sections 4 and 5 there, with $b_v$
the coefficient of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]].
The summed error is $O(n^{-6})$. Thus the same convergence
holds on the lifts, $\kappa_v\to s_0(z)$, by first choosing
a fixed large row. Each lifted row depends on only its first
$n$ trits, so the uniform limit is continuous. The bounds
on $b_v$ give the asserted bounds on $s_0$. With $d=0$ and
$e\le\beta n$, proof (7) compares the normalized restricted
row to row $n-1$, giving the second line after reducing
$\beta$. For fixed $d,e$ it compares the row to row
$n-\ell$ where $\ell\le d+1$ counts the ones in the
prescribed parity word. This gives the third line.

For the count use the integer cutoff $v/t$. Every physical
list counted has $h_j\le128\log_2(1/t)$ and the same bound
holds for homogeneous lists with $w_j\ge t$. Only finitely
many lists enter at fixed $t$. The physical count at cutoff
$v/t$ converges to the homogeneous count with $w_j\ge t$,
since $x_j/v=(1-U_j/v)/w_j\le1/w_j$. L13814 (1) now gives
the asserted uniform relative scale. Squeeze the strict
cutoff between the weak cutoffs at $t$ and $(1+\epsilon)t$,
reducing $\eta$ slightly and finally letting $\epsilon$
decrease to zero. The unrestricted strict mass and the
count times $t$ are absolutely bounded throughout, by (6)
and the finite duration bound away from zero.

We will also use, for nonnegative $F$ on ternary cylinders
of depth $q\le p/400$ and $p\ge1$,
$$
 \sum_{G\text{ strict},\ |G|=p}w_G F(z_G)
                 \ll p\int F\,dm_3 .                            \tag{7}
$$
This is L13814, proof (5), passed to the lifts at fixed
$p,q$. Appending $q$ gaps with no further strict tests
has total weight $R_q(z_G)$. Under $m_3$ their integrated
weight, with any restriction on the new list, is its fair
geometric probability by (5).

## 2. The pointwise sum

Call a list a record if its final tilted weight exceeds
all previous ones. Include the empty record. There are no
ties. Inverse bit records end at a one unless empty. Cut
any finite list or bit word at its unique largest tilted
weight, including the initial weight. This gives a record
followed by a strict part, and every such concatenation
has the indicated cut.

Over admitted records at $z$ set
$$
 \mathcal B(z)=\sum_G w_G,\qquad V(z)=\sum_G w_G s_0(z_G).
$$
We claim
$$
                       \mathcal B(z)\ll 1+V(z).                        \tag{8}
$$
Records ending at a unit cost $O(V)$. From any nonempty
record ending at a nonunit remove the final gap. It must
be one, since only that gap increases the tilted weight.
Split the remainder at its maximum into a record ending
at a unit and a strict list $W$. The endpoint of the
shorter record is a unit because there is a next gap.
The tilted weight of $W$ exceeds the reciprocal of the
tilted one-gap factor.

At any target the sum of the weights of these $W$ is
absolutely bounded. Indeed at length $k$ their duration is
at most $\tau k+O(1)$. For large $k$ the last
$l=\lfloor k/1000\rfloor$ gaps total less than $9l/5$
since the first $k-l$ are strict. Drop tests after $k-l$
except admission and this duration bound. Apply (7) at
$k-l$ with the continuation weight, which depends on
$l\le(k-l)/400$ trits. Its mean is exponentially small
in $l$ by the exponential moment bound for the lower tail
of independent gaps of mean two. The resulting $O(k e^{-a_1 l})$
is summable for some $a_1>0$. For bounded $k$ use $3^k$.
Restoring the deleted factor $3/2$ proves (8).

In $R_n$ each record contributes $w_G$ times the strict
row of length $n-|G|$ at its endpoint, zero if $|G|>n$.
In the count of gap lists times $t$ it contributes $w_G$
times the normalized strict count at threshold $t/w_G$.
The same decompositions keep the final cylinder test.
When $V<\infty$, (6) and (8) allow dominated convergence.
When $V=\infty$, Fatou gives divergence on every nonempty
cylinder. Thus $R=V$ everywhere and (1) holds, first for
cylinders, then by uniform approximation at finite $R$.
At infinite $R$ use a positive cylinder minorant of any
nonnegative continuous test of positive mean. The uniform
bounds follow from (6) and (8). For all bit words append
any number $k\ge0$ of inverse zeros to a gap list. In
$tN_t$ the extra factors are $2^{-k}$ with gap threshold
$2^kt$. Their sum gives the factor two in (2), with
divergence already from $k=0$ when $R=\infty$.

The expression for $V$ is a sum of nonnegative continuous
functions, each extended by zero off a clopen domain.
Hence $R$ is lower semicontinuous. The empty record gives
the unit lower bound. Off units no nonempty gap list is
admitted. Fatou in $R_{n+1}=K_1R_n$ gives $K_1 R\le R$.
Where $K_1 R$ is finite, $R_n\ll1+R$ and $\sum_g r_g=3$
allow dominated convergence on branches, giving equality.
Where it is infinite equality already holds. All these
normalized counts and masses are dominated by a constant
times $1+R$, giving the norm assertions so far by L13779.

## 3. Stopping tests

Read a strict bit word in forward order from its source
and write $B_i$ for the weight through $i$ bits, with
$B_0=1$. Write $w$ for the final weight.
Call the word odd when its first forward bit is one, so
it is a nonempty gap list read in reverse. From (6) the
normalized count $t\#\{w>t\}$ on strict odd words has
limit $b=s_0(z)/(2c)$. Each prescribed initial string of
$L$ forward bits beginning with one gets fraction $2^{1-L}$
on this scale. Indeed it prescribes one odd residue modulo
$2^L$. Changing binary digit $i$ of the input flips parity
$i$ and preserves earlier parities, by the odd numerator
of the slope. On the inverse branches the source has the
prescribed forward parities. Removing words of fewer than
$L$ bits costs at most $t2^L$ before normalizing the class.
Thus the error per class is $o(2^{1-L})$ uniformly for
$L\le\eta\log_2(1/t)$ after decreasing $\eta<1/2$.
For arbitrary strict bit words the limit is $2b$, with
fair fractions for fixed strings, by adding initial forward
zeros. Words with exactly $k$ such zeros before a one have
normalized count $O(2^{-k})$, and all-zero words contribute
$o(1)$.

We need the following bound to replace a test of all
prefixes by a test of finitely many. For fixed $0<a_0<a_2$
and $d_0>0$, uniformly in $z$, on strict odd words,
$$
 \lim_{L\to\infty}\limsup_{t\downarrow0}
 \sum_{\substack{a_0 t\le w\le a_2 t\\
                  B_i\ge d_0\text{ for some }i\ge L}}w=0.       \tag{9}
$$
Put $H=\log_2(1/t)$. The number of bits is between $H-O(1)$
and $128(H+O(1))$. Up to $l=\lfloor\eta H/2\rfloor$
bits the preceding uniform bound on strings bounds the sum
by a constant times the probability of such an event in
independent fair bits with first bit one. This is $O(e^{-a_3 L})$
for some $a_3>0$, by summing exponential upper tails of the
number of ones since $\theta/2<1$.

If $i>l$ gives the event, the number $k$ of ones through
$i$ satisfies $k\ge\xi H$ for some fixed $\xi>0$ and all
sufficiently large $H$, as $i\le\theta k-\log_2 d_0$.
The last $k-1$ inverse gaps therefore total at most
$\theta k-\log_2 d_0$. Take $r=\lfloor\xi H/10^5\rfloor$.
Partition those final gaps from the end into blocks of $r$,
using only full blocks with at least $400r$ earlier gaps
in the whole word. At most $402r$ gaps are omitted. One
retained block must total less than $9r/5$ since $\theta<8/5$.
At its initial depth $p\ge400r$, (7) bounds the weight
through this block by $O(p e^{-a_4 r})$ for some $a_4>0$,
just as in (8). For any selected strict prefixes of mass
$D$ at depth $p$, extension by $r$ more gaps costs at most
$$
 D^{1/3}\left(Cp\int R_r^{3/2}\,dm_3\right)^{2/3}
                         \ll D^{1/3}p^{2/3}
$$
by Hölder, (7), and L13779. Keep strict prefixes at each cut.
Only a bounded number of blocks remain since the entire
duration is $O(H)$. Thus the weight stays exponentially
small in $H$ even after summing over possible depths and
block locations. This proves (9).

For $M_t$ the prefix tests in inverse order say exactly
$w\ge t\max_i B_i$. On strict words replace the maximum by
the one through $L$ forward bits, ignoring shorter words
at cost $o(1)$ for fixed $L$. Each fixed prefix gives
its corresponding threshold and fair fraction. The cost
of $w>Kt$ in the normalized count is $O(1/K)$. In the
remaining window (9) with $d_0=1$ bounds the error of
the replacement, since $t\le w$. For initial zeros apply
(9) after removing each fixed number of them, changing
the constants accordingly, and sum using $O(2^{-k})$ above.
The reciprocal maxima converge boundedly to $1/A$.
Indeed the fair products tend to zero by the law of large
numbers, so $a>0$. The strict contribution to $tM_t$
therefore tends to $2ab$.

For $E_t$ first use only strict gap lists. Write $G_i^+$
for the duration of the first $i$ complete gaps in forward
order. With $n$ gaps the test becomes
$$
 v=w/t<1,\qquad \max_{1\le i\le n} 3^i2^{-G_i^+}\le v .         \tag{10}
$$
Removing each nonempty forward gap prefix leaves a proper
inverse prefix, including the empty one. The part with
$v<\epsilon$ has weight $O(\epsilon)$. Deleting the final
inverse gap leaves a strict list of weight at least $t$,
of which there are $O(1/t)$ choices. At each such list
the possible final weights below $\epsilon t$ sum to at
most $2\epsilon t$. This also bounds the whole sum uniformly
on taking $\epsilon=1$.

On $\epsilon\le v<1$, partial summation of (6) gives
limiting weight $b\,dv/v$ on intervals, with independent
fair initial gaps in forward order. To prescribe finitely
many such gaps specify the initial bits through the next
one. A finite set of these prescriptions captures arbitrarily
close to their full probability. The full window limit
then controls everything omitted, including the words with
too few ones. Testing only the first $L$ gaps in (10)
misses at most the cost in (9) with $d_0=\epsilon$.
Sending $L$ to infinity and then $\epsilon$ to zero gives
the strict limit $bJ$, where for independent fair gaps
with partial sums $H_i$,
$$
 J=\int_0^1\Pr\{\sup_{i\ge1}3^i2^{-H_i}\le v\}\,\frac{dv}{v}.
$$
This integral is finite by the first-gap test.

Now sum over records as in Section 2. A fixed record
eventually passes all prefix tests. For $M_t$ it leaves
the strict problem at $t/w_G$ after extracting $w_G$.
For $E_t$ a record may itself realize first passage, giving
the factor one after extraction, or leave first passage to
the strict suffix at threshold $t/w_G\le1$, or contribute
zero. The first possibility disappears for each fixed record.
All remaining factors are uniformly bounded by the strict
estimates, also at threshold one by the last-gap bound.
Thus at finite $R$ the limits for $tM_t$ and $E_t$ are
$aR/c$ and $JR/(2c)$, with the same $1+R$ domination.
For $0<t<1$ we have $\int E_t\,dm_3=1$ since (5) weights
each first passage by its fair probability and the fair
gap products tend to zero almost surely. As $\int R\,dm_3=1$,
dominated convergence gives $J=2c$. Both coefficients are
positive, so Fatou gives infinite limits at infinite $R$.
The domination proves the remaining norm assertions of (2).

## 4. Integer targets

For a positive integer $z$ the unrestricted admitted bit
words correspond exactly to visits to $z$ by positive
integer starts, including repeated visits. Inverse
doubling gives an even start and the admitted other branch
gives a positive odd start. The weight at first visit is
$zD/x$, with $D=\prod 3u/(3u+1)$ over the preceding odd
departures $u$. Further visits multiply the weight by
$b_z<1$ per lap, since a lap has positive additive offset.

For a unit $z$ use the limiting mark measure of
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
For $3\mid z$ the only possible predecessors are successive
doublings, giving zero measure. At $X_0=z/t$ the joint
measure of $x/X_0$ and $D$ for visitors through $X_0$,
normalized by $X_0$, tends to Lebesgue measure on $[0,1]$
times $\mu_z$. Apply the mark limit at each fixed initial
fraction of $X_0$. For each $0<r\le1$ the boundary of
$x/X_0<rD$ has zero limiting mass. Thus the count with
this condition divided by $X_0$ tends to $r\int D\,d\mu_z$
and is bounded by $r$ since $D\le1$. Sum at $r=b_z^k$
for $k\ge0$ on cycles and use just $r=1$ otherwise.
Equation (2) gives (3), including finiteness. Before first
arrival the sites are distinct. By the elementary
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|occupation bound of L14150]]
their reciprocal sum is bounded by integrating
$10X^{1-\eta}/X^2$ from one to infinity with the positive
$\eta$ there. Thus $D$ is uniformly bounded away from zero,
proving the comparison.

## 5. Fixed laws and superharmonic functions

The image of Haar probability on odd binary inputs under
$P_g$ is Haar conditioned on the odd class with
$v_2(3b+1)=g$, of probability $2^{-g}$. On the ternary
side the branch maps its domain of mass $1/3$ onto all
ternary integers, taking conditional Haar to Haar. Thus
$K_1^*m=m$. A fixed probability $\nu$ integrates each
$R_n$ to one. Fatou gives $\int R\,d\nu\le1$, hence
finite $R$ almost surely under $\nu$. Integrate (1) for
the fixed-length rows by domination, first with $f=1$
and then with all continuous tests. This gives
$\int R\,d\nu=1$ and $\nu=m$. For $0<s<1$ the strict
lists alone make $K_s^n1$ diverge at every unit, since
their total first-power weight stays bounded below there
and each individual weight is at most $2^{-n/128}$.
A fixed probability must give positive mass to units
because $K_s1$ vanishes elsewhere. This contradicts Fatou.

For $h$ as in the statement approximate it from below by
increasing nonnegative continuous functions on $X$, for
example truncated infima on refining clopen partitions.
Iteration and (1) give $h\ge R\int h\,dm$ at every unit.
Unless $h=0$ identically its integral is positive by full
support. A finite value at a unit forces that integral
$k$ to be finite. Then $h\ge kR$ everywhere and the two
sides have the same integral. At each point with finite
$R$, their common averages on shrinking product cylinders
of trit depth $j$ equal $kR_j$, tending to $kR$ there.
Lower semicontinuity gives $h\le kR$ at that point.
If $R$ is infinite and $k>0$, the reverse bound already
forces equality.

At a point with $0<R<\infty$, all children have finite
$R$, and those with positive weight under $P$ have positive
$R$. Thus $P^n f=K_1^n(Rf)/R$. For continuous $f\ge0$
approximate the lower semicontinuous $Rf$ from below,
taking the product as zero at zeros of $f$. Equation (1)
gives $\liminf P^nf\ge\int Rf\,dm$. Applying this also to
$\|f\|_\infty-f$ gives weak convergence. The change of
variables above gives stationarity of $R m$ since branches
from zero density have zero total $K_1 R$. Integration
against any stationary probability gives uniqueness.

## 6. The last record and a uniform comparison

Fix $0<R(z)<\infty$. The probability of a gap prefix $G$
under $P$ is $w_G R(z_G)/R(z)$. For any fixed prefix length
these probabilities are also the limit of the prefix weights
in the full rows $R_N(z)$ divided by $R(z)$. Individual
weights converge by the endpoint limit, and the total
masses converge, so convergence holds in total variation
on the countable prefix space.

Words in row $N$ with a record after gap $k$ have total
weight bounded by $C\sum_{G\text{ record},\ |G|>k}w_G$,
by cutting at the last such record and using (6).
This bound tends to zero by (8). It carries to paths by
testing for a record after $k$ through any fixed later
date and then increasing that date. Thus there is almost
surely a last record. For the event $E$ that the path
is strict forever and any event $F$ on finitely many gaps,
$$
 R(z)\Pr_y(F\cap E)=\lim_{N\to\infty}W_N(F).                    \tag{11}
$$
Indeed strictness through $k$ instead of $N$ costs at most
the same record tail in each finite row. In particular
$R(z)\Pr_y(E)=s_0(z)\asymp1$. Given any positive-probability
choice of the last record prefix, the subsequent law is
the chain from its endpoint conditioned on $E$, by the
Markov property at that fixed prefix.

For any fixed $0<\delta\le1/10000$ put $q=\lfloor\delta N\rfloor$
and $p=N-q$. For every event $F$ on the first $p$ gaps,
$$
                W_{N+1}(F)-W_N(F)=O_\delta(N^{-7}) .            \tag{12}
$$
In both rows initially keep strict tests only through $p$.
The remaining factors are $R_{q+1}$ and $R_q$ at the
endpoint. The absolute cost of their difference after
summing over the prefixes is at most
$Cp\|R_{q+1}-R_q\|_1=O_\delta(N^{-7})$ by (7) and
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756, (E3)]]
with power eight. Here $q+1\le p/400$ for large $N$.

On prefixes with $h_p\ge(\tau+10^{-4})p$ even $q+1$
successive gaps of size one leave positive slack
$10^{-4}p-(\tau-1)(q+1)$ for large $N$. For all other
strict prefixes set $l=\lfloor p/1000\rfloor$. The last
$l$ gaps sum to less than $\tau l+10^{-4}p<9l/5$.
Apply (7) at $p-l$ with all further gaps unrestricted
except for admission and this short sum. The trit depth
$l+q+1\le(p-l)/400$ is allowed and the mean is exponentially
small in $l$. Hence reinstating the omitted tests costs
exponentially little. This proves (12) independently of $F$.

Now choose $0<\beta'<\min(\beta,1/10000)$ and, for a new
cut $p$, set $q=\lfloor\beta'p\rfloor$. For any event $F$
on the first $p+\lfloor\beta'p/2\rfloor$ gaps, telescope
(12) from $p+q$ to infinity with $\delta<\beta'/4$.
By (11) it gives
$$
 R(z)\Pr_y(F\cap E)=W_{p+q}(F)+O(p^{-6}).                     \tag{13}
$$
Drop all strict tests after $p$ in this row. By (6) with
$e=q$ each new list of $q$ gaps is admitted at the cut
on one cylinder of mass $3^{-q}(s_0(z)+O(p^{-6}))$
under the weighted prefixes. Multiplying by the new
weight and summing gives $s_0(z)+O(p^{-6})$ for the
unrestricted extension. This is also the mass before
dropping tests by (6), so the difference is $O(p^{-6})$
on every event.

For $F$ depending only on the next $h\le\beta'p/2$ gaps
after $p$, the unrestricted extension thus gives $s_0(z)$
times the fair probability, with absolute error $O(p^{-6})$.
Divide by $s_0(z)$ to get the uniform conditional assertion.
Take $\alpha=\beta'/4$ and condition on the last record.
For any fixed last prefix of length $j$ we eventually have
$\alpha p\le\beta'(p-j)/2$. Summing first over a finite
set of prefixes of arbitrarily high probability gives the
unconditional convergence, without a uniform rate in $y$.

## 7. Path statistics

Work first under the conditional law given $E$. For blocks
ending at $n$ of length $\lfloor\alpha n/2\rfloor$, the
probabilities of any fixed positive deviation of the mean
gap from two are summable. This follows from the conditional
comparison and the exponential moments of fair gaps near
zero. For each fixed pattern the same holds for deviations
of its frequency. Group the candidate starting positions
by residue modulo the pattern length, giving disjoint
trials in each group under the independent law. Almost
surely all sufficiently late blocks satisfy each fixed
tolerance. Partition a long prefix backwards into these
blocks until the remaining prefix is bounded. The pattern
boundary losses total $O(\log n)$, so the resulting means
and frequencies converge almost surely, using a countable
sequence of tolerances and all finite patterns.

To test a cylinder at $Y_j$, the preceding $d$ inverse
gaps determine its first $d+1$ binary digits for $j\ge d$,
since each inverse map gains at least one binary digit.
The next $e$ gaps determine its first $e$ trits by (5).
Frequencies of the disjoint lists are the product geometric
law. For arbitrary sets of lists this follows by exhausting
the countable set with finite subsets of mass approaching
one. On the binary side the geometric law gives odd Haar
by the branch partition of Section 5. On the ternary side
(5) gives $R_e m_3$ on this partition, hence $R m_3$ there.
This proves empirical weak convergence on the countable
cylinder algebra and then on continuous tests.

For the largest density, (13) for events on the first $p$
gaps and the unrestricted extension show that the following
two measures on strict prefixes $G$ of length $p$ differ
in total variation by $O(p^{-6})$. Their weights are
$$
       w_G R(z_G)e_G,\qquad w_G R_q(z_G),                       \tag{14}
$$
where $e_G$ is the conditional probability of $E$ given
$G$, zero on null prefixes. The first measure is the
prefix law on $E$ multiplied by $s_0(z)$. By convergence
of conditional expectations on increasing prefix partitions,
$e_G\to1$ almost surely on $E$ since these partitions
generate the path sigma algebra. Where $e_G\ge1/2$ and
$R(z_G)>4R_q(z_G)$, the second weight is at most half
the first. The first measure of this set is therefore
summable in $p$.

On $R_q(z_G)>t$ the second measure has mass
$\ll\int_{R_q>t} R_q\,dm_3\ll1/t$ for $t\ge2$ by (6)
and the supremum tail in L13779 (a). Equation (14) adds
only a summable error for the first measure. Taking
$t=p^{1+\epsilon}$ for each fixed $\epsilon>0$ gives
the almost sure upper exponent in (4).

For the lower exponent take $0<\epsilon<1$, $t=p^{1-\epsilon}$,
and $l=\lfloor p^{\epsilon/2}\rfloor$. Under independent
sampling, $l$ gaps determine an initial trit class through
(5), of density $R_l$ on this partition. The probability
that its density exceeds $t$ is
$$
                 \int_{R_l>t}R_l\,dm_3\gg1/t ,
$$
directly by L13779 (a) since $l$ exceeds any fixed multiple
of $\ln t$ eventually. Use disjoint blocks of $l$ gaps
among the next $\lfloor\alpha p\rfloor$ gaps. The probability
of no success under the conditional law is at most
$\exp(-c_\epsilon p^{\epsilon/2})+O(p^{-6})$. Each success
gives $R$ at the actual initial site at least a constant
times $t$ for large $p$, by $R_l\ll1+R$. The failures
are summable. Taking $p=\lfloor n/(1+\alpha)\rfloor$
gives the lower exponent through $n$.

All these almost sure assertions survive adding any finite
last record prefix, so hold for the original chain. Finally
$p_n=w_nR(Y_n)/R(z)$, and $R(Y_n)$ is bounded below on
units. The maximum bound and $h_n/n\to2$ give the second
limit of (4).

## 8. All continuations at one point

At any unit target, exactly three of gaps one through six
are admitted, two leaving units, since two has order six
modulo nine. Whatever gap is used, there is a distinct
unit alternative contributing at least an absolute $d>0$
to $K_1R$. Therefore along every admitted list at $z$,
$$
 R(z)\ge d\sum_{i=0}^{j-1} w_i+w_j R(z_G).                     \tag{15}
$$
Since $w_j\le3w_{j-1}/2$, the real sums are bounded by
$C R(z)$. After a prefix $G$ all continuations lie between
$U_j$ and $U_j+Cw_jR(z_G)$, also at a nonunit endpoint
where no further gap is allowed.

There is no extra part of the closure from unbounded
individual gaps. Read infinite inverse bits, padding a
finite list by zeros. The admissible sequences form a
compact set since every admission test is on a finite
prefix. Between a record and the next, at distance $i$
in bits before the next record, the weight is bounded by
the record weight times $2^{-\sigma i}$. The contribution
at the next record is charged to that next record. Hence
offsets beyond date $n$ cost at most a constant times
the weight sum of records of duration above $n/2$, plus
$O(2^{-\sigma n/2} \mathcal B(z))$ with $\mathcal B(z)$ as in (8).
This tends uniformly to zero. The closure thus consists
of finite offsets and limits on individual infinite paths.

## 9. Nullity and local dimension

Paths with a last record contribute a countable union of
translated, scaled strict sections, together with finite
offsets. By [[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
every unit strict section has finite measure for a gauge
whose ratio to length tends to infinity, so has length
zero. A nonunit allows only trailing zeros. For paths
with infinitely many records, stop at the first record
after gap $k$. The possible prefixes are prefix-free, so
by (15) their continuation intervals have total length
at most
$$
  C\sum_G w_G R(z_G)
    \le C R(z)\Pr_y(\text{some record after gap }k).
$$
This tends to zero by Section 6. The whole closure has
length zero.

Let $\rho$ be the projected law and fix $0<\epsilon<c/2$.
By (4) and the mean gap law almost surely
$$
 e^{-(2c+\epsilon)n}\le w_n\le e^{-(2c-\epsilon)n},
                    \qquad R(Y_n)\le n^2
$$
for all sufficiently large $n$. Let $\rho_N$ be the image
of the restriction to paths obeying these bounds for all
$n\ge N$. At depth $n\ge N$ there are $O(n)$ possible
durations $h_n$. At a fixed duration $h_n=h$, the offsets
$U_n$ lie on a grid of spacing $3^n2^{-h}=w_n$ since
$2^h U_n$ is integral in one residue class modulo $3^n$.
They are distinct. Subtract $3^{n-1}$ from that numerator
and read the last gap from the valuation at two when
$n>1$. Divide by the corresponding power of two and repeat,
using the duration to fix the first gap.

By (15) an interval of length $r_n=e^{-2cn}$ thus meets
restricted limits from $O(n(1+n^2+e^{\epsilon n}))$ prefixes.
Each prefix has probability at most
$n^2 e^{-(2c-\epsilon)n}/R(z)$. In particular the restricted
mass on any such interval is $O_z(n^5 e^{-(2c-2\epsilon)n})$.

Partition the line into half-open cells of length $r_n$.
At most $e^{(2c-3\epsilon)n}$ cells have full mass above
$e^{-(2c-3\epsilon)n}$. The $\rho_N$-mass in these cells
and their two neighbors is summable in $n$ by the preceding
bound. Thus for $\rho_N$-almost every center the **full**
mass in its radius-$r_n$ interval is eventually at most
$3e^{-(2c-3\epsilon)n}$. Increase $N$ to get this conclusion
$\rho$-almost everywhere. Conversely, the support is bounded
and the total mass of cells of mass below
$e^{-(2c+\epsilon)n}$ is $O_z(e^{-\epsilon n})$. Almost
every center eventually has at least that much mass in
its radius-$r_n$ interval. Interpolate between successive
radii and send $\epsilon$ to zero. This gives local dimension
one and excludes atoms.

For every $s<1$ sufficiently close to one a set of positive
mass has $\rho([u-r,u+r])\le r^s$ for all sufficiently small
$r$ with a common cutoff, by taking a countable union over
cutoffs. Any fine interval cover of the closure therefore
has sum of $s$-powers of diameters bounded below by that
mass. This proves dimension one, and the null support proves
singularity.
