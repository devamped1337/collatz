---
name: theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_proof
desc: |
  Group the earlier counts before using the shared low bits.
  Fourier cancellation removes a translation in each group.
  Transfer the remaining deadline and take a coalescing limit.
  For eventual labels use a separate comparison of two starts.
tags: []
sources: []
created: 2026-12-26T09:40:41Z
updated: 2026-12-26T09:40:41Z
---

# theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_proof

***

We prove (a) and (b) of
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|L15370]]
under the finite-place rational Subspace Theorem. The
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits|proof of (c)]]
is separate. Throughout §§1 to 6 we may prescribe
$c\equiv r\bmod M$ as in the statement. We impose coprimality
only in §7. The estimates hold along every such sequence,
uniformly over the residue classes at each size.

## 1. Two parts of the intercept

The sample takes exactly the integers in
$$
 I_c=[V-2^D c/q,2V-2^D c/q)\subset[V/2,2V].
$$
Put $\mathcal I=[V/2,2V]\cap\mathbb Z$. Write
$$
 c=c_0+2^K t,\qquad 0\le c_0<2^K,\qquad 0\le t<V/8.
$$
Given $c_0$, the integer $t$ is uniform in one class modulo
$M$ in its interval since $M$ is odd. There are
$V/(8M)+O(1)$ choices for each $c_0$, so its marginal is
within $O(M/V)$ of uniform in total variation. Put $u=v+t$.
Since
$$
 \frac{2^D c}q=t+\frac{2^D c_0-t}q,\qquad
 |2^D c_0-t|<q,
$$
the translated integer interval is $[V+1,2V+1)$ when $c_0=0$
and $t>0$. In every other case it is $[V,2V)$, since $t<2^D$.
Replacing the former by the latter costs at most two sites.
Every $v=u-t$ on the fixed interval still lies in $\mathcal I$.

For $v\in\mathcal I$ set
$$
 j_v=J_D(v),\qquad y_v=T^D v,\qquad Y_v=3^{j_v} c_0+y_v .
$$
Adding $2^m l$ to a start preserves its first $m$ departure
bits and adds $3^{J_m}l$ to the endpoint. Indeed the
difference remains even until the last step. Twice applying
this identity gives
$$
 \begin{aligned}
 T^D x&=3^{j_v}(2^K v+c)+y_v=3^{j_v}2^K u+Y_v,\\
 T^{D+K}x&=3^{j_v+J_K(Y_v)}u+T^K Y_v .
 \end{aligned}                                                    \tag{5}
$$
We use the positive lift, with $+y_v$ in both expressions
for $T^D x$. For any positive $w$, summing the additions in
the iteration gives
$$
 \frac{T^m w}{3^{J_m(w)}}
 =\frac{w}{2^m}+
 \sum_{\substack{i<m\\ T^i w\ {\rm odd}}}
 \frac{2^{i-m}}{3^{J_{i+1}(w)}}
 \le\frac{w}{2^m}+\frac13 .
 \tag{6}
$$
Also $x\ge 2^{D+K}V/2$ on all of $\mathcal I$. Each step
at least halves the input, so no fixed target occurs through
date $D+K$ for large $n$.

We now restrict the timed test to $H_1(v)\le D$. By
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
only $o(V)$ indices have $D<H_1(v)<\infty$. For a miss of
one, (6) in the
[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof|proof of L15361]]
gives $\theta(j_v-D/2)\ge n$ for large $n$. In fact each odd
site is at least nine. Thus $2^D\le v(28/9)^{j_v}$ and
$(28/9)^3<2^5$ gives $j_v\ge9D/16-O(1)$.

At each such $v$ average over the whole allowed set of $c$,
dropping the interval restriction on $v$ for an upper bound.
The first line of (5) has scale $w=n+K+\theta j_v$ in logs.
Its value at $c=0$ is comparable to $2^w$ by (6). Use the
one-input comparison in §1 of the
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof|proof of L15369]]
with $R=2^K V$, exponent $j_v=O(\log R)$, and odd step $M$.
This comparison transfers first visits to fixed targets,
with their deadlines, to an ordinary interval of length and
endpoints comparable to $2^w$. In particular the factor $M$
is a slope in that argument, so its prime support can vary.
For $|z|\le A$ the centered remaining deadline is at most
$$
 L+A\sigma\sqrt S-\gamma D-w
 \le A\sigma\sqrt S-n .
$$
Dividing by $\sigma\sqrt w$ gives a bound tending uniformly
to $-\infty$. By L14131 on ordinary intervals, obtained by
subtracting cumulative laws at the endpoints, this costs
$o(1)$ in probability. Summing over $\mathcal I$ and dividing
by $V$ shows that the omitted fraction tends to zero in
first mean, uniformly up to the largest deadline in the
window.

For $H_1(v)\le D$, $y_v\in\{1,2\}$. As in L15361 proof (5),
$$
 X_v=2\sqrt{\gamma/n}\,(j_v-D/2)
 =\frac{\gamma H_1(v)-n}{\sigma\sqrt n}
       +O\left(\frac{\log n}{\sqrt n}\right).
 \tag{7}
$$
Indeed for $h=H_1(v)$ the product of the corrections at odd
departures before $h$ is at most $h+1$ by distinctness of
the sites. Thus $h-\theta J_h(v)=n+O(\log n)$ and subsequent
departures alternate. This argument holds all the way to $D$.
By L14131, after division by $V$ the mass of these indices
in $\mathcal I$ with $|X_v|>H$ has limit
$(3/2)\rho\Pr(|G|>H)$ for a standard normal $G$ and any
fixed $H>0$.

## 2. Replacing a count and a site

For exponents $j_1,j_2\ge0$ specified before drawing $c_0$
and fixed $e_1,e_2\in\{1,2\}$ put
$Y_i=3^{j_i}c_0+e_i$. The data to compare are
$$
 \big(j_i+J_K(Y_i),T^K Y_i\big),\qquad i=1,2 .
$$
In the order $j_1\le j_2$ put $\Delta=j_2-j_1$. Then
$$
 Y_2=3^\Delta Y_1+I,\qquad I=e_2-3^\Delta e_1 .
$$
The intercept can have either sign, with
$|I|\le2(1+3^\Delta)$. For $\Delta=I=0$ the data agree.
Otherwise
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the probability of disagreement by
$$
 O\left(\frac{1+\Delta}{\sqrt K}+\frac MV\right).
 \tag{8}
$$
To see why its consecutive-block law applies, a lift of
$Y_1$ by $2^K l$ changes $Y_2$ by $3^\Delta 2^K l$.
On the count equality $J_K(Y_1)=\Delta+J_K(Y_2)$ the two
endpoints move equally. On count failure the data cannot
agree. Thus success depends only on $Y_1\bmod 2^K$.
For uniform $c_0$ these residues occur once each. One may
take consecutive representatives high enough for both inputs
to be positive. The extra $O(M/V)$ uses §1. Interchanging the
inputs covers the other order of exponents.

Fix $H>0$ and $0<\epsilon<1$. Partition $[-H,H]$ into
finitely many disjoint intervals $I_g$ of length at most
$\epsilon$, assigning boundary points once. For each midpoint
$t_g$ set
$$
 \begin{aligned}
 j_g&=h(t_g), & Y_g&=3^{j_g}c_0+1,\\
 j'_g&=j_g+J_K(Y_g), & Z_{j_g}&=2(j'_g-(D+K)/2)/\sqrt K .
 \end{aligned}
$$
For $v$ retained in §1 with $X_v\in I_g$ we have
$|j_v-j_g|\le 1+\epsilon\sqrt{n/\gamma}/2$.
Replacing the data in (5) by $(j'_g,T^K Y_g)$ therefore
costs at most $O_\kappa(\epsilon)+o(1)$ in expected fraction.
Indeed apply (8) for each $v$ in its own bin and sum over
$\mathcal I$ before dividing by $V$. There is no factor
counting bins. The restriction to the actual interval can
only reduce the total failure count. Whenever the data agree,
the whole remaining site in (5) agrees for every $u$.

## 3. Averaging out the high bits

For fixed $c_0,g,y,z$ put $A_g(u)$ equal to the indicator of
$$
 \gamma\big(D+K+H_y(3^{j'_g}u+T^K Y_g)\big)
 \le L+z\sigma\sqrt S .
$$
The array is independent of the choice of $t$ once $c_0$
is fixed. Let $\nu$ be standard normal measure. By §§1 and 2,
$F_{y,c}(z)$ differs from
$$
 \sum_g\frac1V\sum_{V\le u<2V}
 \mathbf1_{\{H_1(u-t)\le D,\ X_{u-t}\in I_g\}} A_g(u)
 \tag{9}
$$
by at most
$$
 O_\kappa(\epsilon)+O\big(\nu(\mathbb R\setminus[-H,H])\big)+o(1)
 \tag{10}
$$
in expected absolute value. Here and below we first let $n$
grow at fixed $H$ and fixed partition. Only two endpoints
can be lost in using the fixed interval in (9).

Condition on $c_0$. Now (F2) of the
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/clock_bins|arrival time bin estimate]]
allows replacement of the indicator in each summand by
$\rho\nu(I_g)$, with $o(1)$ error in mean square in $t$
after the sum over $u$ and division by $V$. This holds for
the actual class of $t\bmod M$, uniformly in $c_0$ and in the
array $A_g$. There are finitely many bins. Cauchy-Schwarz and
averaging over $c_0$ give a total $o(1)$ error in first mean.

We need an ordinary arrival law for the unweighted mean of
$A_g$. Set $w_g=n+\theta j'_g$. By (6),
$$
 0<\frac{T^K Y_g}{3^{j'_g}}
 \le \frac{c_0}{2^K}+\frac{2^{-K}+1/3}{3^{j_g}}=O(1).
$$
Consequently the image interval from the first to the last
value of $3^{j'_g}u+T^K Y_g$ has both endpoints and number
$N$ of integers comparable to $2^{w_g}$. We sample one
class modulo $Q=3^{j'_g}$ there. The comparison of
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|L15360 proof §2]]
with test modulus one applies. In detail,
$\log N-\log Q=n+O(1)$ and $j'_g\le D+K=O_\kappa(n)$.
Thus $Q\le N^\beta$ for some fixed $\beta<1$. Apply
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
to the identity form, with prime support in $\{3\}$ and
$0<\xi<1-\beta$ fixed. At observation date
$\lceil(\log Q)/\gamma+\log N\rceil$ its comparison includes
the first entry to $[1,N^\xi]$ or its absence. This record
determines the first visit time to $y$ for large $n$. Hence
we may remove the class condition at cost $o(1)$ uniformly.
No observation deadline has been imposed on that entry.

On the full interval apply L14131 by subtraction at its two
ends. Both endpoint logs are $w_g+O(1)$. Changing the center
by $O(1)$ and the scale by a factor $1+O(1/w_g)$ changes the
normal distribution function by $o(1)$ uniformly, by truncation
to a compact interval and then the two tails. We obtain
$$
 \frac1V\sum_{V\le u<2V} A_g(u)
 =d_y\Phi\left(
 \frac{z\sigma\sqrt S-\theta(j'_g-(D+K)/2)}
      {\sigma\sqrt{w_g}}\right)+o(1) .
 \tag{11}
$$
The sign follows from
$L-\gamma(D+K)-w_g=-\theta(j'_g-(D+K)/2)$.

Under uniform $c_0$ each $Y_g$ is uniform modulo $2^K$.
Its first $K$ departure bits are fair independent bits since
lifting an input by $2^i$ toggles precisely the next parity
after $i$ fixed bits. Thus $J_K(Y_g)$ is binomial with
parameters $K,1/2$. The marginal estimate in §1 and
$j_g-D/2=O_H(\sqrt n)$ show that $Z_{j_g}$ is tight and
$w_g/S\to d^2$ in probability. Also
$$
 \frac{\theta(j'_g-(D+K)/2)}{\sigma\sqrt S}
 =\sqrt{\frac{\gamma K}S}\,Z_{j_g}.
$$
By boundedness, the right side of (11) differs in first mean
by $o(1)$ from $d_y\Phi((z-aZ_{j_g})/d)$.

## 4. One approximation for every target

Combining (9) to (11) gives the error (10) between $F_{y,c}(z)$
and
$$
 \rho d_y\sum_g \nu(I_g)
       \Phi\left(\frac{z-aZ_{j_g}}d\right).
$$
For each real $r'\in I_g$ use (8) again with exponents
$h(r')$ and $j_g$, both offsets one. The two adjusted counts
agree except with probability $O_\kappa(\epsilon)+o(1)$
uniformly in $r'$. On agreement $Z_{h(r')}=Z_{j_g}$.
Integrating over $r'$ instead of taking a union bound gives
the same error (10) for $\rho d_y P_n(z,c_0)$. Let
$\epsilon\downarrow0$ and then $H\to\infty$. This proves
(2) at each fixed $z$.

Each $P_n$ is nondecreasing and Lipschitz with constant at
most $1/(d\sqrt{2\pi})$. On a fixed finite grid in $[-A,A]$
including both ends the expected maximum of the errors tends
to zero by the sum bound. Monotonicity of $F_{y,c}$ bounds
the error between grid points by this maximum plus the mesh
times the Lipschitz constant. Let the mesh go to zero. This
proves (2) and works for any fixed finite list of targets.

## 5. Mixed moments and variance

For a list of length $l$, apply (2) to the product, using
that each factor is bounded by one. For the resulting product
of $P_n$ integrals, the marginal estimate in §1 allows us to
use uniform $c_0$. Draw independent standard normals $G_i$,
independent also of $c_0$, to represent the $l$ integrals.
Fix their real values $t_i$ for the moment and put $j_i=h(t_i)$.
We show joint convergence of the $Z_{j_i}$ to coalescing
Brownian positions at time one from the deterministic starts
$b t_i$.

First drop the additive one in $J_K(3^{j_i} c_0+1)$.
Use L14135 with count gap zero and translation one for each
of the finitely many inputs. The comparison depends only on
the low bits as in §2. A zero residue can be lifted to a
positive representative. The total probability of changing
a count is $O_l(K^{-1/2})$.

Apply the proposition `tracks_coalescing_rows` of
`paper/parts/p02_two_starts/several_tracks.tex`. In its
notation use one word of length $K$, all rows $(1)$, and
$$
 N=\lfloor\gamma K\rfloor,\qquad r_0=\lceil N^{2/3}\rceil,
 \qquad U=3^{D/2-r_0}c_0\bmod 2^K .
$$
This is a uniform word, since eventually $D/2\ge r_0$ and
three is odd. Use shifts $j_i-D/2$ there. For fixed $t_i$,
clipping is eventually inactive and
$$
 \begin{aligned}
 3^{r_0+j_i-D/2}U&\equiv 3^{j_i}c_0\pmod{2^K},\\
 2\sqrt{\gamma/N}\,(j_i-D/2)&\longrightarrow b t_i .
 \end{aligned}
$$
The row exponents are eventually nonnegative since
$r_0/\sqrt n\to\infty$. The terminal time $\gamma K/N$
tends to one and the scaling $2\sqrt{\gamma/N}$ is
asymptotic to $2/\sqrt K$. All rows lie in one group.
The proposition gives the desired joint limit, including
initial ties.

Apply the bounded continuous product of normal distribution
functions and integrate over the $t_i$ by bounded convergence.
The finite Brownian law is measurable in its starting points,
for example by the continuity in `tracks_coalescing_rows_supplements`
in the same paper section. This gives (1). The limiting
expression and the product of the approximations in (2)
are Lipschitz in the thresholds with a common bound for
fixed $l$. A finite grid therefore gives uniform convergence
on compact sets.

Each single particle has $B_i(1)$ normal of mean zero and
variance $b^2+1$. Adding an independent normal of variance
$d^2$ to $a B_i(1)$ gives a standard normal, since
$$
 a^2(1+b^2)+d^2=1 .
$$
This proves the mean formula.

For two copies at the same target and threshold set
$f(r')=\Phi((z-a r')/d)$. Compare the coalescing pair to
two fully independent particles from the same two initial
values. Use the same paths up to their first meeting time
$\tau$. On $\tau\ge1$ the products at time one agree.
On $\tau<1$, conditional on the past through the meeting,
the difference of expected products is
$$
 \operatorname{Var}\big(f(W+\sqrt{1-\tau}\,G)\mid \tau,W\big),
$$
where $W$ is their meeting site and $G$ is a fresh standard
normal. Indeed one system uses one fresh increment and the
other uses two independent increments. This variance is
positive by strict monotonicity. Meeting before time one
has positive probability, since from any distinct finite
positions the independent difference can change sign by
time one. The independent expectation is $\Phi(z)^2$.
Multiplying the strict difference by $(\rho d_y)^2$ proves
the variance claim for $d_y>0$. Positivity of $\rho$ also
follows from
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]],
since one selects itself as a tilted minimum.

## 6. Eventual labels with the positive sign

Let $\mu_E$ be as in the statement. Its existence follows
from L14130. The component is that of the first tilted
minimum, and hits in $E$ determine their component. Subtract
the masses of hits in each component to get its mass on misses.
Convergence is in total variation on the countable label space.
Endpoint subtraction gives the same convergence uniformly in
the intervals $I_c$, since their lengths are $V$ and both
endpoints are comparable to $V$.

We apply the variant at the end of §2 of the
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof|proof of L15369]].
Its array permits signed shifts. Use $2^K$ for the prescribed
multiplier, $R=2^K V$, and the first line of (5) with the
positive shift $y_v$. By (6) this shift is $o(3^{j_v}R)$
uniformly, and $j_v\le D=O(\log R)$. For clarity we verify
the count hypothesis directly for $T$.

Given $\delta>0$, omit at most $\delta V$ indices in
$\mathcal I$ so that the earliest minimum of $2^{i/16}T^i v$
has site $w$ in a fixed finite list and date $s$ satisfying
$$
 s=n/\gamma+O_\delta(\sqrt n)<D .
$$
This follows from L14130 and L14131 by endpoint subtraction.
All sites through $s$ are distinct, since repetition would
give a smaller tilted value at an earlier occurrence of the
terminal site. Multiplying the corrections as in (7) yields
$$
 s-\theta J_s(v)=\log v-\log w+O(\log n)
                =n+O_\delta(\log n).
$$
Thus $J_s(v)$ lies within $O_\delta(\sqrt n)$ of
$(n/\gamma-n)/\theta$. Since changing the duration by one
changes an odd count by at most one,
$$
 j_v=J_s(v)+J_{D-s}(w)
$$
lies in one of $O_\delta(1)$ intervals of length
$O_\delta(\sqrt n)$, one per $w$.
This is the required hypothesis because $\log R\asymp n$.

For each fixed earlier label $\ell$, choose weights
$\mathbf1_{\{G_E(v)=\ell\}}$ before drawing $c$. The variant
allows the interval $I_c$ to be selected afterwards. No target
in $E$ occurs through $D$ for large $n$, so
$G_E(x)=G_E(T^D x)$. Hence
$$
 \mathbb E_c\left\|
 \frac1V\sum_{\substack{v\in I_c\\G_E(v)=\ell}}
       (\delta_{G_E(x)}-\mu_E)\right\|_1^2=o(1).
$$
Here the sum runs over integers and the norm sums absolute
masses. First sum the norms over a fixed finite list of
$\ell$. The squared sum still has vanishing expectation.
The other norms sum to at most twice the omitted fraction
of earlier labels, uniformly small for a sufficiently long
list by the ordinary law on $I_c$. This gives the sample
marginal of $G_E(v)$ times $\mu_E$ up to vanishing mean
squared total variation. Replacing that marginal by $\mu_E$
proves (3). Use $E=\{y\}$ for the eventual mass.

## 7. Coprimality

We give the sieve of L15369 proof §5 for the present modulus.
The estimates above hold for every sequence of the permitted
classes. In particular they are uniform over classes at the
same odd subpower modulus, by selecting a worst class at
each size. Suppose $\gcd(r,\gcd(M,q))=1$. Primes dividing
both $M$ and $q$ already avoid $c$.

Take $P=n/\sqrt{\log n}$ and let $U$ be the product of the
distinct primes $p\le P$ dividing $q$ but not $M$. The bound
$\log U=O(P)$ follows by summing over dyadic intervals, since
the product of the primes in $(h,2h]$ divides $\binom{2h}h$
for each positive integer $h$. Thus $MU$ is odd with
$\log(MU)=o(n)$. Take all classes modulo $MU$ agreeing
with $r\bmod M$ and avoiding these primes. Each has
$R/(8MU)+O(1)$ choices. Weight each class by its size divided
by their total size. Uniformity over the classes gives the same
limits for this mixture.

The remaining prime divisors $p>P$ of $q$ outside $M$
each remove at most a fraction $1/p+O(MU/R)$ within any
such class. There are $O_\kappa(n/\log P)$ of these primes
since $\log q=O_\kappa(n)$. The total removal is $o(1)$.
This leaves the limits unchanged for all the bounded quantities
in (1) to (3), including the compact supremum in (2).

Finally [[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits|the short common word argument]]
proves (4) directly for unrestricted $c$, without using the
progression transfer or Brownian limit of this proof.
