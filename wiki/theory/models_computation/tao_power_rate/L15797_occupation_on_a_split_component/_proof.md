---
name: theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof
desc: |
  Integrate the tail of a surviving count gap on the
  tripling section. Use the local transfer on finite sets
  and a comparison of second moments to recover occupation
  times jointly with the reflected position.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/_index|statement]].
All identities on the exceptional set are modulo null
sets. Write $\Pr$ and $\mathbb E$ for Haar probability
and expectation in the prefix calculations. We use
[[theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/_index|L15796]]
for the measure, orientation, tripling section, clock
and reversal estimate. The metric is
$d(g,h)=\lim_n\mathbb E|H_g(n)-H_h(n)|$.

## 1. The two parts

The two inverse branches $v\mapsto 2v,(2v-1)/3$ map
$E$ onto its even and odd parts respectively, scaling
$\mu$ by $1/2$ and keeping the label of the identity.
Indeed these are compositions of the binary lifts and
elements of $G$, and $p_e(Tu)=p_e(u)$ by L15796(b).
This gives the stated transfer $\mathcal P$, a positive
contraction in first norm preserving integrals, with
$\mathcal P1=1$. In particular $T$ preserves $\mu$.
It suffices throughout to work on a fixed $E_i$, extending
functions by zero as needed.

On $u=S^j v$ with $v\in B=\{b=0\}$ the measure is counting
measure in $j$ times the probability $\mu|_B$.
Then $b(u)=j$ and $p_e(u)=P_j(v)$. Each profile
$P_j(v)=p_{S^j}(v)$ is eventually zero to the left and
one to the right. This proves that both $E_i$ have infinite
measure. The mean number of switches of the profile
equals $\int_E|P_1-P_0|\,d\mu=d(e,S)<\infty$.

Let $A_i(g)=E_i\cap\{p_g\ne p_e\}$. For $g(u)=3^a u+r$
write
$$
 D_n=H_g(n)-H_e(n),\qquad L=d(e,g),\qquad
 \mu(A_i(g))=(L+s_i a)/2.
$$
The mass follows by integrating the signed and unsigned
differences of the labels. Let $\tau$ be the first merger
date for $e,g$. A word of $n$ parities singles out one
binary cylinder of depth $n$. In fact each next parity
depends bijectively on the next unread bit, since on a
prefix the slope in the unread variable is an odd unit.
In the coordinate $v=T^nu$ the remaining map is
$$
 h_n(v)=3^{D_n}v+I_n,\qquad
 I_n=T^n(gu)-3^{D_n}T^nu\in\mathbb Z[1/3].                    \tag{4}
$$
Both coefficients depend only on the prefix. On that
prefix merger and the eventual order of the two adjusted
counts are unchanged by restarting with $e,h_n$. Thus
$$
 \mathcal P^n1_{A_i(g)}(v)
 =1_{E_i}(v)\mathbb E\left[1_{\tau>n}1_{p_{h_n}(v)\ne i}\right].
                                                               \tag{5}
$$
The fair weights are $2^{-n}$ by the similarities.
In particular the mass on a given cylinder divided by its
Haar probability is $(d(e,h_n)+s_iD_n)/2$. Restricting
$A_i(g)$ to a cylinder of depth $l$ and transferring by
$l$ gives exactly $2^{-l}1_{A_i(h_l)}$, including zero
when the rows have merged. We call either kind of set
an anchor.

## 2. One sign of the fair gap

For each fixed $g$ we have convergence of finite measures
on $z>0$, including masses and first moments,
$$
 \sqrt n\,\Pr(\tau>n,\ s_i D_n/\sqrt n\in dz)
 \ \longrightarrow\
 \frac{2\mu(A_i(g))}{\sqrt\pi}\,2z e^{-z^2}\,dz .               \tag{6}
$$
Also $\sqrt n\,\Pr(\tau>n,D_n=0)\to0$.

First start from a positive signed gap $l$ and keep only
paths with no tie in the counts through date $n$. One
may interchange the two rows to make the higher one
$3^l$ times the other plus an intercept, using the lower
row as a Haar variable. Replacing a rational intercept by
an integer representative modulo $2^n$ preserves the
parities to this date, hence the whole count test.
At a gap move the sign is fair given the past, so we can
use a simple symmetric walk in move time, continuing it
with fresh signs if needed. The clock in L15796(c)
sandwiches no tie between survival of this walk above
zero through
$$
 M_\pm=\lfloor n/2\pm 2n^{.92}\rfloor
$$
moves, with exceptional probability $O(n^{-4})$. Indeed
survival through $M_+$ suffices by the upper clock bound
and no tie implies survival through $M_-$ by the lower
bound. Throughout this interval the walk stays within
$n^{.49}$ of its starting value there except with error
smaller than any inverse power. This follows by the
exponential bound for sums of signs and a union bound,
since $.98>.92$. No independence of the clock is needed.

For $M=M_\pm$ and $z\ge0$ the probability of survival
with endpoint $>z\sqrt n$ is
$$
 \Pr(z\sqrt n-l<X_M\le z\sqrt n+l)
$$
for the ordinary sign sum $X_M$, by reflecting the path
up to its first zero. For fixed positive integer $l$
there are $l$ supported parity positions in this interval
for large $n$. By Stirling's formula the probability is
asymptotic to $2l e^{-z^2}/\sqrt{\pi n}$. The displacement
error above changes the scaled threshold by $o(1)$.
For $z=0$ use survival itself. This proves the required
no-tie limit.

After any fixed $m$ bits retain prefixes with $s_iD_m>0$
and require no further count tie. Summing over prefixes
replaces $l$ by $\mathbb E(s_i D_m)_+$, tending as
$m\to\infty$ to $\mu(A_i(g))$ since $D_m$ is a martingale
of mean $a$. The two retained signs are disjoint and
their total limiting masses exhaust
$$
 \sqrt n\,\Pr(\tau>n)\longrightarrow 2L/\sqrt\pi
$$
by [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682(c)]]
(the identity pair is immediate). This proves the mass
and tail limits and removes any surviving atom at zero.
The first moments converge too, since the moment on
each side is $\mathbb E(s_iD_n)_+\to\mu(A_i(g))$,
exactly the moment of the stated limit. A count tie alone
was never treated as a merger.

We also need moving inputs $g=S^d$ with
$d=s_i\lfloor a_0\sqrt N\rfloor$, $a_0>0$, and
$n/N\to t>0$. Use the clock with initial gap $|d|$,
now inside its range $\sqrt n\ln n$ for large $n$.
In the reflection calculation use threshold $z\sqrt N$.
The ordinary normal limit gives the no-tie tail
$$
 \int_{z-a_0}^{z+a_0} k_t(y)\,dy,\qquad
 k_t(y)=(\pi t)^{-1/2}e^{-y^2/t}.
$$
At $z=0$ this is $\operatorname{erf}(a_0/\sqrt t)$,
the entire limiting survival probability by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with intercept zero, interchanging the rows if necessary.
Consequently on survival $s_i D_n/\sqrt N$ has this
limiting tail as a subprobability, all of it positive.
First moments converge by $\mathbb E D_n^2\le d^2+n$
from the bounded martingale increments.

For this application and any integral intercept below,
the merger test is determined by the bits through the
deadline by (4). We may represent the Haar residues by
a sufficiently high block of consecutive integers, so
both starting sites are positive as required in L14135.

## 3. Two replacements in the prefix average

For $r\in\mathbb Z[1/3]$ write
$H(r)=\log_2(2+|r|)+\min\{j\ge0:3^jr\in\mathbb Z\}$.
We use
$$
 F(r)=d(e,u\mapsto u+r)\ll\sqrt{H(r)},\qquad
 d(h_n,S^{D_n})=F(I_n).                                      \tag{7}
$$
The bound is the zero-degree case of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, proof (3)]].
Right composition preserves the metric because the
added degrees cancel and the change of variable preserves
Haar probability. This gives the equality. In particular
$d(e,h_n)\ll |D_n|+\sqrt{H(I_n)}$ by the triangle
inequality applied to powers of $S$.

Take fixed $g$ or the moving powers of §2. With
$J'=J_n(gu)$ the word formula gives
$$
 I_n=2^{-n}3^{J'}r+U'-3^{D_n}U.
$$
Here $U,U'$ are nonnegative word offsets, each at most
$(3/2)^n$ and of mean $n/4$. Indeed appending parity $c$
updates an offset to $(3^c U+c)/2$ with a fresh fair bit
within its row. Thus $H(I_n)=O(n)$ deterministically, since
the only possible ternary denominator comes from $r$ and
$3^{D_n}$ and binary integrality removes powers of two.

Except with probability $O(n^{-12})$ we have
$U,U'\le n^{20}$ by Markov's inequality. For fixed $g$
also require $.45n\le J'\le .55n$, with exponentially
small further loss by the binomial law. Then $3^{J'}r$
is integral and $2^{-n}3^{J'}r=O_g(1)$ since
$.55\log_2 3<1$ (for moving powers $r=0$).
On these good prefixes the ordered intercept $I$ is
$I_n$ for $D_n\ge0$ and $-3^{-D_n}I_n$ otherwise. In
either case $I$ is integral, $|I|/(1+3^{|D_n|})\ll n^{20}$
and $H(I_n)\ll |D_n|+\ln(2n)$.

Replacing $h_n$ by $S^{D_n}$ in (5) costs at most the
mean of $1_{\tau>n}F(I_n)$ in first norm, since the
measure of disagreement of the two new labels is their
distance. The same bound holds before averaging, in
joint first norm over prefixes and $v$. Bad prefixes
cost $o(1)$. For fixed $g$ the good part costs $o(1)$
by Cauchy-Schwarz using $\Pr(\tau>n)=O_g(n^{-1/2})$
and $\mathbb E|D_n|\le L$. For moving powers the cost
is $o(\sqrt N)$ by the second moment estimate in §2.

For integer $j$ define an event on all of $E$ by
$$
 C_i(j)=
 \begin{cases}
 \{-j\le b<0\}&i=0,\ j>0,\\
 \{0\le b<-j\}&i=1,\ j<0,\\
 \varnothing&\text{otherwise}.
 \end{cases}
$$
We have
$$
 \mu(A_i(S^j)\triangle C_i(j))=o(|j|)\quad(|j|\to\infty).
                                                               \tag{8}
$$
Indeed for each profile on $B$ the anchor
uses its values at two indices separated by $j$, while
$C_i(j)$ uses the step $1_{[0,\infty)}$ there. Their
disagreement count over translates is bounded by twice
the finite number of deviations from the step. Divided
by $|j|$ it is also bounded by one plus the number of
switches, since each switch belongs to at most $|j|$
intervals between the two indices. Use dominated
convergence by §1. No mean bound on the width of the
deviations is needed.

Use (8) at $j=D_n$ in (5). Large $|j|$ cost arbitrarily
little times $\mathbb E|D_n|$, bounded $|j|$ cost a
constant times $\Pr(\tau>n)$. Thus the errors are again
$o(1)$ and $o(\sqrt N)$ respectively in joint first
norm. In particular after both replacements the output
is the prefix average of $1_{C_i(D_n)}$.

## 4. Fixed starts and exactness

For fixed $g$ the last average gives the upper tails of
(6) on successive levels of $\Psi_i$. For $i=0$ level
$l=1,2,\ldots$ gets $\Pr(D_n\ge l)$, while for $i=1$
level $l=0,1,\ldots$ gets $\Pr(-D_n>l)$. Use these
levels on all of $E$ for now. Multiply by $\sqrt n$
and give each level width $1/\sqrt n$ on $[0,\infty)$,
starting at zero in either convention. These step
functions tend at $z>0$ to $2\mu(A_i(g))e^{-z^2}/\sqrt\pi$.
Their integrals are the corresponding first moments in
(6), so convergence holds in first norm by taking minima.
The same argument with Gaussian Riemann sums permits
sampling the limit at the indicated levels. Each level
has mass one. Restricting the Gaussian to $E_i$ in place
of the ideal side changes it by $o(1)$ in first norm.
Indeed each profile has just finitely many discrepancies,
each costing $O(n^{-1/2})$, and the whole Gaussian sum
is uniformly bounded.

This proves (1) for $1_{A_i(g)}$. The prefix rule in
§1 extends it to all anchors since a fixed time shift
costs $o(1)$ for the Gaussian by the same Riemann sums.
Anchor indicators span a dense subspace of $L^1(E_i)$.
Indeed the sets $A_i(g)$ cover $E_i$ up to null sets
by the two-class property. On each of these finite
sets, the cylinder tests force any bounded annihilator
of the span to vanish. Contraction and the uniform mass
bound on the profiles give (1) in general. If $U$ is
in the tail sigma algebra then for every integrable
mean-zero $f$,
$$
 \left|\int_U f\,d\mu\right|\le\|\mathcal P^n f\|_1\to0
$$
since $U=T^{-n}U_n$ modulo null sets. Testing differences
of normalized indicators proves exactness on each part.

For (2) take (5) directly. On good prefixes with
$\epsilon\sqrt n\le |D_n|\le R\sqrt n$, for fixed
$0<\epsilon<R$, we have $H(I_n)\ll |D_n|$.
By L15796(c), $p_{h_n}$ differs from $1_{D_n>0}$ by
$o(1)$ in first norm on each fixed anchor uniformly for
these prefixes. This extends to every finite-measure set
by first exhausting it in measure with finite unions of
anchors. Multiply the resulting errors by the bounded
$\sqrt n\,\Pr(\tau>n)$ and then remove the cutoffs by
(6). The bad prefix probability is $o(n^{-1/2})$.
This proves (2), including the supremum bound directly
from (5), again allowing a fixed initial cylinder by §1.

A positive finite set $C$ with disjoint preimages would
give $\sum_n\mu(A\cap T^{-n}C)\le\mu(A)$ for any
positive anchor $A$, contradicting (2). In each finite
set the subset with no positive return has disjoint
preimages. Points making only finitely many returns
lie in the union of preimages of that null subset.
This proves conservativity. The invariant parts $E_i$
thus give exactly the two tail components.

## 5. Initial densities on the diffusive scale

Use the kernel and operator
$$
 q_t(x,z)=k_t(z-x)+k_t(z+x),\qquad
 (K_t w)(z)=\int_0^\infty w(x)q_t(x,z)\,dx
$$
for $x,z\ge0$. This is the transition density of
$|B_t|/\sqrt2$ for a standard Brownian motion $B_t$,
by symmetry of its increments. Write
$[w]_N=N^{-1/2}w(\Psi_i/\sqrt N)$ on $E_i$ where
$\Psi_i\ge0$, zero otherwise. For compactly supported
step functions and continuous functions with a bounded
integrable decreasing majorant in modulus, we have
$$
 \|\mathcal P^{m}[w]_N-[K_t w]_N\|_1\to0
 \qquad(m/N\to t>0).                                         \tag{9}
$$
As in §4 one can exchange the restriction to $E_i$
and nonnegative position for the ideal side of (8),
with error $o(1)$.

First take $w=1_{[0,a_0)}$. By (8) we may replace $[w]_N$
by $N^{-1/2}1_{A_i(S^d)}$ for the moving $d$ of §2,
allowing an endpoint cost $O(N^{-1/2})$. Apply (5)
then both replacements in §3. The moving tail at $z>0$
on the desired side now gives
$$
 \int_{z-a_0}^{z+a_0} k_t(y)\,dy
   =\int_0^{a_0}q_t(x,z)\,dx .
$$
The opposite side has vanishing mass by first moment
convergence, which also gives first norm convergence on
the desired side as in §4. This proves (9) for intervals,
then for step functions by linearity. For continuous
inputs approximate on compact intervals by steps and
use convergence of Riemann sums of the absolute error
and its Gaussian image. Tails are controlled by the
majorant and its image, which is again decreasing and
integrable by writing the majorant as a mixture of
indicators of initial intervals and using the displayed
formula. These same sums give $\int[w]_N\,d\mu\to\int w$.

For a fixed probability density, (1) at $m/N\to t>0$
gives $[2k_t]_N$ up to $o(1)$ in first norm. Multiply
by a bounded continuous test at that date and apply (9)
on the next interval. Iteration with contraction proves
(3) at any finitely many dates with distinct positive
scaled limits. At date zero the scaled position vanishes
in probability. The reflecting kernel comes from a tail
integral of the killed law, even though the count gap
itself was tested by survival.

## 6. Pointwise sums over inverse paths

We prove
$$
 N^{-1/2}\sum_{j=0}^{N-1}\mathcal P^j f
       \longrightarrow 4\mu(f)/\sqrt\pi\quad\text{a.e.}        \tag{10}
$$
Replace the output indicator inside (5) by $1_{s_iD_j>0}$
for $M\le j<2M$ on $E_i$. The new scalar times $\sqrt j$
tends to $2\mu(A_i(g))/\sqrt\pi$ by (6).
On any fixed anchor $C$, good surviving prefixes with
$|D_j|\ge M^{1/4}$ incur first norm error $O_C(M^{-1/8})$
per such prefix by L15796(c), costed against probability
$O_g(M^{-1/2})$. Bad prefixes cost $O_{g,C}(M^{-12})$
per date. For the other good survivors take
$l=\lceil M^{3/4}\rceil$. By the integral ordered intercept
bound of §3 and L14135 the conditional chance to merge in
$l$ further steps exceeds $1/2$ for large $M$, since the
failure bound is $O_g((1+M^{1/4}+\sqrt{\ln M})/\sqrt l)$.
Thus the sum of their probabilities is at most
$$
 2\sum_{j=M}^{2M-1}\big(\Pr(\tau>j)-\Pr(\tau>j+l)\big)
 \ll_g M^{1/4}
$$
by cancellation. The absolute errors summed over this
block and divided by $\sqrt M$ have integral on $C$ of
order $O_{g,C}(M^{-1/8})$. Summing dyadic blocks and using
the countable cover gives almost sure summability of
the absolute errors weighted by $j^{-1/2}$. Hence their
partial sums divided by $\sqrt N$ vanish, by splitting
at a fixed large date. Summing the scalars proves (10)
for unrestricted anchors, then §1 gives all anchors.

For a positive anchor with indicator $h$, any integrable
$w\ge0$ and $\alpha>0$, let $V$ be where some initial
transfer sum of $w-\alpha h$ is positive. Then
$\alpha\int_V h\le\|w\|_1$. Indeed let $M_l$ be the
maximum of zero and the sums of lengths $1$ to $l$,
with $M_0=0$. On $M_l>0$ we have
$M_l\le w-\alpha h+\mathcal P M_{l-1}$ by positivity.
Integrate there, use $\int M_l\ge\int M_{l-1}$, then
increase $l$ to infinity. Approximate $f$ by an anchor
combination $g_0$ and take $w=|f-g_0|$. Off $V$ the
limsup of the absolute discrepancy in (10) is at most
$4(\alpha\mu(h)+\|w\|_1)/\sqrt\pi$. Inside the chosen
anchor the exception costs at most $\|w\|_1/\alpha$ in
measure. Send $\|w\|_1$ to zero, then $\alpha$ to zero
and use the countable cover again.

## 7. A time integral with a moving start

For any anchor $A$, $0<a<b_0$ and bounded piecewise
continuous $w$ of compact support with finitely many
pieces on the half-line,
$$
 \frac1{\sqrt N}\sum_{aN\le m<b_0N}\int_A\mathcal P^m[w]_N\,d\mu
 \longrightarrow \mu(A)\int_a^{b_0}(K_s w)(0)\,ds.             \tag{11}
$$
Put $G_N=N^{-1/2}\sum_{0\le m\le b_0N}1_A\circ T^m$.
Invariance and the bound in (2) give
$$
 \|G_N\|_2^2\ll_{A,b_0}\sqrt N,\qquad
 \int_A G_N^2\,d\mu\ll_{A,b_0}1.
$$
Indeed at ordered dates $j\le j+l$ the integral of the
product of the indicators is $O_A((1+l)^{-1/2})$.
Inserting $1_A$ at zero gives the additional factor
$O_A((1+j)^{-1/2})$ by transferring to $j$ first.
Thus errors $e_N$ of first norm $o(1)$ and supremum
$O(N^{-1/2})$ contribute $o(1)$ in (11) by
$\|G_N\|_2\|e_N\|_2$ and
$\|e_N\|_2^2\le\|e_N\|_1\|e_N\|_\infty$.

For $w=1_{[0,a_0)}$ the replacement in §5 by the
scaled moving anchor has just such an error. Along
every sequence $m/N\to s>0$,
$$
 \mathcal P^m1_{A_i(S^d)}\longrightarrow
 \operatorname{erf}(a_0/\sqrt s)=(K_s w)(0)
 \quad\text{in }L^1(A).                                      \tag{12}
$$
Indeed by §2 compact positive intervals of $s_iD_m/\sqrt N$
exhaust the surviving probability in the limit. There
the good prefix estimate and reversal bound make the
last indicator of (5) approach one uniformly in first
norm on $A$, as in §4. This proves (12), hence (11) by
Riemann sums. Step bounds from above and below prove
the real case in general since the limiting integrals
give zero mass to endpoints. Use real and imaginary
parts for complex inputs.

## 8. Approximating forward counts

Start at the normalized indicator $f_0$ of a positive
anchor. For $\delta>0$ put $w_\delta=\delta^{-1}1_{[0,\delta)}$
on the whole line and
$$
 U_N(\delta,t)=\frac1N\sum_{0\le j<\lfloor Nt\rfloor}
                         w_\delta(Z_N(j/N)).
$$
For each anchor $A$ and each $t>0$ we prove
$$
 \lim_{\delta\downarrow0}\limsup_{N\to\infty}
 \mathbb E_{f_0}|H_N(1_A,t)-\mu(A)U_N(\delta,t)|^2=0.           \tag{13}
$$
Use the unmodified sums at $\lfloor Nt\rfloor$ here,
since interpolation for $1_A$ costs at most $N^{-1/2}$.

Assign a factor $1/N$ to each observation, with functions
$D=\sqrt N1_A$ and $V=w_\delta(\Psi_i/\sqrt N)$.
At dates $j,j+l$ the term before dividing by $N^2$ is
$\int F_2\mathcal P^l(F_1\mathcal P^j f_0)\,d\mu$.
For $r=j/N$, $s=l/N$ in compact intervals of positive
times the limits in rectangle averages, that is after
summing with weight $N^{-2}$ and integrating the right
sides in $dr\,ds$, are
$$
 \begin{array}{ll}
 D,D & \mu(A)^2 q_r(0,0)q_s(0,0),\\
 D,V & \mu(A)q_r(0,0)\int q_s(0,z)w_\delta(z)\,dz,\\
 V,D & \mu(A)\int q_r(0,x)w_\delta(x)q_s(x,0)\,dx,\\
 V,V & \iint q_r(0,x)w_\delta(x)q_s(x,z)w_\delta(z)\,dx\,dz .
 \end{array}                                                  \tag{14}
$$
The spatial integrals are on the positive half-line.

For clarity fix a sequence $j/N\to r>0$ and average
first in $s$ over the chosen interval. When $F_1=D$,
replace $D\mathcal P^j f_0$ by $q_r(0,0)1_A$ using (2).
The error is supported on $A$, bounded and $o(1)$ in
first norm. For $F_2=D$ it contributes $o(1)$ to the
average by Cauchy-Schwarz with $\int_A G_N^2\ll1$, taking
$b_0$ above the interval. For $F_2=V$ use contraction.
The main terms now follow from (2) and (1) respectively.
For $V,D$ replace $V\mathcal P^j f_0$ by
$[q_r(0,\cdot)w_\delta]_N$ using (1) with Riemann sums
as in §5. The error has first norm $o(1)$ and supremum
$O_\delta(N^{-1/2})$ by (2). Now use (11) with its
error estimate. For $V,V$ use §5 directly since the
limiting positions have no atoms at the endpoints.
These sequential limits are continuous in $r$, giving
the rectangle averages by compactness.

All four terms before division by $N^2$ are bounded by
$$
 C_{\delta,t,A,f_0}\frac{N}{\sqrt{(1+j)(1+l)}}
$$
on $j+l<Nt$, including $l=0$. For two $D$ observations
apply (2) at both times. For $D,V$ bound $V$ by its
supremum and apply (2) at $j$, and for $V,D$ bound $V$
by its supremum and apply (2) at $j+l$. Two $V$ terms
are bounded. The displayed estimate makes thin strips
at the axes negligible, by summing inverse square roots.
Thus the diagonal drops out and the averages extend to
$r,s>0$, $r+s<t$. Finally $q_r(x,z)\le2/\sqrt{\pi r}$.
As $\delta\downarrow0$, including $\mu(A)$ at each $V$,
all four integrated expressions tend to the same value
by dominated convergence. Expanding the square proves
(13).

## 9. The occupation constant

Here we derive the local time normalization. Let
$X$ be Brownian motion of variance rate $1/2$, starting
at zero. Put $R_t=-\min_{0\le s\le t} X_s$ and $Z=X+R$.
Then $R$ is continuous nondecreasing and increases only
where $Z=0$. Given $Z_s=x$ and the past, the future
pair of position and additional regulator over length
$t$ is distributed as
$$
 \big(x+X_t+(R_t-x)_+,\ (R_t-x)_+\big)
$$
with fresh increments. Reflection at $-y$, $y>0$,
gives $\Pr(R_t\ge y,X_t\in du)=k_t(u+2y)\,du$ for
$u>-y$. Indeed after first hitting the level the sign
of future increments may be flipped, by independence
and symmetry first at the next dyadic grid time and
then by continuity in the mesh limit.
In particular $R_t$ has density $2k_t$ on the positive
half-line. For $R_t\le x$ the position density at $z>0$
is $k_t(z-x)-k_t(z+x)$. For $R_t>x$ differentiate the
reflection formula in $y$ at fixed $u$, then substitute
$u=z-y$ to get $\int_x^\infty -2k_t'(z+y)\,dy=2k_t(z+x)$.
Together these give exactly $q_t(x,z)$ with unit mass.
Hence $Z$ has the path law of $|B|/\sqrt2$.

Write $A_t^*=4R_t$. The expected increment of $A^*$
over duration $t$ given the past at position $x$ is
$$
 8\int_x^\infty(y-x)k_t(y)\,dy
       =\int_0^t q_r(x,0)\,dr .
$$
Differentiate in $t$ using $\partial_t k_t=k_t''/4$
and integrate twice in space, with both sides zero at
$t=0$. Consequently
$$
 U(\delta,t)=\int_0^t w_\delta(Z_r)\,dr
            \longrightarrow A_t^*\quad\text{in }L^2.         \tag{15}
$$
Here are the second moments verifying this assertion.
For either measure $dU$ or $dA^*$ in each of two
ordered slots at times $r<r+s<t$, the expectation of
their product measure has density
$$
 \iint q_r(0,x)q_s(x,z)\,\nu_1(dx)\nu_2(dz)
$$
in $dr\,ds$, using $\nu=w_\delta(x)\,dx$ for $dU$
and unit mass at zero for $dA^*$. To see this first
take separated time intervals and partition the earlier
interval. Condition at the right endpoint of each small
piece, where its increment is known. The conditional
mean of the later increment is given by the kernel
above integrated over the later interval, by the
expected increment formula or the transition density.
It depends continuously on the earlier endpoint and
position and is bounded for separated intervals. Let
the mesh vanish using continuity and the integrable
total earlier increment. For $dA^*$ in the first slot
the resulting integral uses only $Z_r=0$ on its support
and $\mathbb E\,dA_r^*=q_r(0,0)\,dr$. For $dU$ use the
ordinary position density. This proves the formula on
rectangles, hence on the ordered triangle. There is
no diagonal mass by continuity. All four densities
tend to $q_r(0,0)q_s(0,0)$ under the integrable bound
$4/(\pi\sqrt{rs})$, proving (15).

Monotonicity in time and continuity of $R$ give uniform
convergence in probability on compact intervals by a
fixed fine grid. Thus $4R$ is measurable from $Z$.
Replacing $Z$ by $|B|/\sqrt2$ and writing
$\epsilon=\sqrt2\delta$, (15) uses $2\sqrt2$ times
the symmetric occupation approximation at radius
$\epsilon$. It gives a continuous version of this limit
and proves the joint identity in law
$$
 (|B|/\sqrt2,2\sqrt2 L^0(B))\ \stackrel{\rm law}=\ (Z,4R).
                                                               \tag{16}
$$
In particular $4R_1$ has the stated absolute normal law.

## 10. Joint convergence

For fixed $\delta$, $U_N(\delta,t)$ converges at finitely
many times jointly with positions to $U(\delta,t)$ and
the corresponding $Z$ values. Indeed expand mixed powers
of the sums as integrals over time cells of length $1/N$,
with any bounded continuous test of the positions at
the fixed dates. At almost every tuple of integration
times the positive dates are distinct and avoid the
fixed ones, and the position laws give no mass to the
two cut points. Use §5 and dominated convergence, then
polynomial approximation since the sums are bounded.
This argument permits any deterministic observation
dates with distinct positive scaled limits. By (13)
and (15) the corresponding assertion for counts follows
jointly for finitely many anchors by first fixing
$\delta$ then letting it tend to zero.

The linearly interpolated counts of each anchor are
nondecreasing. Their convergence at grid times and
continuity of the limit give tightness on compact
intervals. In fact every oscillation over a mesh length
is bounded by an increment over at most three adjacent
grid intervals. Thus the convergence is joint with
uniform topology for counts. Take finite linear
combinations. For integrable $f$, (2) gives
$$
 \mathbb E_{f_0}\sup_{0\le s\le t}|H_N(f,s)|
 \le N^{-1/2}\sum_{j\le Nt}\|\mathcal P^j f_0\|_\infty
                   \|f\|_1\ll_{f_0,t}\|f\|_1.
$$
Apply this bound to approximation errors and use the
density from §4 to extend the result to $L^1$.

Finally start with any probability density $h$.
For fixed $l$ discard $l$ initial terms, costing $o(1)$
almost surely for the scaled counts, uniformly on each
compact time interval. The law of all remaining
observations changes by at most
$\|\mathcal P^lh-\mathcal P^l f_0\|_1$ when starting
instead under $f_0$ and discarding the same terms.
Under $f_0$ this deletion has vanishing cost for counts
and leaves every fixed positive observation date intact
for large $N$. At time zero the scaled positions vanish
in probability under either law. Send $N$ to infinity
first, then $l$ to infinity using (1). This proves the
claimed joint limit.
