---
name: theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_proof
desc: |
  The root decreases strictly under two changes of a parity
  word. Bounds on the split ratios at first records give a
  period test on a moving window. Periodic rationals pass
  arbitrary finite minimum and congruence tests.
tags: []
sources: []
created: 2026-12-26T08:16:07Z
updated: 2026-12-26T08:16:07Z
---

# theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_index|the fixed-start tests]]. We use
the walk measure and moment of [[theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/_index|L15447]] and the roots and
counts of [[theory/models_computation/tao_power_rate/L15448_modular_improvements_in_binary_classes/_index|L15448]]. The least miss comparison uses [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]]
and [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]. Growth on escape uses the elementary bound of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]. All logarithms are binary.

## 1. Count scales

The length $k$ parity bijection respects passage to shorter
words, hence identifies infinite parity words with binary
addresses. In the notation of L15448 the weight $U/I_0$
integrates to one under $\mu$. On a parity prefix $\nu$ of
length $k$, the unweighted suffix has measure $2^{-k}\mu$.
Integrating the weight gives
$$
 \sigma([a]_k)=2^{-k}I(\nu)/I_0 .
$$
For $k\ge1$ put $P=P_k$, $C=C_k$, $r=r_k=P/C$ and
$w=\log(B\lambda_k/P)$ with $\lambda_k=3^{J_k}2^{-k}$.
By L15448,
$$
 \sigma([a]_k)\asymp\frac{1+\log^+ r}{2^k P},\qquad
 \frac{N_k}{N_0}\sim\sigma([a]_k)
    \frac{\sqrt v E(r,w)}{c\mathcal H(r)} .
$$
Here $\mathcal H(r)=\int r/(r+Z)\,d\mu$ and
$E(r,w)=2\Phi(\sqrt{\gamma/w}\mathcal H(r))-1$.
At fixed $k$ the last factor tends to one, and the empty
prefix gives mass one exactly.

The logarithm of the class mass satisfies
$$
 -\log\sigma([a]_k)=k+\max_{i<k}D_i(a)+O(\log(2k))\quad(k\ge1)
$$
since $P_k$ lies between $2^{\max_{i<k}D_i}$ and $k$ times
that value, while $\mathcal H(r)\asymp1+\log^+r=O(k+1)$.
The same estimate holds for $N(q,a,k)/N(q,1,0)$ through
$k\le\eta v$, since the extra factor
$\sqrt v E(r,w)/(c\mathcal H(r))$ is bounded above and
$\gg1/(1+k)$. In particular the quotients are defined for
large $q$. For $k=o(\sqrt v)$ that extra factor tends to one.

For a visitor $a$, the values of $C_i$ alternate between
$C_H$ and $2C_H$ from $H$ on. Hence
$$
 P_k=\tfrac32 C_H k+O_a(1),\qquad
 \log r=\log k+O_a(1),\qquad
 w=v-\gamma k+O_a(\log k).
$$
Thus $\mathcal H(r)\sim\log k$ and $PI(\nu)\sim(\log k)/3$
by the growing $P$ estimate. Substitution gives
$$
 \sigma([a]_k)\sim\frac{2}{9 I_0 C_H(a)}\,\frac{\log k}{k\,2^k}.
$$
For a miss use
$$
 2^i T^i a/a=\prod_{j<i,\ \xi_j=1}(3+1/T^j a).
$$
Each odd site is at least three, so $D_i\ge\delta_3 i-O_a(1)$,
where $\delta_x=2/\log(3+1/x)-1$. At the least miss $m$ all
sites are at least $m$, hence $D_i\ge\delta_m i$.
Using $P_k\ge C_{k-1}$ in the count law, for $k\to\infty$,
$k\le\eta v$,
$$
 \frac{k\,2^k\sqrt{v-\gamma k}}{B\log k}N(q,a,k)\longrightarrow
 \begin{cases}
 2c\rho/(9C_H(a))&H(a)<\infty,\\
 0&H(a)=\infty .
 \end{cases}
$$
Indeed for a visitor $E(r,w)\sim c\mathcal H(r)/\sqrt w$
and $w\sim v-\gamma k$. On a miss use $E/\mathcal H\ll v^{-1/2}$
and $PI(\nu)\ll k$. At $m$ the expression is
$O_m(k^2 2^{-\delta_m k}/\log k)$, and the logarithm estimate
gives lower local dimension at least $1+\delta_m$.
Here $m$ is odd and both neighbors are visitors by halving.
By L14438, $m$ eventually uniquely maximizes $W_q$. There is
a second miss $m'$ since $Tm>m$ also misses. The first two
weights are eventually $1/m,1/m'$ at those labels. Indeed
every fixed visitor through $m'$ has weight $O_{m'}(1/B)$
and all larger labels have weights at most $1/(m'+1)$.
Also $m\equiv3\bmod4$, as otherwise $T^2m<m$. The odd
target $Tm$ is prime to three, at most $2m$, and all its
predecessors miss one. Apply L13795 to $Tm$ at ternary precision zero. For fixed
$m$ and sufficiently large $X$ there are at least
$X/(2^{3750000000} Tm)$ qualifying odd starts in $(X/4,X)$.
Every Syracuse visit to this odd target is also a shortcut
visit. Divide by $X$ and pass to the limit to obtain
$1-\rho\gg1/m$. Thus the total
coefficient $\rho c_*$ drops by $\gg1/m$ from $c_*$ at a miss.

Let $k_h$ be the first date of $D_{k_h}=h$ on a miss. Then
$$
 \sum_{h=1}^L r_{k_h}
 =\sum_{i<k_L}\sum_{h\le L,\ k_h>i}2^{D_i-h}\le k_L,
 \qquad r_k=P_k/C_k .
$$
For each $i$ the levels in the inner sum exceed $D_i$.
Thus their geometric sum is at most one.
At $m$, $h\le k_h\le h/\delta_m$. At least half the levels
through $L$ therefore have $r_{k_h}\le2/\delta_m$.
The first visits to lower levels, including zero, give $r_{k_h}\ge1-2^{-h}$.
On these selected levels tending to infinity, $k_h\le\eta v$,
$$
 N(q,m,k_h)\asymp_m\frac{\rho B}{2^{k_h+h}\sqrt v}.
$$
Each lift $d>2^{k_h}$ in this class requires $d<B/(3\cdot2^h)$
for improvement by the maximum bound in L14438.

## 2. Dimensions and signs

For $0\le d\le1$, both the level set of local dimension
$1+d$ and the set of upper local dimension at least $1+d$
for $\sigma$ have Hausdorff dimension $H_2((1+d)/2)$ in the
binary metric, with $H_2$ binary entropy. Indeed local
dimensions use $-\log\sigma([a]_k)/k$. For $d>0$ use the
logarithm estimate and cover infinitely often by length $k$
words reaching $(d-\varepsilon)k$, $0<\varepsilon<d$.
Reflection bounds their number by twice the binomial upper
tail count. Its exponent is at most
$H_2((1+d-\varepsilon)/2)$ by the binomial estimate. Sum
the costs for any larger exponent over $k$, then let
$\varepsilon$ decrease. At $d=0$ use the ambient bound.
For the lower bound take independent bits of mean $(1+d)/2$.
Almost surely $D_i/i\to d$, hence $\max_{i<k}D_i/k\to d$,
and cylinder masses under this law have exponent
$H_2((1+d)/2)+o(1)$. For any fixed entropy loss restrict
to a set of positive measure where the corresponding upper
mass bound holds uniformly beyond one length. Summing over
its cylinder covers proves the lower bound, with the all-ones
point enough at $d=1$. The measure $\sigma$ itself has local
dimension one almost everywhere since its maximum is finite.
It is singular to the uniform binary measure, under which
the walk is unbounded above almost surely.

For any fixed words $\nu,\omega$, in parity coordinates,
$$
 \sigma(\nu1\omega)<\sigma(\nu0\omega),\qquad
 \sigma(\nu10\omega)<\sigma(\nu01\omega).
$$
Compare roots at a common infinite suffix of finite $Z$,
writing $P,C,\lambda$ for the data of $\nu$, with values
$0,1,1$ at the empty word. At $t=u\lambda$, exchanging
$01$ for $10$ increases $F(u)$ by $uC$ times
$$
 \frac1{1+t}+\frac8{1+9t/2}-\frac4{1+3t}-\frac1{2+t}
 =\frac1{(1+t)(2+t)}+\frac{4+6t}{(1+9t/2)(1+3t)}>0.
$$
The terms after the pair are unchanged. For the single
replacement let $U_i$ denote the root with bit $i$ after
$\nu$ and with the same suffix. At $u=U_1$, the increase
$F_1(u)-F_0(u)$ is $uC$ times
$$
 -\frac{3+t}{(1+t)(1+3t)}
 +\sum_{i\ge0} a_i2^{S_i}
 \left(\frac2{1+3z_i}-\frac1{2(1+z_i)}\right),
 \qquad z_i=t\beta_i\lambda_i/2 ,
$$
where the indexed data now refer to that suffix. Since the
whole sum of powers for bit one is $P+C+2CZ$, the upper
root bound gives $0\le z_i\le3/8$. The parentheses lie in
$[1/2,3/2]$, so the total factor is at least
$(3Z+2)/2-3\ge Z/2$ and is $O(Z)$. Thus $U_1<U_0$.
Integrate with the fixed continuation $\omega$ included
in the suffix for both inequalities. By moving ones earlier
and then adding ones, strict decrease follows whenever every
prefix count weakly increases and some increases strictly.

On $[U_1,U_0]$ the derivative of $F_0$ is comparable to
$P+CZ$. The denominators before squaring are at most $5/2$
by the root bound and the sum of the coefficients is
$2+3(P+C+CZ/2)$. Consequently
$$
 U_0-U_1\asymp\frac{CZ}{(P+CZ)^2}.
$$
For $r=P/C\ge1/2$, let
$\mathcal J(r)=\int rZ/(r+Z)^2\,d\mu$. This is comparable
to one. For bounded $r$ use continuity and positivity.
At $r\ge1$, put $K=\lfloor\log r\rfloor$. Above $K$ bound
the integral by $\sum_{j>K} r2^{-j}$ and below or at $K$
by $r^{-1}\int Z\,d\mu_K$. For the lower bound at least
half the unit mass with maximum $K$ has
$2^K\le Z\le48\cdot2^K$ by the same moment bound.
The integrated root difference is therefore comparable to
$1/P$ and the integrated sum equals $2I(\nu)$. It follows that
$$
 \operatorname{sign}\Delta_k(a)=(-1)^{\xi_k},\qquad
 |\Delta_k(a)|\asymp1/\log(2+r_k)\quad(k\ge1)
$$
and the sign holds also at $k=0$.

For a visitor in fact $|\Delta_k|\sim1/\log k$.
The identity $Z=1+2^{S_1}Z'$ on the walk gives
$$
 \mathcal H(x)=\frac{x}{2(x+1)}
 \left(\mathcal H(2(x+1))+\mathcal H((x+1)/2)\right).
$$
Differentiating under the integral on compact ranges gives
$\mathcal H'(x)=\mathcal J(x)/x$. Thus the identity at $x-1$
implies
$\mathcal H(2x)-2\mathcal H(x)+\mathcal H(x/2)=O((\log x)/x)$
for $x\ge2$. Along doublings the increments have a limit by
summability, necessarily one by $\mathcal H(x)=\log x+O(1)$.
Summing the errors gives
$\mathcal H(2x)-\mathcal H(x)=1+O((\log x)/x)$.
The children share $P'=P+C$ and their $r'$ values are
$2(r+1)$ and $(r+1)/2$. For a visitor $P,r\asymp_a k$.
After multiplication by $3P'$ the two integrals $I$ differ
by $2+o(1)$ and sum to $2\log k+O_a(1)$ by the root
asymptotic. Taking their ratio as difference over sum proves
the assertion.

## 3. From the infinite law to one modulus

For $k+1\le\eta v$, when $\log(2+r_k)=o(\sqrt v)$ the count
law gives $\Delta_{q,k}=\Delta_k+o(1)$. Indeed the children
also meet that bound and $w'/w\to1$ since $P'/P\le3$ and
$\lambda'/\lambda$ is $1/2$ or $3/2$. For the empty prefix
use the fixed-class limit. At the selected records for $m$,
the preceding date $k=k_h-1$ has bit one and
$r_k=2r_{k_h}-1\le4/\delta_m-1$. Since $\delta_m\ge\delta_3$,
an absolute $\kappa>0$ therefore gives, for $l\to\infty$,
$l\le\eta v$,
$$
 \#\{0\le k<l:\Delta_{q,k}(m)<-\kappa\}
 \ge\delta_m l/2-O(1).
$$
Use the selected levels through $\lfloor\delta_m l\rfloor$.
The same losses hold for $\Delta_k$ itself.
For an ordinary visitor the finite splits tend to zero
whenever $k\to\infty$ in range.

For a different cycle of least period $p_0$ with $s$ odd
sites, $3^s<2^{p_0}<4^s$ by multiplying $3+1/x$ over
odd sites. The recurrence
$r_{k+1}=2^{1-2\xi_k}(r_k+1)$ contracts on a lap by
$2^{p_0-2s}<1$. Thus in each phase $r_k$ tends to a
positive finite limit. Because $P\to\infty$, the limiting
split in that phase is given by taking the phase limit in
$$
 (-1)^{\xi_k}
 \frac{\mathcal H(2(r_k+1))-\mathcal H((r_k+1)/2)}
      {\mathcal H(2(r_k+1))+\mathcal H((r_k+1)/2)} .
$$
It is nonzero since $\mathcal H$ increases strictly.
The signs recover the parity word, whose least period is
$p_0$ because equal infinite tails force equal starts. The
finite splits approximate these limits uniformly on the
moving window. Thus the limit of the maximum difference is
the maximum over the phases and vanishes exactly for the
claimed periods. This also covers a transient before entry.

## 4. No fixed period on escape

Put $\delta=2/\theta-1$. On escape all sites are distinct,
so L14150 bounds $\sum_{i\ge0}1/T^i a$. In the odd factor
product the logarithms of $1+1/(3T^i a)$ are summable.
Thus $\log T^k a=\theta J_k-k+O_a(1)$ and
$D_k\ge\delta k-O_a(1)$. Write $L=\lfloor51n/50\rfloor$.
Then $\sum_{h\le L}r_{k_h}\le k_L\le L/\delta+O_a(1)$,
so some $n\le h\le L$ has $r_{k_h}\le R=100/\delta$.
Take $k=k_h$. Then $n\le k\le h/\delta+O_a(1)$.
For fixed $p\ge1$ let $u\ge0$ be the first mismatch of
the parity tails from dates $k,k+p$. The tails cannot
agree forever. By parity congruence and the elementary
growth bound $T^p x+1\le(3/2)^p(x+1)$,
$$
 2^u\le |T^{k+p}a-T^k a|\ll_p T^k a,\qquad
 k+u\le\theta(k+h)/2+O_{a,p}(1)\le h/\delta+O_{a,p}(1).
$$
Since $51/(50\delta)<4$, both $k+u$ and $k+Jp$ are at
most $4n$ for every fixed $J$ and sufficiently large $n$.

Write $d_1,d_2>0$ for the absolute constants bounding
$|\Delta_i|\log(2+r_i)$ below and above for $i\ge1$.
Put $d_0=d_1/\log(2+R)$ and fix $J$ so large that
$d_2/\log(2+J)<d_0/2$. In the first $Jp$ steps after $k$,
$r_{k+i}\le2^{Jp}(R+2)$. Hence a mismatch there already
costs $\gg1/p$ in the infinite splits. If there is none,
the block of $p$ bits repeats. Its update is
$r\mapsto2^{-l}(r+A)$, where $l$ is its excess and
$1\le A<2^p$ is its sum of prefix powers. For $l\le0$,
after $J$ blocks $r\ge J$, so telescoping gives at least
one difference $\ge d_0/(2J)$. For $l>0$, block starts
during repetition satisfy $r\le R+2^p$, and all intermediate
values through the mismatch are at most $2^p(R+2^p+2)$.
At the mismatch the opposite signs again cost $\gg1/p$.

In every case the selected comparison has both $r$ values
bounded in terms of $p$ alone, since the second is at most
$2^p(r+2)$ from the first. Thus the finite splits there
have error $o_p(1)$ and both indices are in range. This
gives the asserted lower limit. The argument also applies on
$[n,\lambda n]$ with $\lambda>1/\delta$, replacing $51/50$
by a constant in $(1,\lambda\delta)$ and adjusting $R$.
On a subexponential escape, $\log T^i a=o(i)$ gives
$D_i=\delta i+o(i)$, $k_h\sim h/\delta$, and $u=o(n)$.
Then any fixed $\lambda>1$ works by selecting $h$ between
$(1+\varepsilon)\delta n$ and $(1+2\varepsilon)\delta n$
for $1+2\varepsilon<\lambda$. In either variant require
$\lfloor\lambda n\rfloor+p+1\le\eta v$.

The same period distinctions hold if one first takes the
lower limit in $q$ of the maximum over $K\le k$ with
$k+p+1\le\eta v$, then lets $K$ increase to infinity.
The maxima decrease with $K$. Every fixed $K$ eventually
allows the moving window, giving the escape lower bound.
On visitors and cycles the approximation above is uniform
throughout the allowed indices as $K$ increases, giving
zero on visitors and the same phase maximum on cycles.

The count exponent also separates the cases. For fixed $a$
and $k\to\infty$, $k\le\eta v$, subtract $k$ from the negative log count
ratio and divide by $k$. The result tends to zero for a
visitor and $2s/p_0-1\in(0,\delta)$ for another cycle,
and has lower limit at least $\delta$ on escape by the
logarithm estimate.

## 5. A rational control

For an odd $m\ge3$ with $T^im\ge m$ through $K\ge1$, and
any positive integer $N$ with $v_2(N)\le K$, there exist
positive nonintegral rationals $x$ arbitrarily close to $m$
from below, of reduced denominator coprime to $6N$, congruent
to $m$ modulo $N$, sharing its first $K$ parities, with
$Tx$ periodic and $T^i x>x$ for every $i\ge1$. Their
local dimensions under $\sigma$ tend to $2/\theta$.
Extend $T$ to odd denominators using the numerator parity.

Write $N=2^e3^L Q$, $(Q,6)=1$, $y_0=Tm$ and let $w$ be
the first $K-1$ parities from $y_0$. For a word $u$ use
the formal affine composition $T_u$ in chronological order.
Pick $\ell_*$ with $-2^{-\ell_*}\equiv y_0\bmod3^{L+1}$.
Indeed $y_0$ is a unit there and two generates all units
by $v_3(4^{3^s}-1)=s+1$, obtained by successive cubing.

Modulo $Q$ the maps $T_0(z)=z/2$ and $T_1(z)=(3z+1)/2$
are permutations. Their two compositions in opposite orders
differ by the constant $1/4$, so they generate all translations
by composing with the inverse of one composition. Inverses
are positive powers. Choose $R$ so that
$T_0^{\ell_*} T_R T_w(z)\equiv(z+y_0)/2\bmod Q$ as affine
maps. Indeed the desired map is a translation after $T_0$.
Take $b$ a large positive multiple of the order of $T_1$
modulo $Q$ such that $T_1^b T_w(y_0)>2^{|R|}(m+1)$.
Use order one and no congruence when $Q=1$. Write
$T_R T_1^b T_w(z)=\alpha z+\beta$. Take arbitrarily large
$j$ divisible by the same order, with $\ell\equiv\ell_*$
modulo both orders of two at $Q$ and $3^{L+1}$, such that
$$
 t=2^{j+\ell}/3^j\to\alpha+(\beta+1)/y_0
 \quad\text{from above}.
$$
This follows from density of the irrational rotation
$(\theta-1)j$ modulo the common step allowed for $\ell$.

The word $w1^bR1^j0^\ell$ has fixed point
$y=(\beta+1-(2/3)^j)/(t-\alpha)\to y_0$ from below.
With length $n$ and $s$ ones its denominator divides
$2^n-3^s$, prime to six and a unit modulo $Q$ by the
affine congruence. Thus $y\equiv y_0\bmod Q$.
The identity $2^\ell y=(3/2)^j(\alpha y+\beta+1)-1$
gives the same congruence modulo $3^{L+1}$ for large $j$.
The fixed point follows the word because clearing $2^n$
specifies its unique input class modulo $2^n$.

Set $x=(2y-1)/3$. Its denominator is prime to $6N$ by
the trit congruence and $x$ is odd. The first $K$ bits
and odd congruences give $x\equiv m\bmod N$. Each strict
inequality through $K$ persists for $x$ close to $m$.
At equality the branch fixes $m$ and has positive offset,
so its slope is less than one and the inequality is
strict at $x<m$. The $b$ upward steps protect all of $R$,
as each step loses at most a factor two. The last run of
ones rises and the zeros descend to $y>x$. The limiting
dimension on each such address is $2s/n$ for large $j$ by
the maximum formula, and $s/n\to1/\theta$.

If $m$ is an escaping least miss, any fixed inverse depth
$L$ at the first $K+1$ sites can be included by requiring
$3^L\mid N$. Restrict inverse branches to the same reduced
denominator. Doubling preserves it and the odd inverse
$(2z-1)/3$ does so exactly at $z\equiv2\bmod3$. Congruences
match through $L$ tests, losing at most a trit each step.
The corresponding integer ancestors are at least $m$.
Strict inequalities persist by continuity on finitely many
branches. Equality can only retrace the original path by
nonrepetition on escape, and then the inverse gives $x$.
These examples vary with the specified finite tests.
