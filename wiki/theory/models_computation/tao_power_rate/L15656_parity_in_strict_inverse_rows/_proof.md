---
name: theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_proof
desc: |
  Average a short final block over ternary classes using the
  preceding gains. Retain the total and an initial mark. A
  sequence of strict suffixes gives a local comparison when
  the full length exceeds the range of the convolution estimate.
tags: []
sources: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_proof

***

For [[theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_index|L15656]]
we prove the duration estimates first, then compare exact
counts. All unmarked logarithms are binary. Constants in the
proof are absolute unless a dependence is indicated.

## 1. Inverse words and the two choices of root

Write $T(2x)=x$, $T(2x+1)=3x+2$, $\theta=\log 3$,
$d=2-\theta$, and $\sigma=1/128$. At an odd positive $y$
let $A(y)=\min_{i\ge0}2^{\sigma i}T^i y$, attained first at
time $h_y$ and site $z$. Thus $A(y)=2^{\sigma h_y}z$.
The site is odd since a halving strictly decreases the
tilted value. Call $z$ a head when $A(z)=z$.

Use positive gaps $g_i$ to write
$$
 \begin{aligned}
 x_0&=y,& x_i&=(2^{g_i}x_{i-1}-1)/3,& H_i&=\sum_{k\le i}g_k,\\
 B_i&=H_i-\theta i,& w_i&=2^{-B_i},&
 V_i&=\tfrac13\sum_{k=1}^i w_k .
 \end{aligned}                                                     \tag{5}
$$
Here $H_0=V_0=0$. Then $x_i=(y-V_i)/w_i$ and integrality
through $i$ is equivalent to $y\equiv V_i\bmod 3^i$.
Indeed reduce the congruence modulo three for the first
gap, subtract its contribution, and continue. Each integral
step produces a positive odd integer whose next odd site
is the preceding one at that gap.

In the single-root problem retain integral paths with
$x_i>2^{\sigma H_i}y$ at all positive indices. Call these
strict. In the average problem sum over odd $y\le Y$ with
factor $1/Y$, $Y\ge1$, using $x_i>2^{\sigma H_i} A(y)$
instead. In this case the initial segment from the head
$z$ to $y$ in reverse order is uniquely determined by $y$.
It consists of $l$ strict gaps of total $h_y$. The test
on the further gaps says precisely that the entire path
from $z$ is strict. It preserves the first occurrence of
the tilted minimum, including ties later in forward time.

On any strict path from $z$ one has
$$
       B_i>\sigma H_i,\qquad
       1\ge 1-V_i/z\ge c_0>0,\qquad
       V_j-V_i\ll2^{-\sigma i}\quad(j\ge i).                    \tag{6}
$$
The middle quantity is $\prod_{k\le i}(1+1/(3x_k))^{-1}$,
bounded below since $x_k>2^{\sigma k}z$. This proves the
other bounds by (5). For the further gaps of an average
path, $(y-V_i)/y\ge c_0$ by division of the two global
products. Superscript $*$ will denote quantities on the
entire path starting at $z$. In particular
$$
        \frac1Y\le\frac1y\le\frac{w_l^*}{c_0z},
                 \qquad l\le h_y\le128\log Y .                 \tag{7}
$$
The heads satisfy $\sum_z z^{-1+\eta}<\infty$ for some
$\eta>0$. Indeed for $2^b\le z<2^{b+1}$ the head test
forces $\theta J_b(z)\ge(1-\sigma)b-O(1)$, where $J_b$
is the odd count in $b$ steps. Use
$T^b z\le3^{J_b}2^{-b}(z+2^b)$ by expanding the affine
formula. The parity words in this interval occur once
each, since adding $2^i$ preserves the first $i$
parities and flips the next. The binomial upper tail
gives the assertion since $(1-\sigma)/\theta>1/2$.

Give gap $i$ the probability
$$
 P_{\tau_i}(g)=2^{-g}e^{\tau_i(g-2)}/M(\tau_i),\qquad
 M(t)=\sum_{g\ge1}2^{-g}e^{t(g-2)} .
$$
Here $M(0)=1$, $(\ln M)'(0)=0$, and $M(t)\ge1$ by convexity.
The gaps before $y$ in (7) always have zero tilt. Let $W_s(G)$
be the measure in $H_s$ with weight $3^s\prod_{i=1}^s P_{\tau_i}(g_i)$
and mark $G$ fixed by $y$ and the first $r$ gaps, $s\ge r$,
in either problem. Use $Z_s(G)$ for its mass, omit the mark
for the whole measure, and use superscript $\tau$ for a
common tilt. At zero tilt the path weight is $w_s$.

## 2. Packing a short period

On a segment of $L$ gaps starting at any odd integer,
use $B_i,H_i,V_i$ measured from that start. Require
integrality, $B_i\ge0$ throughout, and $B_L\ge\theta u$,
$0\le u\le L$ integral. For nonnegative $f$ modulo $3^u$,
at all small $\omega=\max|\tau_i|$ the sum of weights
times $f(x_L)$ is
$$
           \ll(1+L)^2 e^{C_1\omega L}\operatorname{av}f.        \tag{8}
$$
The mean uses all classes. At total $H_L=h\le40L$,
$0\le V_L\le L/3$ and the integers $2^hV_L$ are distinct.
For $L>1$ subtract $3^{L-1}$ and take the valuation at
two to recover the last gap. Repeat and use $h$ for the
first gap. The endpoint class prescribes one residue
of $2^hV_L$ modulo $3^{L+u}$. Its count times
$3^u3^L2^{-h}$ is $O(1+L)$ by the final gain test.
Changing probabilities costs $e^{O(\omega L)}$. Sum over
$h$. For larger totals use $3^{L+u}\Pr(H_L>40L)$ times
the mean. This decays exponentially by the moment
at $4/3$, since $\mathbb E_0(4/3)^g=2$.

For $a\le u$ following unrestricted gaps, a given list
is integral on a single class modulo $3^a$. The lifts of
this class map bijectively to the output classes modulo
$3^{u-a}$ by the affine formula. Averaging their weight
therefore gives their independent probability times
the mean of any further periodic weight of this modulus.
Conditions on the list itself are allowed.

Let $N$ grow, $u\to\infty$, $u=o(N)$, $\omega\le1/u$,
and $r\le(1-10^{-6})N$. With the earlier test of
Section 1 through $N$, the weighted integral of $f(x_N)$
with the mark $G$ is bounded by
$$
   O\left((1+u)^3\max_{r\le i\le N} Z_i(G)+e^{-c_1 N}\right)
                                  \operatorname{av}f .           \tag{9}
$$
Fix $K=10^4$, let $a_{-1}=0$, $a_i=K^{i+1}u$ for $i\ge0$,
and take $I$ maximal with $a_I\le N/K^2$. Starting with
$i=0$, examine the segments $[N-2a_i,N-2a_{i-1}]$.
A segment passes if its local gain at each length $h$
from $a_i$ to its end is at least $h/10$. For independent
gaps the failure probability is $O(e^{-c_2a_i})$ by a
small negative exponential moment since $d>1/10$.

At the first passing segment take an index $t$ of minimum
gain within it. This precedes its $a_i$th gap and is after
the mark. From $t$ to the end the gains are nonnegative
and the last exceeds $\theta(2a_{i-1}+u)$. Apply (8)
to this part for that exponent. Drop subsequent strict
tests. The last $2a_{i-1}$ gaps average exactly as above
with the extra failure cost $O(e^{-c_2a_{i-1}})$ for
$i>0$. Sum over prefixes through $t$ and then over $t$.
The bound divided by the indicated maximum and mean is
$$
        O((1+a_i)^3 e^{2C_1\omega a_i-c_2a_{i-1}}).
$$
This sums to $O((1+u)^3)$ by $\omega u\le1$ and
$\omega\to0$.

If none passes, use (8) through $N-2a_I$ from the
single root, with period exponent $2a_I+u$ allowed by
(6). Keep the last failure. For the average with
$Y\le3^{N+u}$ use (7) instead and pack from the head
through $l+N-2a_I$ with the same exponent. The cost
outside (8) is polynomial in $N$ by (7) and head
summability. The exponential cost in (8) is $e^{O(\omega N)}$.
Both are absorbed by $e^{-c_2a_I}$ since $a_I>N/K^3$.
For $Y>3^{N+u}$ drop strictness and average over $y$
directly. The number of representatives of each class
modulo $3^{N+u}$ is $O(Y/3^{N+u})$, giving the same
failure saving. This proves (9).

## 3. One more gap

Take $q\to\infty$, $q=o(s)$, $N=s-q$, $\omega\le1/(q+1)$,
$r\le(1-10^{-5})s$. We prove
$$
 \|W_{s+1}(G)-W_s(G)*P_{\tau_{s+1}}\|_1
     \ll \eta_q\max_{r\le i\le s} Z_i(G)+e^{-c_3s},\qquad
 \eta_q=e^{-c_4\ln^2 q}+q^4\omega\,\mathbf1_{\rm mix}.          \tag{10}
$$
Here $\mathbf1_{\rm mix}$ is one when the tilts among the
last $q$ old gaps are not all equal, and the norm sums
absolute masses.

For $q$ free gaps of common tilt write $\mathcal V_q$ for their local
$V_q$, $H_q$ for their local total. For a residue $v$ set
$$
 \begin{aligned}
 R(v,h)&=3^q\Pr_\tau(\mathcal V_q\equiv v\bmod 3^q,\ H_q=h),\\
 R_b(v,h)&=3^{q+1}
    \Pr_\tau(\mathcal V_q+3^q2^{-h} b\equiv v\bmod3^{q+1},\
                                                        H_q=h).
 \end{aligned}
$$
For $|\tau|\le 1/(q+1)$,
$$
 \operatorname{av}_{v\bmod3^{q+1}}\sum_h|R_b(v,h)-R(v,h)|
                       \ll\exp(-c_5\ln^2 q)                    \tag{11}
$$
uniformly in $b$. At $\tau=0$ this is the one-trit
calculation of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Section 2]]. Specifically, in
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, Step 1]]
$F_v^{(1)}$ is the mean squared trit error given the duration and
lower trits at digit $v$ after $v-1$ gaps. Iterate
$F_{12v}^{(1)}\ll(\ln(2v)/v)F_v^{(1)}$ with repeated
floor division by twelve, using monotonicity there.
The first $\lfloor\ln q/(2\ln12)\rfloor$ steps already
give the claimed rate after taking a square root.
At $h\le40q$ the tilt factor depends only on $h$ and
is bounded absolutely. The discarded part in the mean
costs at most twice the tilted geometric tail.

For mixed tilts a direct comparison
with zero tilt costs $O(q\omega)$ in the mean, by
telescoping the product probabilities and the bounded
first absolute moment near zero.

Temporarily drop all strict tests after $N$. Given
the prefix and the gap $g$ at $s+1$, the two extensions
of local total $h+g$ have weights
$P_{\tau_{s+1}}(g)R_{2^{-g}}(x_N,h)$ and
$P_{\tau_{s+1}}(g)R(x_N,h)$, now using the actual
product probabilities. Sum the absolute differences
over $h,g$ first and apply (9) with $u=q+1$. This gives
(10) with possibly smaller $c_4$.

To restore strictness put $\alpha_0=\theta/(1-\sigma)$.
For a single root, or in the average when $Y\le3^{s+1}$
using (7), let $L$ denote the entire strict prefix
length through index $N$, including the earlier $l$
in the average. If its total is at least
$(\alpha_0+10^{-4})L$, then throughout the next $q+1$
gaps the total minus $\alpha_0$ times the length is
$\gg L$. By (6) the product at the cut is bounded below,
and its further decrease is exponentially small by (5),
even before imposing strictness. Thus every integral
extension remains strict. Otherwise the last
$a=\lfloor L/1000\rfloor$ old gaps through the cut have
total below $\alpha_0 a+10^{-4}L<1.8a$ by (6). Use (8)
from the global root at $L-a$ with exponent $a+q+1$,
permitted by (6). The independent lower tail on these
$a$ gaps absorbs the polynomial and $e^{O(\omega L)}$
costs. The same estimate holds on the convolution side,
where the final gap needs no integrality. If $Y>3^{s+1}$
use the local total through $N$. A total at least
$(\alpha_0+10^{-4})N$ suffices by $(y-V_N)/y\ge c_0$
and $A(y)\le y$. The other totals cost exponentially
little by averaging the unrestricted gaps directly over
$y$ as in (9). This proves (10).

## 4. Consequences for the measures

For fixed $P_0>2$ choose $q=\lceil e^{C_2\sqrt{\ln s}}\rceil$
with $C_2$ large enough for $\eta_q\le s^{-P_0}$ in the
common-tilt case. When $|\tau|\le e^{-A_0\sqrt{\ln s}}$
with $A_0$ sufficiently large, this choice is valid.
Applying (10) without a mark, at the same tilt through
all earlier lengths in its range, gives $Z_s^\tau\ll1$
by the convergent product of $1+O(s^{-P_0})$ and the
summable additive errors. The initial bounded lengths
cost at most $3^s$. Thus
$$
          \|W_{s+1}^\tau(G)-W_s^\tau(G)*P_\tau\|_1
                           \ll_{P_0}s^{-P_0}.                  \tag{12}
$$
For a unit single root $Z_s^\tau\gg1$ as well.
At zero tilt this follows from the lower bound for
the limiting mass of the measures $K_s$ in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, Section 4]],
since $y/x_s=w_s/(1-V_s/y)$ is comparable to $w_s$
by (6). At any fixed length the masses are continuous
at zero uniformly in the root by the product probability
bound. Use the uniformly small tail of (12) to transfer
the lower bound.

For small $u>0$ and $|\tau_i|\le20u$ with at most two
changes, take $q=\lfloor u^{-1/8}\rfloor$ at $s\ge q^2$.
With $E=\exp(-c\ln^2(1/u))$ take $c>0$ small enough
that the coefficient from the first part of $\eta_q$
including its constant is at most $E/2$. At the at most
$2q$ mixed indices the sum of the extra coefficients
is $O(q^5u)=o(1)$. For $s\le q^2$ the mass is bounded
by comparison with zero tilt at $H_s\le40s$ since
$u q^2=o(1)$. The rest costs at most $3^s$ times the
exponential tail. Iterating (10) yields
$$
                    Z_s\ll e^{sE}\quad(s\ge0).                 \tag{13}
$$
With a common tilt, the marked version starting at
$s_0\ge\max(q^2,2r)$ gives
$$
   Z_n(G)\ll e^{nE}
       \left(\max_{r\le s\le s_0}Z_s(G)+e^{-c_3s_0}\right)
                                  \quad(n\ge s_0).             \tag{14}
$$
This holds from any $s_0\ge2r$, by using (10) in
the range of (12) up to $q^2$ when needed, since
$20u\le e^{-A_0\sqrt{\ln(q^2)}}$. In the range of (12)
through $n$ the same propagation holds without $e^{nE}$.
These assertions use (10) before bounding the maximum.
For bounded $s_0$ enlarge the constant.

At a single root (13) has the useful refinement
$$
       Z_n^\tau(V_r\in J)\ll_{C} e^{-c_6 r+nE}
                 \qquad (r\le n,\ |J|\le C2^{-\sigma r}).      \tag{15}
$$
For $r\le n\le2r$ the offset $V_n$ must be within
$O(2^{-\sigma r})$ of $J$. At total $h\le40n$ its
distinct values have spacing at least $w_n$ by (5)
and the integer endpoint. Also $w_n<2^{-\sigma n}$ for
$n>0$. The weight for each value is at most
$w_n e^{40|\tau|n}$, so the sum is exponentially small
in $r$ for small tilt. The remaining durations have
the usual exponential tail. Now apply (14) from $2r$.
In the range of (12), at common tilt and all $r\le n$,
the same argument gives (15) without $e^{nE}$.

For either problem, a common tilt $|\tau|\le2u$ and
any $1\le i\le s$ give
$$
 Z_s^\tau\{H_i-\theta i\le di/2-v\}
          \ll \exp(sE-c_7ui-8uv)\qquad(v\ge0).                \tag{16}
$$
Change only the first $i$ tilts to $\tau-8u$ in (13).
On the event the weight ratio is at most
$e^{-8u(di/2+v)}(M(\tau-8u)/M(\tau))^i$, giving (16)
since the log moment ratio is $O(u^2)$.

## 5. At an exact duration

Put $b=e^\tau/2$, $\rho=1-b$, and $r_\tau=1/\rho$.
An extra $e\ge0$ initial halvings allow either parity
of the starting integer. At duration $t=H_n+e$ use
$$
       C_n^\tau(G,t)=\sum_{e\ge0} b^e W_n^\tau(G)(t-e),
          \qquad S_n^\tau(G,t)=2W_n^\tau(G)(t)-C_n^\tau(G,t).
$$
Every path including its spare $e$ has weight
$$
             a_\tau(n,t)=3^n2^{-t} e^{\tau(t-2n)}M(\tau)^{-n}
                          =3^n\rho^n b^{t-n} .                \tag{17}
$$
Only in the average is there the additional factor $1/Y$.
Thus the unweighted counts including spare are obtained
by dividing by (17). The sign in $S$ is positive for
$e=0$ and negative otherwise.

For $N$ independent gaps of common tilt, duration $T$
including spare, the unsigned, zero-spare, and signed
kernels vanish for $T<N$. For $T\ge N>0$ they are
$$
      \binom TN\rho^N b^{T-N}
               \left(1,\frac NT,\frac{2N-T}{T}\right).         \tag{18}
$$
Indeed the coefficient for zero spare is
$\binom{T-1}{N-1}$, and the total follows by summing
compositions.

Take a single unit root and $|\tau|\le20u$,
$n$ large and $t=r_\tau n+O(1)$. Then
$$
                   W_n^\tau(t)\gg n^{-1/2}e^{-nE}.             \tag{19}
$$
Here and below a fixed rounding allowance may enter the
constant. Put $D=\lfloor\exp(c_D\ln^2(1/u))\rfloor$ for
$c_D$ sufficiently small that (12) with $P_0=30$ applies
through $D$. If $n\le D$, telescope (12) from
$a=\lfloor n^{1/4}\rfloor$ with error $O(a^{-29})$.
Discard $H_a=h>40a$ at exponentially small cost in $a$.
At $N=n-a$, $T=t-h$ we have $N-\rho T=O(a)$.
Stirling's formula in (18), and the mass bounds from
Section 4, give
$$
     W_n^\tau(t)\asymp C_n^\tau(t)\asymp n^{-1/2},
       \qquad S_n^\tau(t)/C_n^\tau(t)=(2n-t)/t+O(n^{-3/4}).
                                                                    \tag{20}
$$
For fixed integers $h_0,k_0$ the quotient
$C_{n-h_0}^\tau(t-k_0)/C_n^\tau(t)$ is
$1+O_{h_0,k_0}(n^{-3/4})$ here. Use the identical initial
measure through $a$ and cancel factorials in (18),
since $N/T=\rho+O(a/n)$. If the shifted length exceeds
$D$ by a bounded amount, (12) still applies by choosing
$c_D$ with slack.

To concatenate blocks, enforce a unit last integer in
the lower bound for $W_n^\tau$ in (20). Start at
$n-2,t-40$. If the endpoint is divisible by three,
increase its last gap by two. An endpoint $v$ becomes
$4v+1$, preserving strictness. Let $v'$ be the resulting
unit and $k$ the remaining duration, 38 or 40. Use two
gaps $k-i,i$ with $4\le i\le21$ satisfying
$$
                    2^i\equiv2^k v'-12\bmod27 .
$$
The right side is a unit and two has order 18 modulo 27.
The endpoint $(2^k v'-2^i-3)/9$ is integral and one
modulo three. Reduction modulo three gives legality of
the intermediate gap. Both gaps preserve strictness by
$(2^g-1)/3>2^{\sigma g}$ for $g\ge4$. The total of
the appended pair determines whether to undo the earlier
change, so the construction is injective. It costs
only a constant in weight.

When $n>D$ split it into $\lceil n/D\rceil$ near-equal
integers of size between $D/3$ and $D$. Round cumulative
durations at slope $r_\tau$ to integers with last value
$t$. The blocks meet the conditions just proved and
strict inequalities multiply. The product lower bound
is $\exp(-O(n\ln D/D))$. Taking $c<c_D$ proves (19).

## 6. A common prefix for two lengths

For the remainder assume $u\to0$, $n\ge u^{-40}/2$,
$\ln(1/u)\ge A\sqrt{\ln\ln(3n)}$, and $|t/n-2|\le2u$.
Write $R_n(G,t)=C_n^\tau(G,t)/a_\tau(n,t)$ for raw
counts. We show for fixed integral $h,k$, with $G$
fixed by $y$ and the first $\lfloor n/2\rfloor$ gaps,
$$
 \begin{aligned}
 R_{n-h}(G,t-k)
   &=(F_{h,k}(n/t)+O_{h,k}(\mathcal E_n))R_n(G,t)\\
   &\quad+O_{h,k}\left(e^{-c_8 n\epsilon_n^2}/a_\lambda(n,t)\right),\\
 F_{h,k}(v)&=(3v)^h(1-v)^{k-h},\qquad
       \lambda=\ln(2(1-n/t)),\\
 \epsilon_n&=n^{-1/8}+E^{1/4},\qquad
              \mathcal E_n=n^{-1/8}+E^{1/8}.                   \tag{21}
 \end{aligned}
$$
In particular $\mathcal E_n=o(u^3)$. For the single-root
problem with empty mark the additive error can be
absorbed into the first error by (19). At a root divisible
by three the two counts vanish.

Let $\delta_0=10^{-4}$, $s=n-\lfloor\delta_0 n\rfloor$.
Use this common cut for both lengths. For each path take
the last $i$ minimizing $x_i2^{-\sigma H_i}$ on $[s,n]$
or $[s,n-h]$, respectively. Given $y$, $i$, and the
prefix through $i$, the suffix has the single-root
strict condition at $x_i$. In fact comparisons through
$i$ need only the prefix, and the later strict comparisons
with $x_i$ imply the original lower bounds there. This
remains true with $A(y)$ as threshold. With first lengths
$n'=n-i$, $t'=t-H_i$ the other suffix has parameters
$n'-h,t'-k$. Require
$$
       \delta_0 n/4\le n'\le2\delta_0 n,\qquad
                |t'/n'-t/n|\le 10\epsilon_n/\delta_0.          \tag{22}
$$
This test is common, using the first parameters only.
The two root tests and the non-strict comparisons within
$[s,i]$ are identical.

For either count the failures of (22) have total mass
$O_{h,k}(e^{-c_9 n\epsilon_n^2})$ at the common tilt
$\lambda$, even under $|t/n-2|\le3u$. We prove this
without the mark. If $i-s\ge\delta_0n/2$ the minimizing
inequality and the ratio of the products in (6) give
$$
       H_i-H_s\le\frac{\theta(i-s)+\log(1/c_0)}{1-\sigma}
                                             \le1.8(i-s).
$$
At zero tilt pack through $s$ by (8) using the entire
path starting at $z$ in the average when $Y\le3^{n+|h|}$.
The outside cost in (7) is polynomial, and (6) gives
the needed terminal gain as $\sigma s>\theta(n+|h|-s)$.
Drop all later strict tests, keeping the low duration
event only. The average over classes now gives an
independent geometric lower tail. For larger $Y$ drop
the strict tests throughout and use direct averaging.
Summing the spare weights costs at most two. Thus the
sum over the indicated $i$ is $O(e^{-c_{10}n})$.
Restoring the tilt costs $e^{O(nu^2+1)}$ by (17).

On the other indices the length test holds. Failure
of the slope test implies $|H_i-it/n|>n\epsilon_n$.
At $\lambda$ the prefix tail with that deviation costs
$$
                        O(e^{iE-c_{11}n\epsilon_n^2}).
$$
Use (13) at $\lambda\pm c_{12}\epsilon_n$ with $c_{12}$
small. The derivative of $\ln M$ at $\lambda$ is $t/n-2$
and its second derivative is bounded. The suffix is
strict, so summing it freely including spare costs
$O(e^{(n-i+|h|)E})$ by (13). Sum over $i$, using
$\epsilon_n^2\ge n^{-1/4}+E^{1/2}$. This proves the
failure bound. Dividing by (17) gives the additive
error in (21) since the weights at the two lengths are
comparable.

## 7. Iteration and sign

After the first split use single roots and no further
marks. At every retained prefix with nonzero completion
the new root is a unit. Repeat (22) down to the first
length below $D/2$, always splitting at least once
on the initial row. At length $n_i$ use the same $u,E$.
When $n_i\ge D/2$ we have $n_i\ge u^{-40}/2$ for small
$u$. The total slope change, including the first
split, is
$$
    O_{\delta_0}\left(n^{-1/8}+D^{-1/8}
                       +\ln(3n)E^{1/4}\right)
                 =O_{\delta_0}(\mathcal E_n).
$$
This follows from geometric shrinkage and the choices
$c<c_D$ and $A$ sufficiently large. Hence the wider
hypothesis $|t_i/n_i-2|\le3u$ persists. No retained
branch reaches a bounded length, since its stopping
length is at least a fixed positive multiple of
$\min(n,D)$.

At every split after the first, dividing the failure
bound by (19) at that node's center gives relative
cost $O_{h,k}(e^{-c_{13} n_i^{3/4}})$ on each of the two
unrestricted suffixes. The shifted duration differs
from its center by $O_{h,k}(1)$. Sum the costs over
integer lengths above $D/2$ to see they are negligible
against $\mathcal E_n$. At a leaf apply (20) at the
first slope and undo the common tilt by (17). The
raw-count quotient equals $F_{h,k}(n_i/t_i)$ plus
$O_{h,k}(n_i^{-3/4})$. The slope bound allows the
initial argument $n/t$ at cost $O_{h,k}(\mathcal E_n)$.
Raw counts add with identical prefix factors. Restoring
the relative losses after the first split and the
absolute losses at the first proves (21), also when
the mark selects no common prefixes.

Finally $S_n^\tau(G,t)/a_\tau(n,t)$ is
$R_n(G,t)-2R_n(G,t-1)$, since a positive spare can be
reduced by one. Apply (21) at $(h,k)=(0,1)$ for the
stated sign. The probability laws used here have a
specified finite duration, with no assumption about
the eventual behavior of an orbit.
