---
name: theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof
desc: |
  Bound the second moment on lines by grouping rational
  frequencies by denominator. A negative starting value fixes
  many odd steps in a positive lift. Compare the remaining
  time to the time of the first tilted minimum.
created: 2026-12-26T09:00:30Z
updated: 2026-12-26T09:00:30Z
---

# theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof

***

For [[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|L15360]]
we first prove the line estimate by finite Fourier analysis.
We then use the label and time laws on intervals. The elementary
comparison of progressions suffices for (b) and (c). The second
comparison in §2 uses the finite-place rational Subspace Theorem
for (d). The prescribed cases use only first moments.

## 1. Weighted sums on lines

Assume (1). First fix the interval $I$ in (2), or absorb its
indicator in the weights. Expand the square. For $0<\tau<1$
the pairs with $|v-v'|<\tau V$ cost $O(\tau+1/V)$. For a
remaining pair put $d=|v-v'|$. The transformation
$$
 (b,c)\longmapsto(u,u')=(bv+c,bv'+c)
$$
sends the parameter set bijectively to the integer points in
the image parallelogram with $u\equiv u'\pmod d$. Indeed
$b=(u'-u)/(v'-v)$ and $c=u-bv$. Use the same half-open
edges as in the parameter rectangle. Its image has perimeter
$O(R)$ and lies in $[R/2,5R]^2$.

Tile this square by a common grid of mesh $\lambda R$,
$0<\lambda<1$, shortening end cells when needed. The perimeter
meets $O(1/\lambda)$ cells, as is seen by counting crossings of
grid lines along each side. Each cell contains at most
$(\lambda R+2)(\lambda R/d+2)$ pairs in the congruence.
Dividing their total by the parameter count $\asymp R^2/V$
bounds the boundary error per pair by
$O(\lambda/\tau)+o(1)$ for fixed $\lambda,\tau$, since
$V/R=1/B\to0$.

For any grid interval $J$ define
$$
 A_v(J,d)=\frac{d}{R^2}\sum_{a\bmod d}
 \left|\sum_{u\in J,\ u\equiv a\bmod d} f_v(u)\right|^2.
$$
On an interior cell $J\times J'$ split the sum of
$f_v(u)\overline{f_{v'}(u')}$ by common residue and use
Cauchy-Schwarz. After division by the parameter count its
modulus is at most
$$
 O\left(\frac Vd\sqrt{A_v(J,d) A_{v'}(J',d)}\right).
$$
Here $V/d\le1/\tau$. Replace the geometric mean by the
arithmetic mean. At each distance a fixed index has at most
two partners. Since the grid is fixed, the interior terms
after summing over pairs and dividing by $V^2$ vanish if
$$
 \sup_{v,J}\frac1V\sum_{1\le d\le2V} A_v(J,d)=o(1).            \tag{3}
$$

To prove (3) set $S(t)=\sum_{u\in J} f_v(u)e^{2\pi iut}$.
Orthogonality gives
$$
 R^2 A_v(J,d)=\sum_{a\bmod d}|S(a/d)|^2.
$$
Each reduced fraction of denominator $h$ on the circle
has weight $\lfloor2V/h\rfloor/V\le2/h$ in the average.
For fixed $H$, the denominators $h\le H$ contribute $o_H(1)$
to (3), by splitting $S$ into the $h$ residue sums of (1).

Group the rest by $M<h\le2M$ with $M=H,2H,4H,\ldots$
and $M<2V$. Distinct points of one group are separated on
the circle by at least $1/(4M^2)$. On the disjoint arcs
of length $1/(8M^2)$ centered at them, the value of $|S|^2$
at the center is bounded by its arc average plus the integral
of $2|SS'|$ on that arc. Hence the sum of these values is
at most
$$
 8M^2\int_0^1 |S|^2+
 2\left(\int_0^1|S|^2\int_0^1|S'|^2\right)^{1/2}
 \ll (M^2+R)R.
$$
Indeed the two integrals are $O(R)$ and $O(R^3)$ by
orthogonality and $|u|\le5R$. Multiplication by $2/(MR^2)$
and summation over the groups gives $O(1/H+V/R)$.
Taking the size limit and then $H\to\infty$ proves (3).

Now send $\lambda$ and then $\tau$ to zero. All bounds are
uniform for fixed arrays of weights of modulus at most one.
To allow a random interval, approximate both endpoints on
a finite grid of mesh $\xi$ in $v/V$. The squared maximum
over the grid is bounded by the sum of the squares there.
Changing to any intervening endpoints costs $O(\xi+1/V)$
in the normalized sum. Let $\xi\downarrow0$ after the
size limit. This proves (2). The same argument works
conditional on earlier choices whenever (1) holds uniformly
in them and the new draw has the indicated law.

## 2. Tests after a prescribed parity word

Write $J_t(x)$ for the number of odd departures before time
$t$, and $H_a(x)$ for the first visit time to $a$, infinite
on a miss. Write $G_F(x)$ for the component together with
the visit indicators for a fixed finite set $F$.

### Ordinary intervals

By [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
the site at the earliest time $t_*$ minimizing
$2^{t/16}T^t x$ has a limiting probability law in total
variation. Its component is the starting component. The
first site visited in $F$, with a miss symbol, also has
a limiting law. On a hit this first site determines the
component and every visit indicator in $F$, by following
the orbit from that site. On a miss the component masses
are their total masses less the masses of the hits in them.
This proves the joint limit for $G_F$ in total variation.
Denote it by $\mu_F$. In particular the visit probabilities
tend to $d_a$, positive for $3\nmid a$ by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].

Let $w\to\infty$ and take a uniform integer in an interval
of length $\asymp2^w$ with both endpoints $\asymp2^w$ and
positive. The same laws apply by subtracting the cumulative
counts at the endpoints. By
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
and the same subtraction, for fixed real $t$, with $\Phi$
the standard normal distribution function and
$\sigma=\theta/(2\sqrt\gamma)$,
$$
 \begin{aligned}
 \Pr(\gamma H_a\le w+t\sigma\sqrt w)&=d_a\Phi(t)+o(1),\\
 \Pr(\gamma t_*\le w+t\sigma\sqrt w)&=\Phi(t)+o(1).
 \end{aligned}                                                   \tag{4}
$$
These estimates are uniform for fixed comparison constants.
The endpoint logs differ from $w$ by $O(1)$, so this changes
the standardized threshold by $o(1)$, as does a bounded
change in the number of steps.

For $r\ge0$, let a small visit by $k$ mean $T^i x\le2^r$
for some $0\le i\le k$. Such a visit implies
$$
 2^{t_*/16}\le 2^{t_*/16}T^{t_*}x\le2^{k/16+r}.
$$
By (4) its probability is $o(1)$ if
$$
 \frac{w-\gamma(k+16r)}{\sqrt w}\longrightarrow+\infty.        \tag{5}
$$
One can first bound by the second probability in (4) at any
fixed negative $t$, then send $t$ to $-\infty$.

### Transfer to the variable in a line

Suppose $V=2^n$, $R\ge V$, $\log R=O(n)$, and $D=O(n)$.
For each $v$ allow integers $0\le j\le D$ and $z$ with
$|z|=o(3^j R)$ uniformly. Set
$$
 Y(u)=3^j u+z,\qquad w=\log R+\theta j.
$$
The following tests on $Y(u)$ give functions $f_v(u)$
satisfying (1).

* Take the indicator of a fixed event for $G_F$ less its
  $\mu_F$ probability.
* Take the indicator of the first event in (4) less $d_a\Phi(t)$.
* Take the indicator of a small visit by $k$, with $0\le r\le n/4$
  and (5) uniform. The numbers $k,r$ may depend on $v$.

For the elementary version assume $\log R\ge2^{27}D$ and,
for the small visit test only, $w/8-r\to+\infty$ uniformly.
The version without these two extra hypotheses uses the
finite-place rational Subspace Theorem. In applications of (2) all the
test data have to be specified before the draw.

Fix $h\ge1$ in (1) and a length $\lambda R$, $\lambda>0$.
Shorter intervals cost $O(\lambda+1/R)$ in (1). On longer
intervals take uniform $u$ in the specified class modulo $h$.
Write $h=2^l h'$ with $h'$ odd. The values of $Y$ have fixed
low $l$ bits and therefore a common parity word of length $l$.
Indeed a difference divisible by $2^l$ stays even through
date $l-1$. If the word has $i$ ones, applying $T^l$ on it
has slope $3^i/2^l$ and a bounded translation depending on
the word. Thus the images are exactly one class modulo
$$
 Q=3^{j+i}h'
$$
on the inclusive interval from the least to the greatest
image. Its number $N$ of integers and its endpoints are
$\asymp_{h,\lambda}2^w$. Put $W=\log N=w+O_{h,\lambda}(1)$.
No fixed target or site at most $2^{n/4}$ is reached during
the first $l$ steps by the halving lower bound. In timing
tests subtract $l$ from the deadline for the images.

### Elementary comparison

Suppose $\log R\ge2^{27}D$. Observe the pair
$(T^m x,J_m(x))$ on the image interval at $m=\lfloor7W/8\rfloor$.
To erase a factor three from a current modulus $3P$, take the
progression of step $P$ in this interval. The extra restriction
is exactly one class of the progression index modulo three.
Use [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]],
specifically (8) in §2 of its
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_proof|proof]].
At exponent $5/4$ its choice of $\eta_{5/4+1}$ permits
$p=6>2(5/4+1)+1$. Thus for $\log P\le m/(24\cdot12^6)$
the joint law of the index trit and the observed pair on each
block of $2^m$ indices differs in summed absolute mass from
the product with a uniform trit by $O(m^{-5/4})$.

Indeed $3^5<2^8$, so
$$
 \log P\le\theta D+O_h(1)
 \le\frac{8W}{5\cdot2^{27}}+O_{h,\lambda}(1)
 <\frac m{24\cdot12^6}
$$
eventually, since $35\cdot2^{27}-64\cdot24\cdot12^6=111149056$.
The index interval has $N/P+O(1)\ge2^{15W/16}$ members for
large $W$. Mixing complete blocks and discarding a remainder
therefore costs $O(W^{-5/4}+2^{-W/16})$. Conditioning on the
trit costs a bounded factor, as its probability tends to $1/3$.
Use the same $m$ in every comparison. The $j+i=O(W)$
removals cost $o(1)$ altogether. Erase the fixed $h'$ by
(1) of L13897 with step one, exponent one, and delay
constant $1/2$.

For every $0\le t\le m$ in either sample, repeated halving
gives $T^t x\gg_{h,\lambda}2^{W/8}$. Since $W=w+O_{h,\lambda}(1)$,
the extra hypothesis for a small visit gives $W/8-r\to+\infty$.
Hence no relevant visit can have occurred by $m$. All tests
are functions of the observed pair. For a test of a specified
total count at $a\ge m$, one must also retain the delayed
count, since $J_a(x)=J_m(x)+J_{a-m}(T^m x)$.

### Comparison for larger odd moduli

Without the elementary size hypothesis assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Use [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
on the same image interval, with just the identity input.
All primes in $Q$ belong to the fixed set consisting of three
and the prime divisors of $h'$. The finite set can depend on
$h$, since we need (1) for one fixed $h$ at a time.

For uniformity, take any sequence of these comparisons.
After passing to a subsequence, $n/W\to\zeta$ for some
$0<\zeta\le1$, since $W=\log R+\theta j+O_{h,\lambda}(1)$
is comparable to $n$. Moreover
$$
 W-\log Q=\log R+O_{h,\lambda}(1)\ge n-O_{h,\lambda}(1).
$$
Take $\beta=1-\zeta/2$ and $\xi=\zeta/3$. Then eventually
$Q\le N^\beta$, $0<\xi<1-\beta$, and $N^\xi>2^{n/4}$.
At date $\lceil(\log Q)/\gamma+W\rceil$ the class and the
full interval have joint laws at distance $o(1)$ in total
variation for the endpoint and count together with the
first date, site, and count at entry into $[1,N^\xi]$,
including absence. The endpoint determines the component.
From the entry one can follow all later visits, including
the entry itself. Before it no target or small site of
interest can occur. The observation date need not precede
the deadline. All the tests therefore transfer, and since
every sequence admits this argument, the transfer is uniform.

In both comparisons apply the ordinary laws and (5) on the full
image interval **after** transferring the small visit event.
There is no need for the minimizing time itself to be preserved
under the transfer. The bounded changes to times and log scales
leave (4) and (5) valid. This proves (1) on intervals of length
at least $\lambda R$, and then on all intervals by letting
$\lambda\downarrow0$.

## 3. Negative input and the time margin

Use the same shortcut formulas on signed integers to compute
the first $D$ parities of $-v$. Put
$$
 j_v=J_D(-v),\qquad z_v=T^D(-v).
$$
The reflected map $y\mapsto-T(-y)$ sends a positive odd $y$
to $(3y-1)/2$ and an even $y$ to $y/2$. It stays positive, so for
$v\in I_V$ we have
$$
 1\le -z_v\le3^{j_v}2^{-D}v,\qquad
 \theta j_v\ge D-n-1.                                       \tag{6}
$$
In particular $|z_v|/(3^{j_v}R)\le2^{1-D}$.

Keep the unreduced intercept in
$$
 x=qv+2^D c=2^D u-v,\qquad u=bv+c.
$$
For $0\le t\le D$, induction gives
$$
 T^t(2^D u-v)-T^t(-v)=2^{D-t}3^{J_t(-v)}u.
$$
The difference is even for $t<D$, so those departures agree
in parity. Thus the lifted site at $D$ is
$Y(u)=3^{j_v}u+z_v$. For $u\in[R/2,5R]$ the halving
bound gives $T^t x\ge u-2^{-D}v\ge R/4$ for all $0\le t\le D$
when $D$ is large. This exceeds $2^r$ and all fixed targets.
Hence $G_F(x)=G_F(Y(u))$ and we can test early entry on the
remaining path.

Put $L=D+\log R$. In all families $\log X<L+2$. Use the
deterministic upper deadline on the remaining path
$$
 k=\left\lfloor\frac{L+2+s}{\gamma}\right\rfloor-D.
$$
This fixes the test before choosing $b,c$. For
$w=\log R+\theta j_v$, (6) implies
$$
 w-\gamma(k+16r)\ge\gamma D-n-s-16\gamma r-3.                \tag{7}
$$
Since $2^3<3^2$ and $3^5<2^8$, we have $1/5<\gamma<1/4$.
For (b) and (c) the right side is
$(12\gamma-5/4)n-3$. Here $\log R\ge CD$,
$\log R=O_C(n)$, including in (c) since $An\le p<A(n+1)$.
Thus (5) holds uniformly. Also $w/8-r\ge CD/8-n/4\to+\infty$,
so §2 applies in its elementary form.

For (d) the right side of (7) is at least
$(1/2-2\gamma)\delta D-3$. Again $w\asymp n$ and (5) holds,
now using the second comparison of §2. This includes $B=1$
when the modulus is prescribed. In every family (1) holds
for the early test with this upper deadline, and for the
centered labels.

## 4. The interval in the class

Write $a'=2^D c$. The desired sample corresponds exactly to
$$
 V-a'/q\le v<2V-a'/q.
$$
As $b\ge B$ and $c<R/8$, we have $0\le a'/q<V/4$ for
large $D$. This interval lies in $I_V$, contains
$[V,3V/2)$, and selects exactly $V$ integers. In all cases
$D-n\to\infty$, so $R/8<q$. Distinct parameter pairs give
distinct pairs of modulus and residue, since $q$ determines
$b$ and $2^D$ is invertible modulo $q$.

For varying $b$, (2) with unit weights now gives $E\to0$
in probability by the nonnegative upper test. It gives
convergence of each label mass to its natural value. Keep
a finite set of labels of natural mass at least $1-\eta$
and apply (2) simultaneously on them. Their total absolute
error tends to zero in probability. Off the set the error is
at most $2\eta$ plus the error on the set, by total mass one.
Letting $\eta\downarrow0$ proves convergence in total variation.

It remains to retain enough reduced pairs. The modulus is
odd and $3\mid q$ costs $1/3+o(1)$ in the draw of $b$.
For each prime $5\le l\le B$ divisibility of $q$ selects one
class of $b$ modulo $l$, independent of $c$. The probability
that such a prime divides both $q$ and $c$ is at most
$$
 \sum_{5\le l\le B}
 \left(\frac1l+\frac1B\right)\left(\frac1l+\frac8R\right)
 \le\frac14+o(1).
$$
Here one can sum over all integers on the right by bounding
the main sum by $\int_4^\infty x^{-2}\,dx$ and the cross terms
by the harmonic sum. For primes larger than $B$ condition first
on $b$. There are at most $(\log q)/\log B$ such divisors,
each costing at most $1/B+8/R$. In (b) their number is bounded.
In (d) it is $O_\delta(n/\log n)$ with $B\ge n$. Both costs
tend to zero. Thus reduction retains at least $5/12-o(1)$ of
the pairs. This preserves convergence in probability. For any
fixed list, choose tolerances tending to zero sufficiently
slowly that both errors are within tolerance except on a
vanishing fraction. The retained count is $\gg BR$.

## 5. Prescribing the modulus

Take $q=2^p-1$ as in (c) or (d). Now draw only $c$. Fix
$h\ge1$ and let $\mathcal C$ be all integers in $[0,R/8)$
in one residue class modulo $h$. This gives all intercepts
when $h=1$. For fixed $v\in I_V$, the condition that $v$
belong to the sample from §4 cuts out just one interval
$$
 I(v)=[0,R/8)\cap
 \left[\frac{q(V-v)}{2^D},\frac{q(2V-v)}{2^D}\right).
$$
Consequently $u=bv+c$ with $c\in\mathcal C\cap I(v)$
ranges over one class modulo $h$ in an interval. Apply (1)
to any of the tests in §3. Even for short or empty intervals
the bound is $o(R)$ per $v$, uniformly. Since
$|\mathcal C|=R/(8h)+O(1)$, this gives
$$
 \frac1{V|\mathcal C|}\sum_{v\in I_V}
 \sum_{c\in\mathcal C\cap I(v)} f_v(bv+c)=o(1).
$$
For the nonnegative upper test this bounds the average of
$E$ by $o(1)$. For an indicator of a label less its natural
mass, each intercept contributes exactly $V$ terms before
normalization. The displayed expression is the corresponding
mass of the averaged law minus its natural value. The finite
truncation argument of §4 gives total variation convergence
of this averaged law. In particular the mean of $P_a$ tends
to $d_a$.

By Markov's inequality discard $o(R)$ intercepts so that
$E=o(1)$ uniformly on the rest. One can use the cutoff
$\sqrt{\mathbb E_c E}+1/n$ with the expectation over all
intercepts, independent of $h$.

Since $p$ is odd, $q$ is prime to six. For each prime
$l\mid q$, the order of $2$ modulo $l$ divides $p$ and
cannot be one, so it equals $p$. In particular $l\ge p+1$.
There are at most $p/\log(p+1)$ distinct such primes, so
the loss to nonreduced classes is at most
$$
 \frac{p}{\log(p+1)}
 \left(\frac1{p+1}+\frac8R\right)=o(1).
$$
The two discards together remove $o(R)$ intercepts and hence
an $o(1)$ fraction of every $\mathcal C$ for fixed $h$.
Renormalizing on the remaining intercepts changes the
averaged law by $o(1)$ in total variation.

For fixed $3\nmid a$ and $0<\eta<d_a$, let $\pi$ be the
fraction of the remaining intercepts in $\mathcal C$ with
$P_a\ge d_a-\eta$. Since $P_a\le1$,
$$
 d_a+o(1)\le\pi+(1-\pi)(d_a-\eta),\qquad
 \pi\ge\frac{\eta}{1-d_a+\eta}-o(1).
$$
This proves the count by distinctness in §4. The argument
only takes first moments over intercepts at the prescribed
modulus.

Finally $\log(X/q)=n+1$. In (b), $\log X<(A+1)n+2$,
and in (c), $\log X<p+n+1<(A+1)(n+1)$. Both give
$\epsilon\log X\le n+1$ eventually. In (d), $\log q=D+o(D)$
uniformly, while $n/D\to\gamma-\delta$. This gives the
stated limit for $\log q/\log X$ and proves all parts.
