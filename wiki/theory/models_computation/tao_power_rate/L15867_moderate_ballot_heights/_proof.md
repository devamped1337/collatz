---
name: theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/_proof
desc: |
  Tilt inverse gaps up to the earliest minimum, keeping
  duration and reversed minimum together. Reflection then
  gives a relative local law. A common tilt bounds the
  contributions of arbitrarily long cycles to the tails.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/_index|L15867]].
We first explain the cycle cutoff. Sections 2–5 prove
a comparison for strict arrivals with a change of weights.
Sections 6–9 use it at one endpoint and in the two tails.

## 1. The correction and the cycle cutoff

Write $C_s(y)$ for the sum of $\log(1+1/(3u))$ over
odd departures $u$ in the first $s$ steps from $y$.
Multiplication gives
$$
 s-\theta J_s(y)=\log y-\log T^s y+C_s(y).
$$
On distinct departures $C_s(y)<1$ by
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889's product bound]].
If one occurs, use the factor $4/3$ there and the bound
$29/20$ on the segment before it. In particular
$\lambda_C$ equals the correction on a lap, so
$0<\lambda_C<1$. On a cycle other than $\{1,2\}$
every odd site is at least three, so
$$
 \lambda_C/P\le (m/P)\log(10/9)<\log(10/9)/\theta<\gamma/2 .
$$
For the last step use $11/7<\theta<8/5$ and
$(10/9)^{13}<4$. Thus $b_C<1/2$ there. The ordinary
cycle has $b_C=1$. In both cases
$\delta_C=(2m-P)/P=(1-b_C)/c\ge0$.

If $x\le X$ and $-D_N(x)=h$ then
$$
 \theta h/2=\log x-\gamma N-\log T^N x+C_N(x).
$$
Hence $h\to\infty$ forces a repeat by $N$. On any path
in the basin of $C$, splitting off its transient part,
whole laps, and a final partial lap gives
$$
                   C_s(y)\le 2+\gamma b_C s.                   \tag{3}
$$

## 2. Strict arrivals and the comparison to be proved

Let $\sigma=1/128$. Call the site $z$ at the earliest
minimum of $2^{\sigma i}T^i x$ the head. It is odd since
a halving decreases this expression. Possible heads are
precisely the integers that are their own head. There
exists $\eta>0$ with
$$
                         \sum_z z^{-1+\eta}<\infty              \tag{4}
$$
over these heads. In $[2^k,2^{k+1})$ the head test at
$k$ requires at least $(1-\sigma)k/\theta-O(1)$ odd
departures, since $T^k z\le 3^{J_k(z)}2^{-k}(z+2^k)$
by composing the affine steps. Each parity word occurs
once there. Indeed increasing the start by $2^i$ keeps
the first $i$ bits and changes the next, the difference
at date $i$ being odd. Since $(1-\sigma)/\theta>1/2$,
the fair binomial tail gives (4).

From an odd $z$ use the inverse gaps of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 §1]].
For positive integer gaps $g_i$ put
$$
 \begin{aligned}
 H_i&=\sum_{d=1}^i g_d,\qquad B_i=H_i-\theta i,\qquad
 w_i=2^{-B_i},\qquad V_i=\tfrac13\sum_{d=1}^i w_d,\\
 x_0&=z,\qquad x_i=(2^{g_i}x_{i-1}-1)/3=(z-V_i)/w_i,\\
 m_j&=\min_{1\le i\le j}(2i-H_i),\qquad m_0=+\infty .
 \end{aligned}
$$
Legal lists of length $j$ have integral sites throughout,
equivalently $V_j\equiv z\bmod 3^j$ using inverses of two.
Strict lists require also $x_i>2^{\sigma H_i}z$ for
$1\le i\le j$. For a head $z$, each strict list with
$e\ge0$ initial halvings gives a start $x=2^e x_j$ with
this head at time $t=e+H_j$, and every such start occurs
once. The intervening even sites obey the inequalities
by halving. The strict bounds of L13814 give
$$
 B_i>\sigma H_i\quad(i\ge1),\qquad z-V_j\ge c_0 z,\qquad
           0\le V_j-V_l\ll 2^{-\sigma l}\quad(0\le l\le j),    \tag{5}
$$
with $c_0>0$ absolute. Indeed $1-V_j/z$ is the product of
$3x_i/(3x_i+1)$ and the reciprocals of $x_i$ are bounded
by a geometric series.

For small $\tau\ge0$ write
$$
 a=e^\tau/2,\qquad q=1-a,\qquad
 P_\tau(g)=2^{-g}e^{\tau(g-2)}/M(\tau)=q a^{g-1},\qquad
 M(\tau)=1/(4aq).
$$
On strict lists put weight $w_j^\tau=3^j\prod_i P_\tau(g_i)$,
where the superscript labels the tilt. Write $W_j(F)$ for
the resulting measure on $(H_j,m_j)$ restricted to an event
$F$ known at the first $l$ gaps. Write $Z_j(F)$ for its
mass and omit $F$ for the unrestricted measure. Let
$\mathcal P_j$ append one independent $P_\tau$ gap,
updating the total and minimum. We prove, uniformly in
$z$ and $0\le\tau\le\exp(-A_0\sqrt{\ln j})$ for a sufficiently
large absolute $A_0$,
$$
 \begin{aligned}
 Z_j&\ll 1,\\
 \|W_{j+1}(F)-\mathcal P_j W_j(F)\|_1&\ll j^{-40}
                                         &&(l\le j/2),\\
 Z_j(V_l\in I)&\ll_D e^{-\kappa l}
                  &&(1\le l\le j,\quad |I|\le D2^{-\sigma l}).
 \end{aligned}                                                  \tag{6}
$$
Here $I$ is an interval, the norm sums absolute masses,
and $\kappa$ denotes positive absolute constants which
may decrease. We take $j$ sufficiently large throughout.
At bounded lengths the crude mass bound $3^j$ suffices.

## 3. Packing and the cost of a short period

Take a segment of $L$ legal gaps starting at any positive
odd integer. Reset the gains $B_i$ at its beginning and
require $B_i\ge0$ throughout, $B_L\ge\theta u$ for an
integer $0\le u\le L$. For $f\ge0$ of period $3^u$,
with full period average $\operatorname{av}f$,
$$
 \sum w_L^\tau f(x_L)
       \ll (1+L)^2 e^{40\tau L}\operatorname{av}f .              \tag{7}
$$
Indeed at fixed $H_L=h\le40L$ the integers $2^h V_L$
are distinct by the recovery in L13814 §1. Subtract
$3^{L-1}$ and take the valuation at two to recover the
last gap for $L>1$, then iterate, fixing the first gap
by the total. The integers lie in $[0,2^h L/3]$ and
each endpoint class fixes their residue modulo $3^{L+u}$.
Thus at this total the bound before tilting is
$O(L+3^u2^{-B_L})\operatorname{av}f$. Use $M(\tau)\ge1$
and sum. For $h>40L$ the cost is at most
$3^{L+u}\Pr_\tau(H_L>40L)\operatorname{av}f$, exponentially
small by Markov's inequality since
$\mathbb E_\tau(4/3)^g\le3$ for small $\tau$.

For a further $d$ gaps with only legality imposed, the
sum of their weights times $f$ at the new endpoint is
a function of period $3^{d+u}$ at the old endpoint.
Its mean is $\operatorname{av}f$ times the independent
gap probability of any restrictions on these $d$ gaps.
Indeed each list is legal at one class modulo $3^d$,
and the lifts give every final class modulo $3^u$ once
by the affine formula. This cancels the weight $3^d$.

We need a bound whose polynomial factor uses $u$ in
place of the length of a long strict prefix. For
$u\to\infty$, $u=o(p)$, $0\le\tau\le1/u$, and $l\le 2p/3$,
$$
 \sum_{\text{strict }p,\ F}w_p^\tau f(x_p)
 \ll\left((1+u)^3\max_{l\le t\le p}Z_t(F)
                  +e^{-\kappa p}\right)\operatorname{av}f.      \tag{8}
$$
Put $K=10^4$, $a_{-1}=0$, $a_i=K^{i+1}u$ for
$0\le i\le I$ with $I$ largest such that $a_I\le p/K^2$.
Consider the disjoint segments from $p-2a_i$ to
$p-2a_{i-1}$ in increasing order of $i$. Call a segment
good if its gain from its own start at every length $h$
from $a_i$ to its end is at least $h/10$. Failure under
independent gaps costs $O(e^{-\kappa a_i})$, by summing
a geometric lower tail since $2-\theta>1/10$. In detail,
for $r<2$ fixed, $\mathbb E_\tau e^{v(r-g)}$ is bounded
below one for small fixed $v>0$ and small $\tau$.
Use $r=\theta+1/10$ here.

At the first good scale $i$, cut at a minimum $t$ of
the segment's gain, including its left end. It lies
before the $a_i$th gap and after $l$. From the cut to
the segment end the gains are nonnegative and the
last gain is at least $(2a_i-2a_{i-1})/10$, greater
than $\theta(2a_{i-1}+u)$. Apply (7) with that period
exponent, bounding the earlier mass by $\max Z_t(F)$
and dropping later strict tests. Average the remaining
$2a_{i-1}$ gaps as above. When $i>0$ they include the
failed segment of scale $i-1$. Summing over the possible
cuts therefore costs at most a constant times
$$
 (1+a_i)^3 e^{80\tau a_i}
 \begin{cases}
 1&i=0,\\
 e^{-\kappa a_{i-1}}&i>0
 \end{cases}
$$
times the maximum and the mean. This sums to the first
term in (8), since $\tau a_0\le K$ and
$\tau a_i\le(K/u)a_{i-1}$ for $i>0$.

If all segments fail, discard $F$ and apply (7) to the
strict prefix of length $p-2a_I$. By (5) its gain exceeds
$\sigma(p-2a_I)>\theta(2a_I+u)$. The remaining gaps
include the last failed segment. Their cost absorbs the
factor $(1+p)^2 e^{40\tau p}$ since $a_I>p/K^3$ and
$\tau\to0$. This proves (8).

## 4. One further gap with the minimum retained

Use $r$ free independent gaps and their local labels
$H_r,m_r,V_r$. For $D=(h,m)$ set
$$
 \begin{aligned}
 R(v,D)&=3^r\Pr_\tau(V_r\equiv v\bmod3^r,\ (H_r,m_r)=D),\\
 R_b(v,D)&=3^{r+1}\Pr_\tau(V_r+3^r2^{-h}b\equiv v\bmod3^{r+1},
                                              \ (H_r,m_r)=D).
 \end{aligned}
$$
For any trit $b$ and $\tau\le1/(r+1)$,
$$
 \operatorname{av}_{v\bmod3^{r+1}}\sum_D
       |R_b(v,D)-R(v,D)|\ll \exp(-\kappa\ln^2 r).              \tag{9}
$$
At $\tau=0$ this is the mean absolute deviation in the
next trit given the lower trits and both labels. The
translation permutes the three lifts. In
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|L13856 §2]]
the squared Fourier bias $a_r$ under just this conditioning
is nonincreasing and $a_{12v}\ll(\ln(2v)/v)a_v$.
Iterate from $\lfloor r/12^k\rfloor$ with
$k=\lfloor\ln r/(2\ln12)\rfloor$. Each factor is
$O((\ln r)/\sqrt r)$ and the initial value at most one.
The deviation is bounded by $\sqrt{2a_r}$, as required.
Up to $h=40r$ the tilt multiplies each summand by the
same bounded factor at fixed $h$. Larger totals cost
at most twice the tilted independent tail in the mean.

Take $r=\lceil\exp(A_1\sqrt{\ln j})\rceil$, $p=j-r$,
and $u=r+1$. Retain strictness through $p$ but temporarily
require only legality in the remaining inverse steps of
each strict list. For fixed prefix and added gap $g$ the
masses at labels $D$ in the two terms of the difference
in (6), before merging labels, are
$$
       P_\tau(g)R_{2^{-g}}(x_p,D),\qquad
       P_\tau(g)R(x_p,D).
$$
Indeed the added inverse gap needs $x_j\equiv2^{-g}\bmod3$.
Appending a list of labels $(h,m)$ to a prefix of length
$p$ updates the minimum to $\min(m_p,2p-H_p+m)$, so
these labels suffice. Sum the absolute differences over
$D,g$ first and apply (8) to that function of $x_p$.
By (9) its mean is $O(\exp(-\kappa\ln^2 r))$.

For restoring strictness let $\alpha_0=\theta/(1-\sigma)$.
If $H_p\ge(\alpha_0+10^{-4})p$, then $H_i-\alpha_0 i$
stays at least a fixed positive multiple of $p$ through
$j+1$, since $r=o(p)$. Thus the additional contributions
to $V_i$ are exponentially small, $z-V_i\ge c_0 z/2$,
and every legal extension stays strict. Otherwise take
$d=\lfloor p/1000\rfloor$. By (5),
$$
 H_p-H_{p-d}<\alpha_0 d+10^{-4}p<9d/5
$$
for large $p$. Use (7) from zero through $p-d$ with
period exponent $d+r+1$, allowed since
$\sigma(p-d)>\theta(d+r+1)$. Drop $F$ and all later
strict tests. Averaging the remaining legal gaps costs
$O(e^{-\kappa d})$ from the first $d$ of them on either
side, even when the last gap is independent. This absorbs
the factor $O((1+p)^2 e^{40\tau p})$.

Choosing $A_1$ large and $A_0>A_1$ gives
$$
 \|W_{j+1}(F)-\mathcal P_jW_j(F)\|_1
 \ll j^{-40}\max_{l\le t\le j}Z_t(F)+e^{-\kappa j}.             \tag{10}
$$
Indeed $l\le j/2\le2p/3$, $\tau u\le1$, and (9) beats
the factor $(1+u)^3$ and the required power. With $l=0$
the running maximum is bounded by iteration, since
$\prod_j(1+O(j^{-40}))$ is bounded and the additive errors
sum. Hold $\tau$ fixed through earlier lengths, where its
range condition still holds.

For the interval bound of (6), first take $l\le j\le2l+2$.
At fixed $H_j=h\le40j$ the possible $V_j$ are distinct
and spaced by at least $w_j$ by integrality and recovery.
They must lie within $O(2^{-\sigma l})$ of $I$, and
$w_j<2^{-\sigma j}$. Summing in $h$ bounds the tilted mass
by $O_D(j e^{40\tau j}2^{-\sigma l})$, exponentially small
in $l$. Larger totals cost exponentially little as in (7).
Iterate (10) from $2l$ onward, keeping the restricted
maximum on its right. The additive errors now sum to
$O(e^{-\kappa l})$. This proves (6).

## 5. The limiting offset and the product law

For fixed head $z$ the measure of $V_j$ with the strict
weights has a weak limit $\beta_z$ as $j\to\infty$,
$\tau\to0$ in (6). Indeed for fixed $l$, (6) gives a
summable bound on the differences of masses for every
event on the first $l$ gaps after length $2l$. Truncate
the iteration at a large fixed length, where continuity
at $\tau=0$ follows by the geometric tails. The errors
beyond it are uniform. This proves convergence on tests of
$V_l$, then weak convergence for $V_j$ by (5) and bounded
mass on a compact interval. By the interval estimate in
(6) and (5), an open interval of radius $2^{-\sigma l}$
has limiting mass $O(e^{-\kappa l})$. Thus $\beta_z$
has no atoms. Convergence on half-lines is uniform in
the cut, including for $V_l$ measured at length $j$ when
$l\le j$ tends to infinity.

For a start in the basin of $C$, let $o$ be the least
odd cycle site and $q_C(x)$ the product to its first
visit as in the statement. At a head arrival
$$
                     q_C(x)=q_C(z)(1-V_j/z).
$$
Indeed $o$ is the least cycle site, since the minimum
cannot be even. No earlier visit to $o$ is possible
before the head, and the initial halvings have product one.
For continuous $f$ on $[0,1]$ we claim
$$
 \gamma\ln2\int f\,d\mu_C
   =\sum_{z\ \text{in the basin of }C}
     \int \frac{f(q_C(z)(1-v/z))}{z-v}\,d\beta_z(v),              \tag{11}
$$
where only heads enter the sum.

By [[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316's weak limit]]
and partial summation, $\int f\,d\mu_C$ is also the limit
of the sum of $f(q_C(x))/x$ through $X$ in this basin
divided by $\ln X$. Here $1/x=2^{-e}w_j/(z-V_j)$ and
$j\le B/\sigma$ by strictness. After division the bound
per head is $O_f(1/z)$ by (5) and (6) at $\tau=0$.

At a fixed head the cutoff on $x$ may be replaced by
$j\le B/(2-\theta)$ at cost $o(B)$ before division.
To see this, under the strict weights at $\tau=0$ the
mass where $|H_j-2j|>\epsilon j$ is $o(1)$ for fixed
$\epsilon>0$. By (6) one can keep the first
$\lfloor\sqrt j\rfloor$ gaps strict and use independent
gaps thereafter with first norm error $o(1)$. The first
part has total at most $40\sqrt j$ outside negligible
mass by (7)'s tail estimate, and the rest has variance
at most $2j$. Discard $e>\sqrt B$ at negligible cost.
Now $\log x=e+H_j-\theta j+\log(z-V_j)$, with last
term bounded at fixed $z$. Outside any fixed relative
window about $B/(2-\theta)$ a mismatch therefore costs
$o(B)$ by taking $\epsilon$ sufficiently small and using
Cesàro averaging. The omitted window costs a constant
times its length plus one. Shrink the window, then use
the weak limit and $\sum_e2^{-e}=2$. Since
$2/(2-\theta)=1/\gamma$ and $\ln X=B\ln2$, summing by
(4) gives (11). This identity of measures also applies
to bounded Borel functions.

## 6. An exact change of weights

Use a reference $Y\ge\epsilon\sqrt N$ bounded above by
any fixed multiple of $N\exp(-A\sqrt{\ln N})$. We use
$Y=h/b_C$ at a fixed endpoint and $Y=H$ for the tails.
Set
$$
 \begin{aligned}
 \alpha&=Y/N,\qquad s_*=cY,\qquad t_*=N-s_*,\qquad
 j_*=(t_*-Y)/2,\\
 q&=j_*/t_*=Q(\alpha),\qquad a=1-q,\qquad \tau=\ln(2a).
 \end{aligned}
$$
Then $t_*-\theta j_*=\gamma N$ and $\tau\sim Y/N$.
Choose $A>A_0+1$, so (6) applies through $j\le N$.

All heights used below tend to infinity. By §1 the path
repeats by $N$, so its head has already occurred. Every
later visit to a repeated site has greater tilted value.
For fixed $z,h$ let $s$ be the steps after the head
through $N$. The necessary data are
$$
 \begin{aligned}
 t&=N-s,\qquad j=(N-h)/2-J_s(z),\qquad w=T^s z,\\
 \xi&=B-\gamma N-\theta h/2,\qquad
 U=2^{B+\theta j-t}=2^{\xi+s-\theta J_s(z)}.
 \end{aligned}                                                  \tag{12}
$$
Use only $0\le j\le t\le N$ and $U\ge c_0 z$. The cutoff
is precisely $z-V_j\le U$. Require $M_s(z)\le t-2j$
for the part after the head. Through the head, the
maximum is
$$
                     M_t=\max(0,2j-t+1-m_j).
$$
In fact the $i$th odd departure from the right begins a
suffix of length $H_i$, and only odd departures increase
the excess. The formula includes $j=0$.

Let $\mathcal W$ sum $a^e$ times the strict mass at
$H_j=t-e$ satisfying the cutoff and $M_t=0$, over all
$e\ge0$. The count at these data divided by $X$ equals
$$
  2^{-N I(\alpha)}e^{-\tau(B-\gamma N)}
  U^{-1+\tau/\ln2} B_\tau^{j-j_*}\mathcal W,\qquad
                 B_\tau=M(\tau)e^{(2-\theta)\tau}.              \tag{13}
$$
Indeed dividing $1/X$ by the strict weight gives
$U^{-1}a^e M(\tau)^j e^{-\tau(t-2j)}$. Use
$$
 \begin{aligned}
 \tau Y-j_*\ln M(\tau)&=t_*(a\ln(2a)+q\ln(2q))=N I(\alpha)\ln2,\\
 \theta(j-j_*)&=s_*-s+\log U-(B-\gamma N).
 \end{aligned}                                                  \tag{14}
$$
In particular $\ln B_\tau\sim(2-\theta)\tau$.

## 7. Reflection after a short strict list

For $j<N/8$ use $\mathcal W\ll1$ by bounded mass and
$\sum_e a^e=O(1)$. For $j\ge N/8$ we show
$$
 \begin{aligned}
 \mathcal W&\ll_\epsilon Y/N^{3/2},\\
 \mathcal W&=2\sqrt{2/\pi}\frac{Y}{N^{3/2}}
              \left(\int [z-v\le U]\,d\beta_z(v)+o(1)\right).
 \end{aligned}                                                  \tag{15}
$$
The second line requires fixed $z$ and
$|t-t_*|+|j-j_*|=O(1)$ and is uniform in the cutoff.

Take $k=\lfloor N^{1/4}\rfloor$, $l=\lfloor k/3\rfloor$.
Use $z-V_l\le U$ instead of the full cutoff. A change
requires $V_l$ in an interval of length $O(2^{-\sigma l})$
by (5), at cost $O(e^{-\kappa l})$ by (6). For that event
on the first $l$ gaps, (6) allows the joint labels to be
generated by a strict list of length $k$ and $n=j-k$
independent further gaps, at first norm cost $O(k^{-39})$
by iteration of probability transitions. Summing over
$e$ with weights $a^e$ preserves both error orders.

Fix the first $k$ inverse gaps of duration $H_k$.
In forward order the independent part, preceded by $e$
halvings, runs for $L=t-H_k$ steps. As $e$ and those
gaps vary this gives each length $L$ binary word with
$n$ ones once. There are $e$ initial zeros and each
one begins a gap. Each word weighs $q^n a^{L-n}$.
For $d=L-2n$ the mass surviving this part is
$$
       [d\ge0]\binom L n q^n a^{L-n}
                  \frac{2(d+1)}{L+d+2}.                        \tag{16}
$$
Use zero for invalid lengths. For $d\ge0$ reflect up
to the first excess one on each failing path, giving
$\binom L{n-1}$ failures, also at $d=0$. The final
$k$ fixed gaps cannot hurt survival if $d\ge k$.

Here $n\asymp N$ and $L\le N$. The binomial mass in
(16) is $O(N^{-1/2}\exp(-\kappa(n-qL)^2/N))$ by
Stirling's formula for $n/L$ bounded away from zero
and one. Elsewhere a binomial exponential tail absorbs
the prefactor after decreasing $\kappa$. The reflection
factor is $O((1+|n-qL|+Y)/N)$. This proves the first
line of (15) using $Y\ge\epsilon\sqrt N$ and bounded
strict mass. In the second line discard $H_k>40k$
at exponentially small cost. Then $|n-qL|=O(k)$,
$L\sim N$, and $d=Y+O(k)>k$. The binomial probability
is asymptotic to $\sqrt{2/(\pi N)}$ and the reflection
factor to $2Y/N$. Use §5 on the restricted mass at $k$
to finish (15).

## 8. The endpoint phase

For $z$ in the basin of $C$ write $b=b_C$. By (3) and
(12), $\log U\le \xi+\log z+2+\gamma bs$. Consequently
$$
                      s\ge(ch-C_1)/b                            \tag{17}
$$
for an absolute $C_1$. In fact $U\ge c_0z$ forces a
repeated departure already on the suffix, uniformly at
large $h$, by the distinct bound of §1. For each endpoint
on the cycle, $U$ then increases by $2^{\lambda_C}$ per
period. By (14), the multiplier in (13) apart from
$2^{-NI(\alpha)}$ is at most
$$
   C_2 U^{-1+C_3\tau}\exp(-a_\tau(s-s_*)),\qquad
              a_\tau=(\ln B_\tau)/\theta\asymp\tau .            \tag{18}
$$
Uniformly in the cycle,
$$
 \sum_{s:\, U\ge c_0z} U^{-1+C_3\tau}
 \ll \frac{P}{1-2^{-\lambda_C/2}} z^{-1+\eta/2}
 \ll b^{-1} z^{-1+\eta/2},                                      \tag{19}
$$
since $\lambda_C<1$ and $\tau\to0$. For $j<N/8$ instead
use $B_\tau^{j-j_*}\ll e^{-\kappa Y}$ directly in (13),
as $j_*\sim N/2$. Summing the remaining factors over all
such dates and heights, after removing the common rate
at fixed $Y$, costs
$O(N^2e^{-\kappa Y})\sum_z z^{-1+\eta/2}$.

Now fix $C,w$ and take $Y=h/b$. For $j\ge N/8$ the
exponential in (18) is bounded by (17). After division
by $2^{-NI(\alpha)}Y/N^{3/2}$, (4), (15), and (19)
therefore allow restriction to finitely many heads.
At each one we can further restrict $U$ to a compact
interval in $(0,\infty)$ by the geometric bound.
The same truncations hold for the main terms below by
(5) and bounded mass.

Write $r_z$ for the first date at $o$ from $z$.
At fixed $z$ and large $h$ every contributing date has
$s=r_z+t_w+iP$, $i\ge0$. By the product to $o$,
$$
 U_i=2^{\xi+a_w+\log(z/(o q_C(z)))+i\lambda_C}.                 \tag{20}
$$
Conversely all integers $i$ giving $U_i$ in the compact
interval are eventually nonnegative. They have
$s=ch/b+O_z(1)$ and $t-t_*,j-j_*=O_z(1)$ by (12) and
(14), so the counts and dates are admissible. Also
$M_s(z)-D_s(z)=O_z(1)$ by periodicity and $\delta_C\ge0$.
Since $t-2j=h+D_s(z)$ the suffix satisfies the barrier.
In (13) only $U_i^{-1}$ remains to leading order in the
multiplier besides the rate.

Sum the second line of (15) against $U_i^{-1}$. We can
use all integral $i$ since the cutoff has zero limiting
mass below $c_0 z$. For fixed $v$, the first term with
$U_i\ge z-v$ contributes
$$
 \frac{2^{-\{\xi+a_w-\log(o q_C(z)(1-v/z))\}_{\lambda_C}}}{z-v}.
$$
Include equality. Subsequent terms have ratio
$2^{-\lambda_C}$. Thus (11) gives precisely $H_w(\xi)$.
The product law is atomless by (11), since each
$\beta_z$ is atomless and its argument in (11) is
strictly monotone. Hence $H_w$ is continuous by dominated
convergence, with mean $\gamma d_C/\lambda_C$ by direct
integration. It has positive minimum because $d_C>0$
by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778's component law]].
In detail, any nonempty invariant set contains an odd
site prime to three by following an odd departure and
halving to the next odd site. Its head is prime to three
as well and has positive mass there. Thus the absolute
$o(1)$ in the phase factor gives a relative error in (1).

## 9. A common tilt for the two tails

Take $Y=H$. For $E_*$ write $b=b_C\ge H/N$ and
$h=bH+u$ with $u\ge0$ on the required parity lattice.
In particular $h\ge H^2/N\to\infty$ uniformly.
At fixed $z,h$ the sum for $j\ge N/8$ divided by
$2^{-NI(H/N)}$ is at most
$$
 \ll \frac{H}{N^{3/2}}z^{-1+\eta/2}
                       b^{-1} \exp(-\kappa\tau u/b)              \tag{21}
$$
by (15) and (17)–(19). The loss $\exp(O(\tau/b))$
is bounded since $\tau\sim H/N$. Summing the exponential
over $u$ costs $O(b/\tau)$. Thus the sum is dominated
by $O(z^{-1+\eta/2}/\sqrt N)$, and the part with
$u>L bN/H$ has an additional factor $O(e^{-\kappa L})$.
The small $j$ contribution of §8 is negligible even after
normalization. Hence (4) allows passage from fixed cycles
to any fixed collection.

At a fixed cycle use (1) through $0\le u\le L bN/H$.
Indeed $h/b\sim H$ for fixed $L$, and the choice of $A$
left room for any fixed multiple in §6. Since
$I'(v)\ln2=v+O(v^2)$ at zero by the entropy formula,
uniformly in this window
$$
 N\ln2\left(I(h/(bN))-I(H/N)\right)
                  =uH/(bN)+o(1).
$$
The quadratic remainder costs $O_L(N/H^2)=o(1)$.
As $h$ increases by two, the phase moves by $-\theta$,
irrational modulo $\lambda_C=P-\theta m$ by irrationality
of $\log_2 3$. Averages of the continuous periodic functions
$H_w$ over increasingly many steps tend to their means
uniformly in the initial phase, by approximating with
trigonometric polynomials and summing geometric series.
The same substitution is valid with the weight
$\exp(-uH/(bN))$ by partial summation. The means over
the $P$ endpoints sum to $d_C/b$. The mesh in $uH/(bN)$
is $2H/(bN)$ with initial point less than one mesh.
Thus the sum of (1) in this window over the cycle is
$$
   2^{-NI(H/N)}\sqrt{2/(\pi N)}
               \bigl(d_C(1-e^{-L})+o(1)\bigr).
$$
Send $L$ to infinity using (21). This gives the second
limit of (2).

For $E_1$ the ordinary cycle gives the same expression
at $b=1$. All other cycles have $b<1/2$, so at $h\ge H$
equation (17) gives $s-s_*\ge ch/(3b)$ for large $H$.
Consequently (21) holds with $u$ replaced by $h$, even
for arbitrarily small $b$. The sum of the last two
factors over these heights is
$$
 \ll (1/b+1/\tau)e^{-\kappa\tau H/b}=o(1/\tau)
$$
uniformly, since $\tau H\to\infty$. Summing over the
heads proves the first limit. Finally L13778 identifies
invariant densities with a single probability measure.
Thus cycle basin densities add even over infinitely
many cycles, and a nonempty invariant complement has
positive density by §8. This gives both equivalences.
