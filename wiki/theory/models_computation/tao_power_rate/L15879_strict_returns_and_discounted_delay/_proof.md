---
name: theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/_proof
desc: |
  Retain the affine offset and running maximum at a
  strict arrival. Cut at the earliest tilted minimum
  and sum over laps to a record. For the smaller
  normalization use a stopped walk and group the
  records by the logarithm of their size.
tags: []
sources: []
created: 2026-12-27T02:26:09Z
updated: 2026-12-27T02:26:09Z
---

# theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/_index|L15879]].
All logs are binary except $\ln$. We first reduce the
strict return to a weak ballot. To decide finiteness
we need a uniform estimate on arrivals at the site
of a minimum, with a real interval cut.

## 1. The middle word

Write
$$
 A_i(y)=i-\theta J_i(y),\qquad
 Q_i(y)=\frac{2^{-A_i(y)}y}{T^i y}
       =\prod_{\substack{0\le j<i\\T^j y\ {\rm odd}}}
                      \frac{3T^j y}{3T^j y+1}.
$$
Strip the first even and last odd departures. Thus
$x=2y$ with $M_{p-2}(y)=D_{p-2}(y)=0$ and $w=T^{p-2}y$
odd, and these conditions suffice. The cutoff on $y$
is $vX_p/2=2^{\gamma(p-2)+1-\theta+\log v}$. Apply
[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_index|L15878]]
at height zero with the odd endpoint set. Multiplying
its normalized count by $(v/2)(p/(p-2))^{3/2}$ gives
existence of $B(v)$, with infinity allowed.

Use [[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_proof|L15654 §1]]
at the full cutoff. The last departure of the middle
word is odd, so $w\equiv5\bmod6$. The identity
$x/X_p=(3w/2)Q_{p-2}(y)$ forces an earlier visit to
$w$ by [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]],
since before a first visit the departures are distinct
and avoid one. Thus $w$ is on an extra cycle $C$.
Suppress subscripts on $\lambda,\Delta$ and set
$b=\lambda/(\gamma P)$. We have
$0<\lambda<\log(29/20)$ by the same product bound.
A record is an odd site $w$ such that each arc of at
most one lap ending there has nonnegative excess.
The final lap forces this condition. By
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 §§1,6]]
there are $\Delta\gg P$ records and $0<b<1$ on extra
cycles. With no extra cycle the count vanishes.
With even one, L15654 (3) gives $B(1)>0$, and with
infinitely many it gives $B(1)=\infty$.

## 2. A strict arrival with a prescribed maximum

Fix a positive integer target $z$. A strict arrival
at date $l$ means $T^l y=z$ with $x_i=T^{l-i}y>2^{i/16}z$
for $1\le i\le l$. This condition on size allows the
empty path and implies a first visit. For $J_l=k$
the offset is $U=z-\Lambda y$, where $\Lambda=3^k2^{-l}$.
For a real interval $I$ put
$$
 D_l^I(k,m)=\Lambda\#\{y\text{ arriving strictly}:
                     J_l=k,\ M_l=m,\ U\in I\}.
$$
Here $D_l^I$ denotes a weighted count, distinct from
the excess $D_l(y)$. Let $\mathcal P$ split mass at
$(k,m)$ equally between $(k,\max(0,m-1))$ and
$(k+1,m+1)$. These are the effects of prepending an
even or odd departure. With $D_{-1}^I=0$ put
$E_l^I=D_l^I-\mathcal P D_{l-1}^I$. We claim uniformly
in $z$, for every $B>0$,
$$
          \sum_{k,m}\sup_I |E_l^I(k,m)|\ll_B (1+l)^{-B}.       \tag{3}
$$

**The size condition.** Put $\alpha=15/(16\theta)>1/2$
and let $k_i$ count odd departures in the last $i$ steps.
When the size test at distance $i$ passes, the nonnegative
affine offset gives $3^{k_i}2^{-i}x_i\le z$, so
$k_i<\alpha i$. Each odd $x_i$ contributes
$3^{k_i-1}2^{-i}$ to $U$ by composition. Thus
$$
       0\le U\le C_*=\tfrac13\sum_{i\ge1}2^{-i/16}<8,
$$
using $25^{16}<2\cdot24^{16}$. At the first failure
in reverse, say at $i$, the product gives
$$
 3^{k_i}2^{-i}x_i/z\ge(3/4)\exp(-C_*).
$$
Indeed the earlier tests in reverse bound the sum of
$1/(3x_j)$ for $1\le j<i$ by $C_*$, and the new factor
is at least $3/4$. Since $x_i\le2^{i/16}z$, this forces
$k_i\ge\alpha i-O(1)$.

**The input class.** For each row $D_l^I(k,m)$ the
contribution with $y\equiv2\bmod3$, multiplied by three,
differs from the whole by $O_B((1+l)^{-B})$. To see
this take $l$ large, $k\le\alpha l+1$, and
$d=\lfloor l/256\rfloor$. Then $\Lambda\le3\cdot2^{-l/16}$.
Intersect $I$ with $[0,8]$. The offset test restricts
$y$ to an interval of at most $8/\Lambda+1$ positive
integers. Temporarily keep the size tests only at
distances $i\le l-d$ from the target. On the interval,
all retained tests, including the count, maximum, and
endpoint, are functions of $(D_d,M_d,T^d)$.

Here is the translated form of
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856 (1), (5)–(7)]].
On any $Q\ge2^{2d}$ consecutive positive integers, the
first norm of the class difference for this triple,
divided by $Q$, is $O_B(d^{-B})$. Indeed on an input
interval $(a,a+Q]$ a word of length $d$ with $j$ odd
departures translates both ends of the image interval
in (5) there by $3^j2^{-d}a$. The residue modulo
$3^{j+1}$ is unchanged. Removing the word offset,
of size less than $3^j$, costs at most two points per
word for each class, hence $O(2^d/Q)$ after normalization.
The kernel in (6) there now uses the translated interval
and has first norm at most $1+3\cdot2^d/Q$. Its dependence
on the word still goes only through the count, reversed
minimum, and residue. The digit estimate (7) and the
averaging over the count in §3 there are unchanged.
This proves the asserted comparison. Multiplication by
$\Lambda Q$ costs a bounded factor here. On shorter
intervals use $O(\Lambda 2^{2d})$ directly.

Restoring the omitted tests costs exponentially little.
At a first failure $i>l-d$ the last $l-2d$ steps have
passed, so subtraction gives at least
$\alpha(i-l+2d)-O(1)$ ones in a suffix of the first
$2d$ bits of length $i-l+2d>d$. The parity bijection
of L13856 §1 makes these bits uniform on each block of
$2^{2d}$ successive inputs, also on that many successive
members of a trit class since three is odd. The sum of
the binomial tails is exponentially small in $d$.
A final incomplete block costs $O(\Lambda 2^{2d})$.
This proves the class comparison with every size test.

**Prepending.** The even parent $2y$ of a strict arrival
is always allowed. It has half the weight and unchanged
offset. The odd parent $(2y-1)/3$ exists exactly in
class two. It has $3/2$ times the weight and adds half
the old spacing to the offset. Replacing the shifted
interval by the original one changes at most one point
at each end for each old count, costing exponentially
little by the spacing bound. A failure of the new size
test on an odd parent also costs exponentially little.
Indeed apply the preceding suffix argument to the new
length $l$, with failure at $i=l$. The old count was
at most $\alpha(l-1)$, so the new spacing is still at
most $3\cdot2^{-l/16}$ and the parent interval has
length $O(1/\Lambda)$ at that spacing. The class
comparison at length $l-1$ now gives the other half
weight. The polynomial number of pairs $(k,m)$ is
absorbed by increasing $B$. This proves (3).

## 3. Reflection and the marked limit

For $t,H\ge0$ let $B_t(z,H,I)=D_t^I((t-H)/2,0)$, zero
for invalid indices. Write $P_t(H)$ for the fair walk
mass from zero killed on reaching $-1$, also zero for
invalid indices. Iterating (3)'s defining identity gives
$$
 B_t(z,H,I)=\sum_{\substack{0\le l\le t,\ k,m\\H+d'\ge m}}
                 E_l^I(k,m)P_{t-l}(H+d'),\qquad d'=2k-l.       \tag{4}
$$
The earlier fair word must end with allowance $H+d'$
and the final $l$ steps must respect it. Set
$$
 \beta_z(I)=\sum_{l,k,m}E_l^I(k,m),\qquad
 \sigma_{z,H}(I)=\sum_{l,k,m:\ H+d'\ge m}
                       (H+d'+1)E_l^I(k,m).
$$
Both sums converge uniformly on intervals for fixed $H$
by (3). We have
$$
 \begin{aligned}
 B_t(z,H,I)&=P_t(H)\beta_z(I)+O((1+t)^{-3/2}),\\
 B_t(z,H,I)&\ll(1+H)(1+t)^{-3/2},\\
 t^{3/2} B_t(z,H,I)&\longrightarrow2\sqrt{2/\pi}\,\sigma_{z,H}(I)
                 \qquad(t\equiv H\bmod2,\ H\text{ fixed}),\\
 \sigma_{z,H}(I)&=(H+1)\beta_z(I)+O(1).
 \end{aligned}                                                  \tag{5}
$$
The constants are absolute and the limit is uniform
on intervals for fixed $z,H$.

Indeed reflection gives $P_n(j)=2(j+1)p_n(j)/(n+j+2)$
for $j\ge0$, where $p_n(j)$ is the unrestricted fair
binomial mass. The ratio $p_n(j+2)/p_n(j)=(n-j)/(n+j+2)$
on its support and the Gaussian bound give
$$
 |P_n(j+2)-P_n(j)|\ll
 \left(1+\frac{(j+1)^2}{n+1}\right)
 (1+n)^{-3/2}\exp(-c j^2/(1+n)).
$$
The recursion for $P_{n+1}(j+1)$ therefore bounds a
paired unit change in date and height by $O((1+n)^{-3/2})$.
For $l\le t/2$ decrease time and increase height $l$
times, then decrease height by steps of two to $H+d'$.
Thus the cost per included term in replacing its kernel
by $P_t(H)$ is $O((1+l)(1+t)^{-3/2})$. An omitted row
has $H<2l$, so the same bound holds for its missing
kernel. For $l>t/2$ use (3) with a large power. This
proves the first two estimates. At fixed height reflection
and Stirling give the third by the same tail bounds
and finite truncation of (4). The fourth follows from
$|d'|\le l$ and $H<2l$ on missing rows.

Both $\beta_z$ and $\sigma_{z,H}$ are finite atomless
singular measures, allowing zero. Indeed $\sum_{k,m}D_t^I(k,m)$
converges uniformly on intervals to $\beta_z(I)$ by
telescoping, since $\mathcal P$ preserves mass. The
third line of (5) does the same for $\sigma_{z,H}$ up
to its constant. These positive approximants on $[0,8]$
have maximal atom tending to zero, since each count
contributes at most one point at any offset and each
weight before scaling is at most $3\cdot2^{-t/16}$.
Uniform convergence of the distribution functions
therefore gives continuous limits and the stated
interval measures. For $3\nmid z$ the offsets lie in
the image under $q\mapsto z(1-q)$ of the closed null
range of first-visit products in
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
For $3\mid z$ only the all-even word occurs and the
limits vanish. For $3\nmid z$,
$$
                        \beta_z(\mathbb R)\asymp1.              \tag{6}
$$
The upper bound follows from (3). For the lower bound
sum [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
over $|t-2k|\le\sqrt t$. Each of $\gg\sqrt t$ counts
contributes $\gg1/\sqrt t$ uniformly in the target.

## 4. Cutting at the first minimum

For the middle start $y$ in §1 let $t$ be the earliest
minimizer of $2^{i/16}T^i y$ over $i\ge0$, and set
$z=T^t y$. A minimum exists since $T^i y\ge1$. It occurs
before the second visit to $w$ because from that visit
on each site has an earlier copy one lap back. The
prefix to $z$ is a strict arrival and $2^{i/16}T^i z\ge z$
for all $i\ge0$. Conversely these two conditions give
the earliest minimum. Call any site satisfying the latter
condition a head. By
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof|L14207 §5 (9)]]
the reciprocal tail over all such heads above $U$ is
$O(U^{-\epsilon})$ for some $0<\epsilon<1$. Thus the
count through $U$ is $O(U^{1-\epsilon})$ by summing
over dyadic intervals. A head divisible by three
requires $y=2^t z$, so all such starts through $X_p$
cost $O(X_p^{1-\epsilon})$ by summing in $t$. They
vanish after normalization.

Fix $z\in\mathcal H_C$ and a record $w$ of $C$. Let
$r$ be the first date from $z$ to $w$, and put
$$
 q=2^{-A_r(z)}z/w,\qquad D=D_r(z),\qquad R=M_r(z)-D.
$$
Then $20/29<q\le1$ by L13889. A continuation from $z$
has length $s=r+\ell P$, exponent $A_s=A_r(z)+\ell\lambda$,
and excess $H=D+\ell\Delta$. Its maximum equals its
terminal excess exactly when $\ell\Delta\ge R$.
Indeed this checks the first $r$ steps and every
remaining arc ending at $w$ has nonnegative excess.
The prefix needs length $t=p-2-s$, maximum zero, and
excess $-H$. The parity $t\equiv H\bmod2$ is automatic.

For a prefix of offset $U$,
$$
 \frac{x}{X_p}=\frac32(z-U)2^{-A_s}
      =\frac32 wq(1-U/z)2^{-\ell\lambda}.                     \tag{7}
$$
Here $1-U/z>20/29$ by L13889 on the strict arrival
in this extra basin. Thus $\ell=0$ cannot contribute
since $w\ge3$. Let $I_s(v)$ be the interval of $U\in[0,8]$
where the middle expression of (7) lies in $(0,v]$,
possibly empty. The contribution to the normalized
count is
$$
                  \tfrac34 p^{3/2}2^{-A_s}B_t(z,H,I_s(v)).
$$
Indeed $(t-H)/2+J_s(z)=(p-2)/2$, so
$2^t3^{-(t-H)/2}/X_p=(3/4)2^{-A_s}$. Omit negative
$t$. Each term determines the earliest cut and the
record, and conversely the path determines the term.
For fixed $z,w,\ell$ its limit is given by (5) as
$t/p\to1$. This gives the candidate sum
$$
 \frac32\sqrt{2/\pi}
       \sum_{C,z,w,\ell}2^{-A_s}\sigma_{z,H}(I_s(v)),           \tag{8}
$$
over the indicated heads and records with $\ell\ge1$
and $\ell\Delta\ge R$.

## 5. The delay series

Group (8) at $v=1$ by $z,w$. Write
$$
 L_0=\left\lceil\max\left\{\frac{\log(3w/2)}{\lambda},
                                  \frac R\Delta\right\}\right\rceil,
 \qquad H_0=D+L_0\Delta .
$$
Every row at $\ell\ge L_0$ fits the cutoff. Indeed (7)
gives the upper bound and on the limiting support
$1-U/z\ge20/29$ by the finite rows. Any earlier
contribution must have
$L_0-\ell\le1+2\log(29/20)/\lambda$ by (7) and the
barrier. The same restrictions hold before taking limits.
The group at $v=1$ in (8) is comparable by absolute
constants to
$$
 \frac wz\,2^{-L_0\lambda}
       \left(\frac{H_0+1}{\lambda}+\frac{\Delta}{\lambda^2}\right).
                                                                    \tag{9}
$$
In fact $2^{-A_r(z)}=wq/z$ and (5) bounds each measure
by $O(H+1)$. For earlier laps use $H\le H_0$ and
$2^{(L_0-\ell)\lambda}=O(1)$. For the others sum a
geometric series of ratio $2^{-\lambda}$ and its first
moment, using $0<\lambda<1$. For the reverse inequality
(5) and (6) give mass $\gg H+1$ once $H$ exceeds an
absolute threshold. Skip a fixed number of laps to
reach it, since $\Delta\ge1$. The geometric sums
lose only an absolute factor.

If (9) diverges in total, finite nonnegative truncations
already force $B(1)=\infty$. Otherwise (5) gives the
same summable majorant per group for the terms with
$t\ge\gamma p/8$, at every cut $v\le1$. Within a fixed
group the geometric bound just used permits passage
to the limit in $\ell$.

For $t<\gamma p/8$ and $z\le X_p^{1/4}$ we have
$y\le2^t z<X_p^{1/2}$, negligible after scaling.
For $z>X_p^{1/4}$ each contributing row has
$2^{-A_s}\ll1/z$ by (7), with $0\le H\le t\le p$.
There are at most $p$ durations per head, each fixing
$w$. Thus (5) and the reciprocal tail in §4 bound the
remaining scaled sum by $O(p^{7/2}X_p^{-\epsilon/4})$.
This proves (8) for all $v$ when (9) is summable.
It is the distribution function of the sum of positive
multiples of affine images of the measures in (5),
restricted to $(0,1]$. Their masses are summable.
Countable unions of null sets are null, so the result
is singular and atomless. It has no mass at zero.
Convergence of the distribution functions including
the full mass gives weak convergence.

For each fixed cycle the quantity (9) is comparable,
with constants depending on $C$, to
$$
                       \frac{1+M_r(z)}z\,2^{-\lambda R/\Delta}.
$$
Indeed $L_0=R/\Delta+O_C(1)$ and
$M_r(z)\le H_0\le M_r(z)+O_C(1)$. Also
$r=r_z+O_C(1)$ and $R=R_z+O_C(1)$ since the additional
arc has length less than $P$. We have $M_r(z)\le r$ and
$$
 \gamma r=A_r(z)+\theta D/2
          \le \log z+O_C(1)+\theta M_r(z)/2 .
$$
The sum of $(1+\log z)/z$ over heads converges by the
reciprocal tail. Thus for this cycle, which has a finite
positive number of records, summability is equivalent
to (1). Together with §1 this proves the criterion.

## 6. Upper bound on the smaller scale

Take $n=p-2$, $\xi=1-\theta$, $L=n^{1/10}$. Use only
the stopped comparison and reflection bound of
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 (6)–(8)]]
with $N=n$, date $n$, height zero, and cutoff
$X_p/2=2^{\gamma n+\xi}$. The local limit there excludes
this case. The comparison itself applies since before
stopping, with $i$ steps used and allowance $k\ge0$,
$W=\gamma(n-i)+\xi-\theta k/2>L$ gives
$n-i-1\ge\lfloor(W+\theta-1)/2\rfloor$. Thus the same
L13856 replacement costs $O_B(n^{-B})$ in total for
every $B$, and every surviving path crosses by date $n$.

Let $p_0(t,H)$ be the fair mass first reaching $W\le L$
at time $t$ with allowance $H$ before reaching $-1$.
Here $L-1<W\le L$ and $t\gg p$, so
$$
                p\,p_0(t,H)\ll
      \frac{H+1}{\sqrt p}\exp(-cH^2/p).                       \tag{10}
$$
Up to $o(1)$, $Z_p$ sums $(p/2)p_0(t,H)2^{-W}$ over
cells and residual integers $y\le2^W$ with
$s=n-t$, $M_s(y)=D_s(y)=H$, and $w=T^s y$ odd. They satisfy
$$
 W=\xi+s-\theta J_s(y)=\xi+\gamma s-\theta H/2,
 \qquad -\log Q_s(y)\ge\log w+\theta-1 .
$$
A first visit is impossible by L13889 since
$\theta-1>\log(29/20)$. This includes a first visit
to one, with the endpoint excluded from the product.
A repeated visit to one is impossible since the
preceding step from two would violate $M_s=D_s$.
Thus $w$ is on an extra cycle. Before the first visit
the correction is at most $\log(29/20)$, and each
subsequent lap contributes $\lambda$. Hence
$$
                s\gg(\log w)/b,\qquad
                H\ge c_1(\log w)/b-O(L).
$$
For each $y,w$ the possible durations differ by laps,
with $W$ increasing by $\lambda$ each lap. At most
$1+1/\lambda\ll1/\lambda$ durations fit the strip.
Using $L^2=o(p)$ and absorbing the prefactor of (10)
into the Gaussian, the contribution per residual
integer in this basin is at most a constant times
$$
 2^{-L}\frac1{\lambda}\sum_{w\in C}
              \exp\left(-c_2\frac{(\log w)^2}{b^2p}\right).   \tag{11}
$$

Write $T_0=\sqrt p$, $a=1/b$ and let $o$ be the least
site, necessarily odd. The lap factor at $o$ gives
$\lambda\gg1/o$, hence $a/P\ll o$. Omitting $2^{-L}$,
the terms in (11) with $w<T_0^{1/4}$ cost
$O((a/P)T_0^{1/4})=O(T_0^{1/2})$ if present, since then
$o<T_0^{1/4}$. The others cost
$$
 O\big(a\exp(-c_3 a^2(\log T_0)^2/T_0^2)\big)
                  =O(T_0/\log T_0)
$$
by maximizing in $a$. For each fixed cycle the whole
bound after omitting $2^{-L}$ is $O_C(1)$.

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
restricting the earliest minima of $2^{i/128}T^i y$
to finitely many sites removes an arbitrarily small
fraction of the integers through $2^L$ for large $p$.
Each retained site either never reaches a cycle or
reaches a fixed one. In the latter case the first
visit from $y$ to $w$ takes $O(L)$ steps since the
minimum occurs by $128L$ and the retained list is fixed.
Since $s-\theta J_s(y)=W-\xi=O(L)$ and each lap adds
a fixed positive $\lambda$, we have $s=O(L)$ and
$H=O(L)$. Thus (10) costs $o(1)$ for each of a bounded
number of choices per retained $y$, before the factor
$O(2^{-L})$. For omitted inputs use the uniform bound
in (11), or the fixed-cycle bound when the list of
cycles is finite. Sending the omitted fraction to zero
proves both upper assertions.

## 7. Intervals forced by records

Use [[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_proof|L15654 §5 (16)]]
at $g=0$ for each record separately. Write
$D_w=\log(3w/2)/b$. For all even $p\ge K_1 D_w^2$
that record contributes $\gg D_w/\sqrt p$ to $Z_p$,
with absolute constants, disjointly for distinct records.

Group the records of a cycle by $L_1\le\log w<2L_1$,
with $L_1$ a power of two. For a group of size $n_1$
and a sufficiently large absolute $K$, take
$M=\lceil K(L_1/b)^2\rceil$. Throughout $[M,2M]$
on the even dates the group contributes $\gg n_1$.
Since $Tz\le2z$, the largest site $Y$ satisfies
$\log Y\le\log o+P$. Thus the number of occupied groups
is $O(1+\log((\log o+P)/\log o))=O(\log(2P))$.
Some group has size $\gg P/\log(2P)$. Infinitely many
cycles force unbounded periods since each parity word
determines at most one periodic point by the affine
formula. Also $1/b\gg P$ by the lap bound. This proves
unbounded interval minima with no extra hypothesis.

For (2) only, apply
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
under the stated prime estimate. Its logarithm bound
alone gives
$$
       \lambda\ln2=P\ln2-m\ln3>2^{-5040}m^{-4.12},
       \qquad 1/b\ll P^{5.12}.
$$
The lap product gives $\lambda\ll P/o$, hence $o\ll1/b$
and $\log Y\ll P$. Take $\alpha=25/153=1/6.12$.
By geometric summation over occupied groups,
$$
             \sum (L_1/b)^\alpha\ll(P/b)^\alpha\ll P.
$$
Since $\sum n_1=\Delta\gg P$, some group satisfies
$n_1\gg(L_1/b)^\alpha$. Its interval therefore gives
$Z_p\gg p^{\alpha/2}$ throughout the even dates.
These intervals occur arbitrarily far out, proving (2).
