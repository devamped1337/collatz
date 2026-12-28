---
name: theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/_proof
desc: |
  Count short ordered intervals by spacing and by
  monotonicity at a fixed lift. Isolate recent dates
  using the input residue. Construct large contributions
  from either side by choosing consecutive intervals.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/_index|L15864]].
We first prove (2) and (3) using the occupation bound,
the input residue estimate, and the two results on
binary loss stated there. Sections 7–10 give the
abstract examples independently.

## 1. Ordered intervals in one band

Set $\mathcal P=\mathcal P_\theta$. For one start $y$ put
$$
 \begin{aligned}
 r_t&=\log(Z_t(y)/y),\qquad I_t=[r_t,r_{t+1}),\\
 u_t&=|I_t|=[T^ty\ {\rm odd}]\log(1+1/(3T^ty)),\\
 S_n(y;s)&=\sum_{0\le t\le n}\mathcal P^{n-t}W_t(y;s).
 \end{aligned}
$$
In a band $m\le r_t<m+1$, $m$ an integer, the intervals
are consecutive and lie in $[m,m+2)$. At $s+j\theta$
each crossing weighs at most $2^{-m}/y$ and requires
$s+j\theta-\log y$ to have an integer translate in $I_t$.
One $j$ has at most two uses in the whole band.

On any consecutive segment of distinct sites the
occupation bound gives, for $0<\delta<1$,
$$
 \#\{t:u_t\ge\delta\}\ll\delta^{-\rho},\qquad
 \sum_{u_t<\delta}u_t\ll\delta^{1-\rho}.                      \tag{6}
$$
Indeed $u_t\ll1/T^ty$ and summation on dyadic length
ranges gives the second bound. For the entropy exponent
this uses the elementary part of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].

Consider a consecutive part of this segment in the band
with $J\le i=n-t<2J$, $J$ dyadic. Put $H=\sqrt J$.
Count all incidences of $j$ with the indicated dates,
weighted by $b_i(j)=2^{-i}\binom ij$ with zero extension,
leaving the factor $2^{-m}/y$ aside. We claim that under
(1) this count is at most
$$
                  C\sum_t u_t+O(H^{-\xi})                    \tag{7}
$$
for some $\xi>0$ depending only on the bounds in (1)
and (6). The sum is over the chosen part.

## 2. Three estimates

The central binomial estimate and successive ratios give
$$
 b_i(j)\ll H^{-1}\sum_{v\ge1}e^{-cv^2}
                          [|j-i/2|\le vH],
$$
where $v$ is integral and $c>0$. For any convergent
denominator $q$, every $q$ consecutive $j$ give circular
spacing at least $1/(2q)$ by best approximation with
the preceding convergent. For $q=1$ use one index.
Thus for one date the count is at most
$$
                   C(1/H+1/q)(1+q u_t),                      \tag{8}
$$
by splitting the window into $O(1+vH/q)$ blocks.

For any convergent denominator $Q\ge H$ the combined
count for $u_t<\delta$ is at most
$$
 C\left(\frac H Q+\frac{1+\delta^{-\rho}}H+
                  \frac QH\delta^{1-\rho}\right).             \tag{9}
$$
Split the dates into blocks of length $Q$ and delete
every date with $u_t\ge\delta$. There are at most
$O(1+J/Q+\delta^{-\rho})$ runs left. In a run with
total length $U$ on the line, the indices lie in an
interval of length at most $Q/2+2vH+2$. Spacing in
blocks of $Q$ and at most two uses per index give
$O((1+v)(1+QU))$ incidences. Sum over runs and $v$,
using (6). The proof without deletions also gives
$$
              O(H/Q+1/H+(Q/H)\textstyle\sum_t u_t)           \tag{10}
$$
on any contiguous part of the band, even with repeated
sites.

For a **lower** convergent $a_0/q<\theta$ with next
denominator $Q\ge H$, the short intervals also cost at most
$$
 C(1/H+1/q)
            (1+\delta^{-\rho}+q\delta^{1-\rho}+J/Q).          \tag{11}
$$
Write $\varepsilon=q\theta-a_0\in(0,1/Q)$. This time
split only at the deleted dates. In a run of $D$ dates
with union of length $U$, the condition is
$$
 q(s-\log y)+m'+\varepsilon j\in q I_t,\qquad
                           m'\equiv a_0j\pmod q.
$$
The integers $j$ in the window span at most $D/2+2vH$,
so there are at most $1+qU+\varepsilon(D/2+2vH)$
choices of $m'$. Fixing $m'$ fixes one class of $j$
modulo $q$. As $j$ increases, the lifted points increase,
so the selected $t$ cannot decrease. But their centers
$(n-t)/2$ then cannot increase. Thus the selected $j$
span at most $2vH$. Each pair $(m',j)$ has at most
one use since the intervals are disjoint. Sum the
resulting bound $1+2vH/q$ per lift over the runs and
the Gaussian weights, using $H/Q\le1$. This proves (11).
For an upper convergent the ordering argument fails.

## 3. Choosing the lengths

Choose $0<a<1/\rho$ sufficiently close to $1/\rho$ that
with $b=a(1-\rho)$ we have
$$
                  \beta_+<1+b,\qquad \beta_-<1+2b .
$$
Let $\beta=\max(\beta_+,\beta_-)$ and take $\zeta>0$
with $\beta_+(1+\zeta)<1+b$ and $\zeta<b/\beta$.
For large $H$, let $q_0\le H<q_1$ be consecutive
denominators and $Q$ the first greater than $H^{1+\zeta}$.
Write $q$ for the predecessor of $Q$.
We have $q_0\gg H^{1/\beta}$.

For $u_t\ge q_0^{-a}$ sum (8) with $q_0$. By (6) this
costs $O(\sum u_t+q_0^{a\rho-1})$. If $q>H$, also use
(8) with $q_1\le H^{1+\zeta}$ for
$H^{-a}\le u_t<q_0^{-a}$. This costs
$O(H^{a\rho-1}+H^\zeta q_0^{-b})$. All errors save
powers of $H$.

For the remaining dates take $\delta=q^{-a}$ if
$q\le H$ (then $q=q_0$), and $\delta=H^{-a}$ otherwise.
For an upper convergent at $q$ use (9). Its first two
terms save powers since $Q>H^{1+\zeta}$ and $a\rho<1$.
The last term is $O(q^{\beta_+-1-b})$ if $q\le H$, and
$O(H^{\beta_+(1+\zeta)-1-b})$ otherwise.

For a lower convergent with $q>H$, (11) costs
$O(H^{a\rho-1}+H^{\zeta-b}+H^{-\zeta})$. For a lower
convergent with $q\le H$, all terms in (9) and (11)
save powers except possibly, respectively,
$$
                  T_1=q^{-b}Q/H,\qquad T_2=H^2/(qQ).
$$
Use the better bound, since
$$
 \min(T_1,T_2)\le(T_1^2 T_2)^{1/3}
        =(Q q^{-1-2b})^{1/3}\ll q^{(\beta_--1-2b)/3}.
$$
This proves (7), enlarging the constant for bounded $H$.

## 4. Uniform bounds over dates

The sum of (7) over dyadic ages costs $O(1)$ on any
distinct segment of the band since the lengths sum to
at most two. Age zero costs at most one. On an escaping
orbit, restricting to $t\ge R$ and $n-t\ge A\ge1$
thus costs at most
$$
                C\left(\sum_{t\ge R}u_t+A^{-\xi/2}\right)      \tag{12}
$$
per band. The length sum tends to zero by (6).

If there are finitely many cycles, the number of periodic
dates in a band is uniformly bounded in terms of that
list, since the gain per lap on each cycle is positive.
The initial nonperiodic portion has distinct sites.

Alternatively assume bounded partial quotients, which
imply (1). On a periodic tail with least period $p$
and $k$ odd departures per lap, write $\alpha=p-k\theta$
for the positive gain per lap. If $\alpha\ge1$ there
are at most $p$ dates of the tail in one band and they
are distinct. For $\alpha<1$ put $D_0=p/\alpha$. There
are $O(D_0)$ consecutive dates of the tail in the band.
Use (7) on ages below $p$. For a block meeting ages
at least $p$, restrict to those ages, so $J\ge p/2$
and the total length is bounded by
$\min(2,(1+J/p)\alpha)\ll\min(1,J/D_0)$.
In (10) for $J\le D_0$ take a convergent denominator
$Q\ge\sqrt{D_0}$ comparable to $\sqrt{D_0}$ by the
bounded ratios. This gives
$O(\sqrt{J/D_0}+1/\sqrt J)$, summable on those blocks.
For $J>D_0$ take $Q\ge\sqrt J$ comparable to $\sqrt J$.
The cost $O(1)$ occurs in only boundedly many blocks
by the bound on consecutive dates. All constants in
this alternative are independent of the cycle.

Restore and sum the factors $2^{-m}/y$. We obtain
$$
                    \sup_{n,s}S_n(y;s)\ll1/y.                \tag{13}
$$
For fixed $y,s$, $S_n(y;s)\to\sum_t\int_0^1 W_t(y;v)\,dv$.
Indeed each fixed date mixes uniformly to its integral
under $\mathcal P^{n-t}$ by (6) in the
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof|proof of L15862]].
The large bands are uniformly negligible. In a fixed
band of an eventually periodic orbit there are finitely
many dates. For an escaping orbit, (12) controls large
dates of age at least $A$. At smaller ages there are only
finitely many angles $s+j\theta$, each with at most
two uses in a band, so these late crossings disappear
for fixed $A,s$. The integrals are summable since the
sum over dates of $W_t(y;s)$ is at most $2/y$ by
disjoint crossings of the geometric grid.

## 5. Keeping only actual starts

We first prove
$$
 \lim_{A\to\infty}\limsup_{n\to\infty}
              \|\mathcal P^A L_{n-A}-\lambda\|_\infty=0.       \tag{14}
$$
By (7) in the proof of L15862, for fixed integer $A\ge1$
and $n>A$ the function here before centering equals
$$
 \mathcal P^n L_0+\tfrac12\sum_{t<n-A}
       \mathcal P^{n-1-t}\sum_{y\ge1}\chi(y)W_t(y;\cdot+\theta),
 \qquad\chi(y)=3[y\equiv2\bmod3]-1 .
$$
On $2^\ell\le y<2^{\ell+1}$, for $t\ge\ell$ group by
$(T^\ell y,J_\ell(y))$. All subsequent crossings are
common on each group. By
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at length $2^\ell$, step one, time $\ell$, and modulus
three, the sum of absolute group sums of $\chi$ is
$O(2^\ell(1+\ell)^{-3})$. Positivity and (13) bound the
sum over dates for each group representative by $O(2^{-\ell})$.
For $t<\ell$ the absolute crossing sum on the block
is $O((1+t)2^{-\ell}3^{t/2})$, uniformly in phase, by
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_proof|L15861, proof (5)]].
Summing in $t<\ell$ costs exponentially little in $\ell$.
Thus all but a fixed finite list of inputs may be removed
at arbitrarily small uniform cost.

For each remaining escaping $y$, the terms with $t\ge R$
are bounded by (12) with the band factors restored,
since all ages are at least $A$. On an eventually periodic
orbit the high bands are uniformly small and each fixed
band has finitely many dates. Take $R,A$ large on this
finite list. Each fixed earlier date and the bounded
Riemann integrable $L_0$ mix uniformly to their means.
Thus the difference from the phase integral tends to
zero in the order of (14). For each fixed $A$ that
integral tends to $\lambda$ by (5) of the proof of L15862.
This proves (14).

Now put
$$
 R_{A,j}(y)=3^j2^{-A}\#\{x:T^Ax=y,\ J_A(x)=j\}.
$$
Scaling the two crossing heights by $2^A3^{-j}$ gives
$$
 L_n(s)-\mathcal P^A L_{n-A}(s)
    =\sum_{j=0}^A\sum_{y\ge1}
       (R_{A,j}(y)-b_A(j))W_{n-A}(y;s+j\theta).                \tag{15}
$$
For fixed $A,j$ the coefficient in parentheses is a
bounded mean-zero function modulo $3^A$ for all sufficiently
large $y$. Indeed each parity word of count $j$ gives
$2^Ay=3^jx+c$ with fixed carry $c$. It allows one
class of $y$ modulo $3^j$, and the inverse has the
prescribed parities by the parity bijection modulo $2^A$.
Positivity is automatic for large $y$. Thus each such
word contributes mean $2^{-A}$ to $R_{A,j}$.

For fixed $A$ the tail $y\ge2^\ell$ in (15) tends to zero
uniformly in $n>A,s$. On every sufficiently large block
of exponent $l\ge\ell$, if $n-A\ge l$, use the same
grouping at time $l$ with modulus $3^A$ and this
mean-zero coefficient. Each common weight is at most
$2^{-l}$. For $n-A<l$ use the early absolute estimate
above. The constants may depend on $A$.

Choose $A$ by (14) before taking this cutoff. On the
finite part of (15) dropping the negative binomial terms
bounds the result above by actual crossings of starts
$x\le2^{A+\ell}$, each counted once. The finitely many
nonescaping starts have $Q=\infty$ by L15861 and give
uniformly $o(1)$. By positivity this upper estimate
works for every larger fixed $X$. For the lower bound
use (1) of L15862 at **each fixed** $X$. This proves
the norm estimate of (2). Each retained escaping start
crosses only finitely many boundaries at a fixed phase
since $Q(x)<\infty$. Thus (2) holds also at every fixed
phase, including zero.

## 6. Separated components

Assume the extra hypothesis of (3). For starts meeting
at $T^a x=T^b y$ with finite completed heights,
$$
                Q(x)/Q(y)=2^{a-b}3^{J_b(y)-J_a(x)}.
$$
If this equals $2^k$ with integral $k$, then $a-b=k$
and the counts agree. For $k=0$ both crossings coincide
at all sufficiently late dates. For $k\ne0$ we have
$Z_n(x)=2^k Z_{n-k}(y)$ eventually. After translating
by $k$ in the logarithm, the two intervals for $y$ at
$n-k$ and $n$ are disjoint, even at ties by the half-open
convention. Eventually their union lies in a log interval
of length less than one, so they stay disjoint modulo one.
Different limiting phases separate on any fixed finite list.

For such a list comprising all heights through $R$, a
group of height $r$ therefore contributes a peak of
$m(r)/Z_n(x_r)$ on an odd departure of its representative
and zero otherwise. This tends to the indicated expression
in (3) with an additive $o(1)$ for that list. It is finite
since $x\le Q(x)$. To exhaust by these lists, fix an
accurate cutoff $X$ in (2), then take $R$ large enough
to include all its escaping starts. The upper estimate
persists by positivity and the lower one follows by
comparison with all escaping starts through $R$.

Finally $m(r)/r\to0$ at large attained $r$. Bound $m(r)$
by the difference of the counting function of L15862 at
$r$ and $(1-\delta)r$ for $0<\delta<1$, divide by $r$,
and let $\delta\downarrow0$. This justifies the full
supremum in (3). Every escaping start has infinitely
many odd departures, giving the second line of (3).

## 7. Preparing the examples

For the abstract assertions, write $\|u\|$ for distance
to the nearest integer. For consecutive convergents
$a/q,a'/q'$ of an irrational $v$, the signed errors
have opposite signs and
$$
                (q+q')^{-1}<\|qv\|<1/q'
$$
for large $q$. Every circular gap among $hv\bmod1$ for
$0\le h<q+q'$ is at most $\|qv\|$. If $qv-a>0$, advance
the index by $q$ when $h<q'$ and subtract $q'$ otherwise.
Both changes move forward on the circle by at most
$\|qv\|$. If $qv-a<0$, subtract $q$ when $h\ge q$
and add $q'$ otherwise. Thus any half-open arc of
length $\|qv\|$ meets this set, also after a common
translation.

To choose $v$, use next partial quotient
$\lceil q^{d+\epsilon-1}\rceil$ at infinitely many
convergents on the prescribed side and one elsewhere.
This is possible since the sides alternate. The recursion
for denominators gives $q'\asymp q^{d+\epsilon}$ there.
For the upper side choose $\epsilon$ small enough that
$d+\epsilon<2$, so $q'\le q^2$ eventually. Fix $v$
before choosing a sparse subsequence for the construction.

We describe two kinds of stages. In each, $D=q$ gives
the weaker assertion for an arbitrary $v$ satisfying
$q'\gg q^{d+\epsilon}$ infinitely often on that side.
For the amplified examples on the chosen rotations use
$D=\lfloor q^{1+\delta}\rfloor$, $0<\delta<\rho\epsilon/4$.
In both cases the selected intervals have successive
endpoints in the variable $\log Y_t$, their last
endpoint is strictly below one, and all their endpoints
approach one. At other dates leave $Y_t$ constant, except
for a single joining interval just before the first date
of each stage. Start at $\log Y_0=9/10$. The joining
interval runs from the preceding final value to the
first endpoint of this stage. By taking $q$ large
at each choice, make the new first endpoint closer
to one than one tenth of the previous final distance.
The joining intervals then cost a summable amount in
$\rho$ powers. All lengths are at most $1/10<\log(4/3)$.
Choose $q$ growing at least geometrically and separate
the stages in time as specified in Section 10.

At any hit the crossing weight is at least $1/2$. We
use the elementary consequence of Stirling's formula
that $b_i(j)\gg_C i^{-1/2}$ for $i$ large and
$|j-i/2|\le C\sqrt i$.

## 8. Upper convergents

Let $e=a-qv>0$, $N=6Dq$. For integers $D\le j<2D$ use
$$
 t_j=N-2jq,\qquad
 [\log Y_{t_j},\log Y_{t_j+1})
             =[1-(j+1/2)e,1-(j-1/2)e).
$$
Larger $j$ means an earlier date. These adjacent intervals
cost $De^\rho\ll q^{\delta-\rho\epsilon}$, a summable
bound over the stages, and $De\to0$.

At $n=N$ and phase zero, index $jq$ has angle $1-je$
modulo one, exactly the midpoint. For $n=N+h$ with
$0\le h<Dq$, take phase $-\lfloor h/2\rfloor v$ and
increase each index by $\lfloor h/2\rfloor$. The points
remain at the midpoints. The new indices are central for
ages $2jq+h$ comparable to $Dq$. The total contribution
from this stage is at least
$$
                  c D/\sqrt{Dq}=c\sqrt{D/q}.                  \tag{16}
$$
For the amplified construction at any fixed $s$, take
$h=2b$ with $0\le b<q+q'$ such that $s+bv$ lies in
$[-e/2,e/2)$ modulo one. Section 7 supplies $b$, and
$2(q+q')<Dq$ for large $q$ since $q'\le q^2$ and
$D/q\to\infty$. All the same hits persist. The date
may depend on $s$.

## 9. Lower convergents

Let $e=qv-a>0$, $H=\sqrt{q/e}$, $A=D/q$, and
$N=\lceil8AH^2\rceil$. Here
$H\gg q^{1/\rho+\epsilon/2}$, so $D/H\to0$. For
$1\le l\le D$ set
$$
 z_l=1-(2D-l)/H,\qquad
 j_l^*=(z_l+\lceil2A\rceil-l/q)H^2 .
$$
Choose $j_l$ nearest to $j_l^*$ in the class
$a j_l\equiv l\bmod q$. Then $|j_l-j_l^*|\le q/2=o(H)$.
The values decrease strictly since the successive
differences before rounding are $H^2/q-H$ with
ratio to $q$ tending to infinity. Both $j_l$ and the
increasing dates $t_l=N-2j_l$ are comparable to $AH^2$.
Indeed the factor multiplying $H^2$ in $j_l^*$ lies
between $A$ and $2A+2$, with $3$ an upper bound when
$A=1$ and $A\to\infty$ in the amplified construction.

At $t_l$ place the interval of width $1/H$ centered
at $z_l$. The intervals are consecutive and cost
$DH^{-\rho}\ll q^{\delta-\rho\epsilon/2}$. For every
$j\equiv j_l\bmod q$ with $|j-j_l|\le H/4$ we have
$$
             jv\equiv z_l+(j-j_l^*)/H^2\pmod1
$$
since $v=a/q+1/H^2$. Its distance from the center is
at most $(1/4+o(1))/H$. Thus all these indices hit at
phase zero and $n=N$. There are $\gg H/q$ of them
for each $l$.

For $n=N+h$, $0\le h<AH^2$, increase each index by
$\lfloor h/2\rfloor$ and use phase $-\lfloor h/2\rfloor v$
as before. Each index stays within $O(H)$ of the center
of its binomial row of age $2j_l+h\asymp AH^2$. This
gives a lower bound by a positive constant times
$$
              D(H/q)(AH^2)^{-1/2}=\sqrt{D/q}.                 \tag{17}
$$
For a fixed phase $s$ in the amplified construction
take $h=2b$ with $0\le b<q+q'$ and
$\|s+bv\|\le1/(8H)$. This is possible by Section 7
since $\|qv\|=q/H^2=o(1/H)$ and $q+q'=O(H^2/q)$.
All hits persist inside their half widths and $h<AH^2$
for large $q$.

## 10. Two orders of averaging

For any fixed finite list of earlier stages, including
their joining intervals, the propagated sum converges
uniformly to its own integral. Indeed
$\mathcal P_v^i$ sends every Riemann integrable periodic
function uniformly to its integral. For nonconstant
Fourier characters this follows from
$|(1+\exp(2\pi i k v))/2|<1$ for $k\ne0$. Approximate
continuous functions by trigonometric polynomials, then
bound interval indicators above and below by continuous
functions of arbitrarily close integrals and use Riemann
sums.

The sum $m$ of all the integrals is finite since the
log intervals are disjoint in $[9/10,1)$. Positivity
and the finite lists give $\liminf_n\inf_s G_n(s)\ge m$.
Each stage gives (16) or (17) on a positive proportion
of the dates up to the end of its indicated observation
window, choosing the phase at each date. In the amplified
examples this proves $\limsup_M U_M=\infty$. Each fixed
phase also receives this contribution somewhere in each
sufficiently late window. For $D=q$ the lower bounds
are instead positive constants, with a fixed-phase hit
at zero. They give a strict excess over $m$ after first
retaining a finite earlier list whose integral is within
half this constant of $m$. This gives both strict upper
limits in that case.

After each stage the finite list through it converges
uniformly to its own integral. Choose an arbitrarily late
cutoff $M$ past the observation window such that the
mean up to $M$ of the supremum error from that integral
and the supremum error at $M$ are both less than the
reciprocal of the stage number. Choose the next stage
with its joining date after $M$. The future integral
tends to zero with the stage number since its intervals
all lie above the last endpoint. This proves both lower
limits, with one common subsequence for every fixed
phase.

Finally, after truncation before date $R$, the contribution
of the tail to the average at any one phase is bounded by
$$
 \frac1M\sum_{i<M}\mathcal P_v^i
                      \left(\sum_{t\ge R}w_t\right)(s).
$$
This follows by reversing the order of age $i$ and
date $t$, then using positivity. The function inside
is the crossing test of the single interval $[Y_R,2)$,
so is Riemann integrable and has integral tending to
zero as $R\to\infty$. Apply uniform convergence to the
mean for each fixed $R$, then send $R$ to infinity.
The finite part converges uniformly to its own mean.
This proves the last line of (5).
