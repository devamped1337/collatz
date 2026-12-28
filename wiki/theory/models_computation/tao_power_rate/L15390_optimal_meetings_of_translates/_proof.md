---
name: theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_proof
desc: |
  Compare the early count range to a Gaussian range for fixed
  sets. For growing sets, tilt the letters after resampling
  offsets at block boundaries. Reduce the remaining paths to
  a bounded number before using the pair law.
tags: []
sources: []
created: 2026-12-26T11:03:00Z
updated: 2026-12-26T11:03:00Z
---

# theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_proof

***

For [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_index|L15390]]
we use two estimates for pairs read on fair bits and two
estimates for parity blocks before the translates contract.
The finite counts for adjacent starts are proved separately in
[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|§5 of the pair estimates]].
Until the last section the anchor $x$ has independent fair
bits, read from the low end. At a finite horizon we can
always take positive lifts. The estimates for a prescribed
set are uniform in that set. Write
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 q=r/\gamma,\qquad H=\sqrt{q\ln k}.
$$
Use $Z_t(u)=(T^t u,J_t(u))$, where $J_t$ counts odd departures
before $t$. Thus $P_m(A)$ is the probability that all $Z_m(x+h)$
for $h\in A$ agree.

## 1. Paths after revealing a prefix

Write $j_h=J_t(x+h)$, $e_h=T^t(x+h)\bmod2$. Induction gives
$$
 T^t(x+h)=3^{j_h}2^{-t}x+w_h,\qquad
 w_h=3^{j_h}2^{-t}h+U_t(x+h).
$$
Both $w_h$ and $U_t$ update by $w\mapsto(3^{e_h}w+e_h)/2$,
with starting values $h$ and zero. They are determined by the
first $t$ bits. Changing the lift by $2^t v$ adds $3^{j_h}v$
to the current site. This proves that equality of both entries
of $Z_t$ is decided by these bits. The unread slope is odd,
so each next parity is fair, and the product of two next
parity signs is known before reading that bit.

On each path the next $j$ letters are consequently uniform
even given the prefix. The chance of a count deviation above
$u$ in absolute value from $j/2$ is at most $2e^{-2u^2/j}$
by the sign moment bound $\cosh v\le e^{v^2/2}$. Also, with
$\kappa=(1+\sqrt3)/(2\sqrt2)<1$, the conditional expectation
of the next $\sqrt{|w|}$ is at most $\kappa\sqrt{|w|}+1$.
In particular $\mathbb E\sqrt{U_t}\le C_0=1/(1-\kappa)$.

Take two paths at a cut, in increasing count order, with gap
$g$. Their sites have the form $y,3^g y+I$ with
$$
 I=w_2-3^g w_1\in\mathbb Z,\qquad
 \Gamma=\sqrt{|I|/(1+3^g)}\le\sqrt{|w_1|}+\sqrt{|w_2|}.
$$
Conditionally on the prefix, the first site has fresh fair
bits because its slope in the unread quotient is odd. At any
finite horizon we may choose positive lifts of both sites
without changing the test, since their unread slopes have ratio
$3^g$. The gap is added to the second count at this restart.
Write $p_n(g,I)$ for the chance
of failure to agree in both entries after $n$ more dates.
The upper bound and limit of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
give
$$
 \begin{aligned}
 p_n(g,I)&\ll(1+g+\sqrt{\ln(2+\Gamma^2)})/\sqrt n\\
         &\ll(1+g+\Gamma)/\sqrt n,\\
 p_n(g,I)&=\operatorname{erf}(g/\sqrt n)+o(1).
 \end{aligned}                                               \tag{1}
$$
The inequalities hold for every $n\ge1$. The limit is uniform
for $g\le C\sqrt n$, $\Gamma\le n^C$, with any fixed $C$,
by taking subsequences on the compact interval for $g/\sqrt n$.
Both allow $(g,I)=(0,0)$ by direct inspection. A prefix chosen
at a stopping time gives the same comparison on each of its
cylinders.

We will need the following bound for every $\xi>0$, uniformly
in all $n,g,I$. Put $a=2/\sqrt\pi$. Then
$$
 \left|\sqrt n\,p_n(g,I)-a g\right|
 \le \xi g+C_\xi(1+\Gamma+g^2/\sqrt n).                      \tag{2}
$$
Otherwise take a sequence of violations with $C_\xi\to\infty$.
The first bound in (1) forces $g\to\infty$, $\Gamma=o(g)$,
and $g=o(\sqrt n)$. Thus $\ln(2+|I|)=O(g+\ln g)=o(n)$.
The fair-bit law of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives $p_n\sim\operatorname{erf}(L/\sqrt n)$, with
$0\le L-g\ll\sqrt{\ln(2+\Gamma^2)}$ by
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|the fair-bit estimates in §1 of its proof]].
Hence $\sqrt n\,p_n/g\to a$, contradicting the violation.

**A bounded number of paths.** For at most $K$ paths with
count range $W\le C\sqrt n$ and every $w_h\le n^C$, the
chance that all agree after $n$ more dates is
$$
 \operatorname{erfc}(W/\sqrt n)+o(1)                          \tag{3}
$$
uniformly for fixed $K,C$. The initial extremes give the upper
bound by (1). For the lower bound let
$n'=\lfloor(1-\delta)n\rfloor$ with $0<\delta<1/2$.
If the original extremes agree by $n'$, each other
path must have tied counts with at least one of them by $n'$.
Indeed, an intermediate count strictly between the two would
otherwise stay strictly between them. A count difference
changes by at most one and cannot skip zero.

Over these $n$ steps the expected square root of each $w_h$
stays at most $n^{C/2}+C_0$ by the one-path recursion. By
Markov and a union over paths and dates, any $w_h>n^{C+4}$
costs $o(1)$ in probability. At each first tie by $n'$ with
the offsets within this bound, use (1) with zero gap, polynomial
$\Gamma$, and at least $\delta n$ dates left. The conditional
failure probability is $o(1)$. Make this estimate before
imposing later agreement of the extremes, and sum over the
bounded number of paths. This gives the lower bound with
$n'$ in place of $n$, up to $o(1)$. Let $\delta\downarrow0$.
The one-path case is automatic.

## 2. A common cut and the number of distinct states

At each date retain one representative of every distinct $Z$.
Write $N$ for their number, $\Sigma$ for the sum of $\sqrt{w_h}$
over them, and $W$ for their count range. Repeated states
continue identically. As in the family estimate in
`paper/parts/p02_two_starts/short_intervals.tex`, after $j\ge1$
fresh dates, with primes denoting new values, we have
$$
 \begin{aligned}
 \mathbb E(\Sigma'\mid\text{prefix})&\le\kappa^j\Sigma+C_0 N,\\
 \mathbb E(N'-1\mid\text{prefix})&\ll(N+\Sigma+W)/\sqrt j .
 \end{aligned}                                               \tag{4}
$$
For the first inequality continue all representatives until
the end, then remove repetitions. For the second, sort at the
start by count. The number of distinct final states is at most
one plus the number of unequal consecutive pairs in this order.
Sum (1) over these pairs. Their gaps add to $W$ and their
$\Gamma$ values add to at most $2\Sigma$.

Choose a fixed $c>0$ with $c C_0<1/4$, then a fixed $j_*$ large
enough that (4) gives
$$
 \mathbb E(N'+c\Sigma'\mid\text{prefix})
 \le (N+c\Sigma)/2+O(1+W)
$$
after $j_*$ steps. Use the common cut and further delay
$$
 \ell=\lceil q+\sqrt{qH}\rceil,\qquad
 d=j_*\lceil\log_2(2+N_\ell+\Sigma_\ell)\rceil .
$$
Since $W$ changes by at most one per date, iteration gives
$$
 \mathbb E(N_{\ell+d}+\Sigma_{\ell+d}+W_{\ell+d}
             \mid\mathcal F_\ell)\ll1+W_\ell+d,               \tag{5}
$$
where $\mathcal F_t$ denotes the first $t$ bits. Indeed $d$
is known at the cut, the initial term is multiplied by
$2^{-d/j_*}$, and the subsequent errors sum with geometric
weights against a bound $O(1+W_\ell+d)$.

For all sizes $\ell\asymp q$, since $\ln k\le r\ln2$.
Writing $V=\max_h|J_\ell(x+h)-\ell/2|$, we have
$\Pr(V>u)\le 2k e^{-2u^2/\ell}$ and $\mathbb E V^2\ll H^2$
by integrating this bound capped at one. Also $W_\ell\le2V$.
Each initial contribution to $w_h$ is at most
$2^{r-\gamma\ell+\theta V}$. Consequently
$$
 \begin{aligned}
 d&\ll 1+\ln k+(r-\gamma\ell+\theta V)_+\\
 &\qquad+\ln\left(1+\sum_{h\in A}\sqrt{U_\ell(x+h)}\right).
 \end{aligned}
$$
The last logarithm has second moment $O(1+\ln^2 k)$ by the
first moment bound on the sum and integration of the resulting
exponential tail. Thus
$$
 \mathbb E(d^2+W_\ell^2)\ll H^2.                              \tag{6}
$$
For $m\ge4\ell$, the probability of $d>m/4$ is $O(H/m)$.
On shorter delays apply (4) with at least $m/2$ dates left,
then (5) and (6), to bound the failure probability by
$O(H/\sqrt m)$. For $m<4\ell$ this bound follows from
$H^2\gg\ell$. This proves the all-size assertion.

In either asymptotic regime $H=o(q)$ and $\ln k=o(H)$. Thus
$\ell/q\to1$ and $(\ell-q)/H\to\infty$. The positive part in
the delay bound has mean $o(H)$ since $\mathbb E V^2\ll H^2$
and its threshold for $V$ is $\gamma(\ell-q)/\theta$. Hence
$$
 \mathbb E d=o(H).                                            \tag{7}
$$

## 3. Recovering the deadline probabilities from the range

Let $W=W_\ell$ at the cut in §2. Two formulas suffice for all
prescribed sets in the stated asymptotic regimes. For any fixed
$z\in(0,\infty)$, as $(m-\ell)/H^2\to z$, we have
$$
 P_m(A)=\mathbb E\operatorname{erfc}
               \left(W/\sqrt{m-\ell}\right)+o(1).             \tag{8}
$$
As $m/H^2\to\infty$ we have
$$
 \sqrt m\,(1-P_m(A))=a\,\mathbb E W+o(H).                     \tag{9}
$$
In particular (9) requires control at a finer scale than (8).

**The transition.** For integer $v\ge1$, applying (4) after
(5) and averaging gives
$$
 \mathbb E N_{\ell+d+v}\le1+O(H/\sqrt v),\qquad
 \mathbb E\Sigma_{\ell+d+v}\ll H.
$$
We claim
$$
 \mathbb E|W_{\ell+d+v}-W_{\ell+d}|
 \ll 1+\sqrt v+\sqrt H\,v^{1/4}.                              \tag{10}
$$
Pay one for the first date. Starting $u$ dates after $\ell+d$,
for powers of two $u<v$, continue all current representatives
for $\min(u,v-u)$ more steps. The absolute range change is at
most twice the largest absolute deviation of the new counts
from half the block length. This includes representatives
merged in the meantime, since removing repetitions at the
end preserves the extremes. Given the prefix the maximum has
tail at $y$ bounded by
$\min(1,2N_{\ell+d+u}e^{-2y^2/u})$. Average first and split
the integral at $\sqrt{u\ln(2\mathbb E N_{\ell+d+u})}$.
The expected cost is
$$
 \ll\sqrt{u\ln(2\mathbb E N_{\ell+d+u})}
 \ll\sqrt u+\sqrt H\,u^{1/4}.
$$
Summing the geometric bounds proves (10).

Fix $0<\eta<z/4$, take $v=\lfloor\eta H^2\rfloor$, and
restart at $b=\ell+d+v$. For large $r$ we have $b<m$ outside
an event of probability $o(1)$ by (7). The number $N_b$ is
bounded in probability for each fixed $\eta$. Also
$\Pr(\Sigma_b>H^2)=o(1)$ and (6) gives tightness of $W/H$.
By (7) and (10),
$$
 \mathbb E |W_b-W|/H\ll\sqrt\eta+\eta^{1/4}+o(1).
$$
Thus $W_b/H$ is tight as well. Cut off $N_b$ and $W_b/H$ at
large constants and require $m-b\ge zH^2/2$. Formula (3)
applies conditionally on the retained histories, since every
$w_h$ is at most $\Sigma_b^2\le H^4$. Removing the truncations
gives the mean of $\operatorname{erfc}(W_b/\sqrt{m-b})$ up to
$o(1)$, interpreting the integrand as zero if $b\ge m$.
Here $(m-b)/H^2\to z-\eta$ in probability. The bounded
derivative of $\operatorname{erfc}$ and the mean range
comparison allow replacement by the right side of (8) with
limsup error $O_z(\sqrt\eta+\eta^{1/4})$. Indeed on the
retained times the reciprocal square roots in units of $H$
are bounded, and (6) gives a bounded second moment for $W/H$.
Let $\eta\downarrow0$.

**The relative tail.** Now put $u=\lceil\sqrt H\rceil$,
$t=\ell+d+2u$. The first $u$ dates after (5) give
$\mathbb E N_{\ell+d+u}=O(1+H^{3/4})$ with expected
$\Sigma$ still $O(H)$. Applying (4) once more, and using
the unit range variation per date with (6) and (7), gives
$$
 \begin{aligned}
 \mathbb E(N_t+\Sigma_t)&=o(H),\\
 \mathbb E|W_t-W|&=o(H),\qquad \mathbb E W_t^2=O(H^2).
 \end{aligned}
$$
Here $\ell+2u=o(m)$, so $\Pr(t>m/2)\ll\mathbb E d/m=o(H/m)$.
On $t\le m/2$ condition on the prefix at $t$. The two extremes
give a lower bound on failure. Summing over consecutive pairs
in count order gives an upper bound. Use (2) on both sides.
For the upper bound the sum of the gaps equals $W_t$, that
of their squares is at most $W_t^2$, and that of the $\Gamma$
values is at most $2\Sigma_t$. The same estimates work for
the extreme pair, including zero range. With one path, both
failure and range vanish. Multiplying by $\sqrt m$, the cost
of replacing the conditional failure probability by
$aW_t/\sqrt{m-t}$ on the retained event is in mean at most
$$
 O(\xi H)+O_\xi\left(
 \mathbb E(N_t+\Sigma_t)+\frac{\mathbb E W_t^2}{\sqrt m}\right)
 =O(\xi H)+o_\xi(H).
$$
The factor $\sqrt{m/(m-t)}$, set to zero on the discarded
event, is bounded and tends to one in probability. Cauchy-Schwarz
therefore permits its removal with mean error $o(H)$ after
multiplication by $W_t$. Replace $W_t$ by $W$ and send
$\xi\downarrow0$ to get (9).

## 4. Fixed cardinality

Write $R(y)=\max_i y_i-\min_i y_i$ and
$Y_i(t)=(2J_t(x+h_i)-t)/\sqrt\ell$. Thus
$W=\sqrt\ell\,R(Y(\ell))/2$. For $Z$ a vector of $k$
independent standard normals use either test
$$
 f(y)=\operatorname{erfc}(\lambda R(y)),\quad \lambda>0
 \qquad\text{or}\qquad f(y)=-R(y).
$$
For every prescribed set we prove
$$
 \mathbb E f(Y(\ell))\ge\mathbb E f(Z)-o(1).                   \tag{11}
$$
For random sets, at each fixed positive tolerance, the absolute
difference meets the tolerance outside an exponentially small
fraction of sets.

**A sign on the diagonals.** Put
$H_s f(y)=\mathbb E f(y+\sqrt s Z)$ for $s>0$. We have
$$
 y_i=y_j,\quad i\ne j
 \quad\Longrightarrow\quad \partial_{ij}H_s f(y)\ge0.         \tag{12}
$$
In fact $(v-R(y))_+$ is the length of the set of left
endpoints $u$ such that $[u,u+v]$ contains every coordinate.
After smoothing, the integrand is the product of the $k$
interval probabilities. For fixed $v$, passing derivatives
inside the integral is justified by integrating the absolute
kernel derivative against $(v-R)_+\le v$. Differentiating
in $i,j$ at a tie puts a square in that product and leaves all
other factors nonnegative. For $h(w)=\operatorname{erfc}(\lambda w)$
on $w\ge0$, integration by parts gives
$$
 h(w)=\int_0^\infty(v-w)_+ h''(v)\,dv,\qquad h''\ge0.
$$
We can differentiate the Gaussian kernel first since its
absolute mixed derivative integrated against this mixture
is bounded by its integral against one. For the other test
use $(v-R)_+-v$ and send $v\to\infty$, with the integrable
majorant $R$ against the absolute kernel derivative.

**The comparison.** Put $s_t=1+\eta-t/\ell$, $\eta>0$, and
$c_{ij}(t)=(2e_i-1)(2e_j-1)$ with $e_i$ the parity on path
$i$ at $t$. This product is predictable. The conditional mean
of the coordinate increment vanishes, its variance is
$1/\ell$, and the mixed moment is $c_{ij}(t)/\ell$. Taylor
expansion and $\partial_s H_s f=\Delta H_s f/2$ give
$$
 \begin{aligned}
 &\mathbb E H_\eta f(Y(\ell))-H_{1+\eta}f(0)\\
 &\quad=\frac1\ell\sum_{i<j}\sum_{t<\ell}
 \mathbb E\left[c_{ij}(t)\partial_{ij}H_{s_t}f(Y(t))\right]
 +O_{f,k,\eta}(\ell^{-1/2}).
 \end{aligned}                                               \tag{13}
$$
The heat equation cancels the diagonal contributions.
Positive-order spatial derivatives through order four are
bounded for $s\ge\eta$ by subtracting the value at the center
before differentiating the Gaussian convolution of a Lipschitz
function. This bounds the time derivatives needed for the
remainder too.

We use the [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|pair estimates in §§2 and 3]].
A pair of translates reduces to one shift by translating the
uniform anchor. Divide the dates into blocks of length
$b=\lceil\ell^{1/4}\rceil$. Ignore the initial
$\ell^{7/10}+O(b)$ dates and the last incomplete block.
Except with probability $o(1)$, on every remaining block
starting with count gap greater than $\ell^{3/10}$ we have
$|\sum c_{ij}(t)|\le b\ell^{-1/20}$. Freezing the derivative
there at the block start costs $O_{f,k,\eta}(b/\sqrt\ell)$
after normalization. These blocks contribute $o(1)$ in (13).

Every other block has gap at most $2\ell^{3/10}$ throughout.
A move means that the two parities differ. By §2 of the pair
estimates, the expected number of dates with such a nonzero
gap is $O(\ell^{4/5})$, and the expected number of moves from zero is
$O(\sqrt\ell)$. At all other dates in these blocks $c_{ij}=1$
at a tie, so (12) applies at the actual date. This proves the
lower bound after letting $\eta\downarrow0$, since smoothing
by variance $\eta$ changes either test by $O_{f,k}(\sqrt\eta)$.

**Sampling.** Fix $0<\epsilon<1/4$ and split the first
$s=\lfloor(1-\epsilon)q\rfloor$ dates into a large fixed
number $M$ of nearly equal blocks, each of length $b\le\epsilon r/4$.
The letter $b$ here denotes the length of the particular block.
First sample offsets independently with replacement, optionally
taking one to be zero. For each pair on each block the chance
over anchors and shifts that $|\sum c_{ij}|>\rho b$, for fixed
$\rho>0$, is exponentially small in $r$ by the long-block
estimate in [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|§4 of the pair estimates]].
The lengths are each bounded below by a positive multiple of
$r$. For pairs containing a prescribed zero, only the other
shift needs to be random in that estimate. Conditioning on
distinctness costs a bounded factor. Markov's inequality at
the square root of the bound leaves an exponentially small
exceptional fraction of sets. Outside it the conditional
probability over anchors of any bad block is exponentially
small.

For each prescribed set the mean displacement of a normalized
coordinate over $j$ steps is at most $\sqrt{j/\ell}$ in absolute
first moment. Thus freezing the derivatives on these longer
blocks costs $O_{f,k,\eta}(M^{-1/2})$ after summation and
normalization, without conditioning on good blocks. The
remaining portion of (13) after date $s$ costs
$O_{f,k,\eta}(\epsilon)+o(1)$. On the good sets the entire
absolute difference in (13) is therefore
$O_{f,k,\eta}(\rho+M^{-1/2}+\epsilon)+o(1)$. Choose $\eta$
first, then $\epsilon$, $M$, and $\rho$ to meet any fixed
tolerance. This proves the sampling assertion for (11).

## 5. The early range for growing families

Take $k\to\infty$, $\ln k=o(r)$. For every prescribed family,
the tail bound on $V$ and $W\le2V$ give
$$
 \Pr\{W>(\sqrt2+\delta)H\}=o(1)                               \tag{14}
$$
for each $\delta>0$, since $\ell/q\to1$. We prove
$W/H\to\sqrt2$ in joint probability over the shifts and
the anchor. This requires many offsets of each extreme type
at the same anchor.

**Deviations at a given anchor.** Fix $0<\epsilon<1/4$ and
$s=\lfloor(1-\epsilon)q\rfloor$. For a uniform shift $h$ in
$[0,2^r)$ and either $\sigma\in\{1,-1\}$, let
$$
 p_x=\Pr_h\{\sigma(2J_s(x+h)-s)\ge u\mid x\}.
$$
If $u/\sqrt s\to\infty$ and $u=o(s)$, then over anchors
$$
 \frac{\ln p_x}{u^2/(2s)}\ \longrightarrow\ -1
 \quad\text{in probability},                                \tag{15}
$$
with $\ln 0=-\infty$. The upper bound on $p_x$ follows at
once from $\mathbb E p_x\le e^{-u^2/(2s)}$ by Markov.

For the reverse inequality partition $[0,s)$ into a fixed
number of blocks each of length at most $\epsilon r/4$.
Given the full $x$, run the following experiment $P$. At a
block boundary keep the list $B$ of completed block counts.
Draw the new block word from the distribution of a uniform
shift conditioned on $B$, revealing one letter at a time.
The conditioning uses the true single-shift law. Keep earlier
words on record but use only their counts in the transition.
The chain rule shows that the list of counts has exactly the
original joint law. The resulting full word need not come
from any single shift.

For the sign $A_t=\sigma(2e_t-1)$ let $\mu_t$ be its mean
under $P$ given the full anchor and the simulated past.
It depends only on $B$, the current block prefix, and the
anchor bits through bit $t$. Tilt each transition by the factor
$$
 1+\lambda(A_t-\mu_t),\qquad \lambda=(1+\delta)u/s
$$
for a fixed $\delta>0$. These factors are positive for large
$r$ and have conditional mean one. Call the resulting law $Q$.
The anchor marginal is unchanged. Conditional on the full
anchor and past, the new mean of $A_t$ is
$z_t=\mu_t+\lambda(1-\mu_t^2)$.

Alternatively, under $Q$ expose anchor bit $t$ just before
drawing $A_t$. It is still fair since the earlier transitions
use only lower bits and later transitions sum to one. The
eligible offsets at date $t$ are determined by lower bits and
the previous record. Changing bit $t$ flips every eligible
sign by oddness of the unread slope. Thus $\mu_t$ has mean
zero given this past before bit $t$ is exposed. In particular
$$
 \mathbb E_Q\left(\sum_{t<s}\mu_t\right)^2
 =\sum_{t<s}\mathbb E_Q\mu_t^2\le s .
$$
We next show that the right side is $o(s)$.

**Entropy of the tilted letters.** Use the prescribed-word
bound in [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|§4 of the pair estimates]].
At a block start $t$ and any sufficiently small fixed
$\alpha>0$, call an offset good if
$$
 |J_t(x+h)-t/2|\le\alpha r,\qquad U_t(x+h)\le 2^{\alpha r}.
$$
For each fixed anchor and each specified next word of length
$b$ in the block, the mass of shifts giving that word and
good at the cut is at most
$C(r+1)2^{3\alpha r-b}$. This is a bound before conditioning
on $B$. The omitted mass averaged over anchors is exponentially
small by §1.

Let $p$ be the original conditional probability of the sampled
word given $x,B$ and let $p_{\rm bad}$ be the part coming from
bad shifts. Under $P$ the expectation of $p_{\rm bad}/p$ is
the omitted mass just described. Indeed, summing over words
cancels the denominator, and the distribution of $B$ given
$x$ is unchanged from the uniform-shift experiment. Thus
$p_{\rm bad}>p/2$ is exponentially unlikely under $P$.
The event $P(B\mid x)<2^{-\alpha r}$ has probability at most
$(s+1)^M 2^{-\alpha r}$, where $M$ is the fixed number of
blocks, by summing over the possible lists. Outside these exceptions,
$$
 p\le 2C(r+1)2^{4\alpha r-b}.
$$
These estimates use the event of a good past jointly with
the chosen word, before division by $P(B\mid x)$.
The full likelihood ratio $dQ/dP$ is at most
$\exp(2\lambda s)=\exp(o(r))$, so all these exceptions still
have exponentially small $Q$-probability for fixed $\alpha$.

Sum $\mathbb E_Q[-\ln p]$ over the blocks. The sum is at least
$s\ln 2-O_\epsilon(\alpha r+\ln r)-o(r)$. Passing from $P$
to $Q$ inside the logarithms costs at most $2\lambda s$.
Thus the conditional entropy of the simulated letters under
$Q$ given the full anchor is at least $s\ln2-o(s)$, taking
$\alpha$ arbitrarily small after the limit. For a sign of mean
$z$ the entropy is at most $\ln2-z^2/2$, since its second
derivative on $(-1,1)$ is $-1/(1-z^2)$ and it is continuous
at both ends. By the entropy chain rule
$$
 \sum_{t<s}\mathbb E_Q z_t^2=o(s),\qquad
 \sum_{t<s}\mathbb E_Q\mu_t^2=o(s)
$$
using $|z_t-\mu_t|\le\lambda=o(1)$.

**Changing back to the original law.** Given the full
anchor, the increments $A_t-z_t$ have zero conditional mean
under $Q$ and conditional variance at most one. Their sum
therefore has variance at most $s$.
Combining this with the estimate before revealing each new
anchor bit and $\lambda\sqrt s\to\infty$ gives
$$
 \sum_{t<s} A_t=\lambda s+o_Q(\lambda s),
$$
where $o_Q$ denotes convergence to zero in $Q$-probability
after division by the stated scale. For $y=\lambda(A_t-\mu_t)$,
the conditional mean under $Q$ of $\ln(1+y)$ equals the
conditional $P$-mean of $(1+y)\ln(1+y)$, hence is
$\lambda^2(1-\mu_t^2)/2+O(\lambda^3)$. The centered terms
have summed variance $O(s\lambda^2)$ by orthogonality with
the anchor given. Thus with probability tending to one under
$Q$, both
$$
 \sum_{t<s}A_t\ge u,\qquad
 \ln(dQ/dP)\le (1+\delta)\lambda^2s/2
$$
hold. For a proportion tending to one of the anchors this
joint event has conditional probability at least $1/2$.
There $p_x\ge\frac12\exp(-(1+\delta)\lambda^2 s/2)$, since
the total signed sum depends only on the completed counts.
Letting $\delta\downarrow0$ proves (15).

**Sampling the two extremes.** Use $u=(1-\delta)\sqrt{2s\ln k}$
with $0<\delta<1$. For most anchors each of the two signs has
fraction at least $k^{-c}$ for some $(1-\delta)^2<c<1$.
With at least $k-1$ independent random offsets the chance of
missing either tail there is at most
$2\exp(-(k-1)k^{-c})$. Conditioning on distinctness, including
from a prescribed zero when present, costs $o(1)$ since
$k^2/2^r\to0$. Choose two witnesses at date $s$ using only
the offsets and the first $s$ bits. Each subsequent centered
count increment to date $\ell$ is bounded in probability in
units of $\sqrt{\ell-s}=o(H)$ by fresh bits. The gap at $s$
is at least $u$ because the sign sums are twice the centered
counts. Sending $\epsilon,\delta\downarrow0$ and using (14)
establishes the joint convergence.

## 6. The extremum and near attainment

Take $(m-\ell)/H^2\to z\in(0,\infty)$ first. With $k$ fixed,
$m/q\to1+z\ln k$. In (8) the coefficient of $R(Y(\ell))$
tends to $1/(2\sqrt{z\ln k})$. Replacing it by this limit
costs $o(1)$ uniformly by (6). Formula (11) gives
$P_m(A)\ge F(m)-o(1)$ for all prescribed sets, with two-sided
approximation to each fixed tolerance outside an exponentially
small fraction. For $k=2$, $G$ has law $\sqrt2\,|Z_1|$ for a
standard normal $Z_1$. For $m>q$, $1-F(m)$ is the chance that
an independent standard normal $Z_2$ satisfies
$|Z_2|\le |Z_1|/\sqrt{m/q-1}$. The polar angle of $(Z_1,Z_2)$
is uniform. Thus for all $m$, including $m\le q$ by definition,
$$
 1-F(m)=\frac{2}{\pi}\arcsin\sqrt{\min(1,q/m)}.
$$
Here $\mathbb E G=2/\sqrt\pi$, so $D=2\sqrt q/\pi$.

For growing $k$, $m/H^2\to z$. By (8) and (14) every set has
success probability at least $\operatorname{erfc}(\sqrt{2/z})-o(1)$.
The joint convergence in §5 makes the average over sets tend
to the same value. The uniform lower bound then gives convergence
in probability over sets by applying Markov's inequality to
$P_m(A)-\min_{A'}P_m(A')$ under either sampling rule.

These bounds give the minimum at each such $z$. In both cases
the limiting function increases continuously from zero to one
as $z$ goes from zero to infinity. For fixed $k$ this uses
$\Pr(G>0)=1$. Choose finitely many positive $z$ with successive
increments of the limiting function arbitrarily small, including
the end increments. Take dates $\ell+\lfloor zH^2\rfloor$. The
minimum, each individual success probability, and $F(m)$ are
nondecreasing in $m$. Squeezing between consecutive dates,
and by zero and one at the ends, proves the uniform assertions.
A finite union preserves the fixed-tolerance exceptional bounds.

When $m/H^2\to\infty$ use (9). For fixed $k$, (11) for negative
range gives
$$
 \mathbb E W\le\tfrac12\sqrt\ell\,(\mathbb E G+o(1))
$$
with equality to each fixed tolerance in units of $\sqrt\ell$
outside an exponentially small fraction of sets. For growing $k$,
(6) gives uniform integrability of $W/H$. Thus (14) bounds
$\mathbb E W/H$ above by $\sqrt2+o(1)$ uniformly, and its
average over sets tends to $\sqrt2$ by §5. Again this gives
convergence in probability over sets. These two estimates in
(9) give exactly $D/\sqrt m$ as the equivalent of the largest
failure probability, with the stated sampling conclusions.

## 7. Common sites at different dates

Let $B=\log_2 X$. On $I$ abbreviate $C_{I,m}(A)$, the fraction
with equal $Z_m$, by $C_m(A)$ and take $m\le\lfloor B\rfloor$.
For two prescribed shifts of arbitrary size, the fraction of
anchors admitting a meeting with unequal dates or counts by
this deadline is $O(X^{-c_0})$ for some absolute $c_0>0$.

To prove it take $\delta=1/1000$. Require both paths through
$\lfloor B\rfloor$ to satisfy, at every $t$,
$$
 |J_t-t/2|\le\delta B,\qquad U_t\le 2^{\delta B}.
$$
Each event on the first $t$ bits costs at most twice its fair
probability since $2^t\le X$. By §1 and a union bound the
discarded fraction is
$O((B+1)(e^{-2\delta^2 B}+2^{-\delta B/2}))$.

Fix the two dates $s,t$ and counts $j,k'$ of a meeting.
The slopes $a_1=3^j2^{-s}$ and $a_2=3^{k'}2^{-t}$ are distinct
if either index differs, by unique factorization. Each slope
is at least $2^{-(\gamma+\theta\delta)B}$. If $|s-t|>B/4$,
their binary logarithms differ by at least
$(\gamma/4-2\theta\delta)B>1$ for large $B$. Otherwise
orient the ratio with the larger odd count above. It is
$3^u/2^v$ with $u\ge0$, $|v|\le B/4$. For $v<0$ the ratio is
at least two. For $v\ge0$ its distance from one is at least
$2^{-v}$. In either case
$$
 |a_1-a_2|\ge2^{-(\gamma+\theta\delta+1/4)B}.
$$
Equality of endpoints now requires
$$
 |(a_1-a_2)x+a_1 h_1-a_2 h_2|\le2^{\delta B}.
$$
This confines $x$ to an interval of length at most
$2^{1+(\gamma+1/4+(1+\theta)\delta)B}=O(X^{3/5})$.
Only its position depends on the shifts. Summing over
$O((B+1)^4)$ choices proves the pair assertion, since
$\gamma<1/4$ and $\theta<5/3$.

Compare every path with one designated member. Unless some
comparison admits unequal indices, a common site requires
the same time and count for every member, hence agreement
in $Z_m$. Thus
$$
 0\le Q_{I,m}(A)-C_m(A)\ll k X^{-c_0}.                        \tag{16}
$$
For large $B$ put $m'=\min(m,\lfloor B-\sqrt B\rfloor)$.
Complete periods at $m'$ and at most twice the uniform mass
per residue at $m$ give
$$
 \begin{aligned}
 |C_{m'}(A)-P_{m'}(A)|&\le 2^{-\sqrt B},\\
 0\le C_m(A)-C_{m'}(A)&\le2(P_m(A)-P_{m'}(A)).
 \end{aligned}                                               \tag{17}
$$
The increment test uses persistence and is itself determined
by $m$ bits.

For fixed $k$ at all spans, and for growing $k$ with $r\le B/2$,
(16) is a power saving, as $\ln k=o(B)$. The profiles at $m'$
and $m$ differ by $o(1)$ uniformly. Indeed either the dates
coincide or $m'/m\to1$, and each profile is continuous in
its scaled date with limits at both ends. The minimum at $m'$
bounds every $Q_{I,m}$ below up to the first error in (17).
Apply the uniform sampling law on residues at both dates.
If its supremum error is at most $\delta$, the increment
$P_m(A)-P_{m'}(A)$ is at most $2\delta+o(1)$.
Thus (16) and (17) give the matching upper bound and the
sampling law, uniformly over the interval location.

For growing $k$ with $r>B/2$ the profile tends to zero uniformly.
Without a prescribed zero, take a uniform pair of members.
When zero is prescribed, take it and one uniformly chosen
other member. By symmetry the marginal law in either case
is exactly the corresponding two-element sampling law. Agreement of
the entire family requires this pair to meet. The profile for $k=2$
is zero throughout the allowed dates since $q>B$. For each
realization, the supremum of $Q_{I,m}$ over these
deadlines and all interval locations is bounded by the
corresponding supremum for the pair. The pair sampling result
therefore gives convergence to zero in probability and hence
the minimum law as well.

Finally $m/H^2\to\infty$ with $m\le B$ forces $r=o(B)$.
The errors $O(kX^{-c_0})$ in (16) and $2^{-\sqrt B}$
in the first line of (17)
are $o(D/\sqrt m)$, and $D/\sqrt{m'}\sim D/\sqrt m$.
At each fixed relative tolerance the typical estimates apply
at both dates, bounding the increment in (17) by a constant
times that tolerance in units of $D/\sqrt m$, plus $o(1)$
in those units. Take the tolerance arbitrarily small. The
minimum at the earlier date supplies the other inequality,
and the two exceptional probabilities still satisfy the
claimed bounds.
