---
name: theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_proof
desc: |
  Extract one profile on an explicit interval of scaled time.
  Two fixed tolerances compare the lengths used by the pair
  and four-point counts. Keep all costs at fixed resolutions.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_proof

***

For [[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/_index|L16029]]. Logs are binary except $\ln$
and $\log_{10}$. The starting point is the change of moment
order in [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098]].
We use its local estimates (1) at all three orders. We give
the argument with a prescribed time interval, allowing a small
negative height and retaining the costs of all the observations.

## 1. Parameters and extraction on a fixed interval

Let $T$ halve evens and take $(3x+1)/2$ on odds. Write
$y_i=T^i x$, $J_i=\sum_{r<i}(y_r\bmod 2)$,
$L_i=3^{J_i}2^{-i}$. For $k,m$ positive integers, $I(k,m)$
counts the largest number of distinct $(y_{km},J_{km})$ on
$2^m$ consecutive integers. Put
$$
 \alpha(k)=\limsup_{m\to\infty}\frac{\log I(k,m)}m,\quad
 \lambda=\log 3,\qquad \beta=\lambda-1,\qquad p=1/\lambda .
$$
The pair at a later time is determined by the earlier pair.
Thus $\alpha$ is nonincreasing and at most one.

Here are the four rows of the calculation. In each row take
$K=10^{D_*-7}$. The parameters $b,l,\mu,\epsilon$ specify
the pair count. In the last two rows $k_4$ and $\eta$ specify
a second count on the same profile.

| $D_*$ | $s$ | $b$ | $l$ | $\mu$ | $\epsilon$ | $k_4$ | $\eta$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $3.2440\cdot10^{12}$ | $0.9153$ | $2^{-18}$ | $50$ | $0.0013$ | $2^{-36}$ | | |
| $4.2029\cdot10^{15}$ | $0.9093$ | $2^{-24}$ | $400$ | $0.00008$ | $2^{-46}$ | | |
| $8.8203186\cdot10^{21}$ | $0.90643$ | $2^{-40}$ | $10^6$ | $10^{-5}$ | $2^{-66}$ | $200000$ | $2^{-34}$ |
| $1.7431548\cdot10^{26}$ | $0.9063109$ | $2^{-52}$ | $2^{24}$ | $2^{-24}$ | $2^{-80}$ | $2^{25}$ | $2^{-52}$ |

Put
$$
 a_*=\left\lceil\frac{1+\mu}{2lb(6-5\beta)}\right\rceil .
$$
In the first two rows use $n_*=22la_*$, $B_*=a_*$ and
$W=(n_*+2)b$. In the other two use $n_*=22l(a_*+1)$,
$B_*=\lceil n_*/(20l)\rceil$, $W=5$. Define
$$
 \begin{aligned}
 \nu&=\epsilon/4,\qquad \xi=(1+1/\beta)\epsilon/2,\qquad
 j=\lceil 2\beta W/\epsilon-1\rceil,\\
 H&=1+\lceil W(2+W/\xi)^j\rceil,\qquad
 M=1+\lfloor 8\ln(1/s)/\epsilon\rfloor .
 \end{aligned}
$$
In all rows $j\ge1$, $W>1$, and
$$
 \log_{10}(1+M(H+1))
 \le\log_{10}(3MW)+j\log_{10}(2+W/\xi)<D_*-7.                 \tag{1}
$$
The [[theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/_index|arithmetic checks]] verify
this and the other numerical comparisons below.

Assume $\alpha(K)\ge s$. For some $k=1+i(H+1)$,
$1\le i\le M$, we have
$$
       (1-\nu/2)\alpha(k-H-1)<\alpha(k)=:\alpha .
$$
Otherwise $\alpha(K)\le (1-\nu/2)^M<s$. Choose a sequence of
$m$ tending to infinity and one start for each pair on a
maximizing interval, with $2^{(\alpha+o(1))m}$ starts.

Discard paths reaching $L_r\le2^{-\nu m}$ by time $Hm$.
Group them by first such $r$ and $J_r$. At the crossing
$$
 y_r=L_r x+\sum_{i<r}\frac{L_r}{2L_{i+1}}(y_i\bmod 2)
$$
lies in an interval of length at most $2^{(1-\nu)m}+Hm$
in each group. All ratios in the sum are at most one.
With $m'=\lceil(1-\nu/2)m\rceil$, this fits in $2^{m'}$
consecutive integers for large $m$. There are at least
$(k-H-1)m'$ steps left. The pair at the end of these steps
from $y_r$ determines the final pair since $J_r$ is fixed.
Thus the number discarded is at most
$O_H(m^2) I(k-H-1,m')$, exponentially smaller.

On $[0,H]$ interpolate $m^{-1}\log L_r$ at $r/m$.
These functions vanish at zero, have slopes in $[-1,\beta]$
and are bounded below by $-\nu$. For each integer $a\ge1$
cover their compact closure by finitely many uniform balls
of radius $1/a$. Along a subsequence with $a\to\infty$, take
$m$ so large that the log of the covering number is at most
$m/a$. Retain a largest part and pass to convergent centers.
This gives one continuous $F$ with the same slope bounds
in the sense of secants, $F(0)=0$, $F\ge-\nu$, and
$$
 \log L_r=m F(r/m)+o(m)\quad(0\le r\le Hm)                     \tag{2}
$$
uniformly on a family of size $2^{(\alpha+o(1))m}$.
No rate of convergence is required. The horizon is fixed.

## 2. A finite supply of windows

For a terminal time $t_*\le H$ put
$$
 G(t)=\min_{t\le w\le t_*}F(w),\qquad
 A(\delta)=\{t\in[0,t_*]:F(t)-G(t)\le\delta\}.
$$
The function $G$ is nondecreasing and $\beta$-Lipschitz.
Indeed if an earlier minimizing point is lost on moving
the left endpoint, compare its value with $F$ at the new
endpoint. Also $G$ is locally constant off $\{F=G\}$.

**Length bound.** Some $t_*$ gives $|A(\epsilon)|\ge W$,
with length measure. Suppose otherwise for every terminal
time. As $G(0)\le0$ and $G$ increases only on the contact
set, $F(t_*)=G(t_*)\le\beta W$ for every $t_*$.

Consider any closed interval $[a,d]$ with
$$
 y\le F\le y+\epsilon+i\epsilon/2,\qquad F(a)\le y+\epsilon/2 .
$$
We show its length is at most $W(2+W/\xi)^i$ for integers
$i\ge0$. The part with $F\le y+\epsilon$ has length below
$W$ by using $d$ as terminal time. This proves the base case.
For the induction, keep the components of $\{F>y+\epsilon/2\}$
in the interval which rise above $y+\epsilon$. Each spends at
least $\epsilon/(2\beta)$ going up in this band and, except
possibly the last, at least $\epsilon/2$ coming down. Hence
there are at most $1+W/\xi$ such components. Apply the preceding
bound with $y+\epsilon/2$ and $i-1$ to their closures and add
the sublevel length. This proves the induction. Taking
$[0,H]$, $y=-\epsilon/2$, $i=j$ now contradicts the choice of
$H$.

Fix such $t_*$. Begin at $t_1=0\in A(\epsilon)$. An ordinary
window has start $t_i$, end $u_i$, width $b_i=u_i-t_i$,
gain $d_i=G(u_i)-G(t_i)$ and size $b_i+d_i$. Given tolerance
$\delta\ge\epsilon$, take $t_{i+1}$ to be the first point
of $A(\delta)$ at or after $u_i$. Gaps contribute no gain.
A final residue observation uses a width for reading bits,
but $u_i=t_i,d_i=0$ in gain and size accounting.

A prescribed ordinary size fixes $u_i$ by inversion of the
strictly increasing continuous function $t+G(t)$. Thus the
end is nondecreasing in the start and size. The next acceptable
start is nondecreasing in the end. Total gain from a fixed
start with equal sizes is nondecreasing in that size.

For any prescribed run, let $S_*$ bound the total width of
each completed prefix, and $w_*$ bound each prescribed width
or size. If $S_*+w_*\le W$ the run fits. At a first failure
the acceptable set would be covered by completed windows and
a final interval from the failing start of length strictly
less than $w_*$. This applies also when a prescribed size
cannot be reached. All observations below fit by this test.

## 3. Symbols and projections

Freeze $J_{r_i},J_{r_i+B_i}$ with $r_i=\lfloor mt_i\rfloor$,
$B_i=\lfloor mb_i\rfloor$, for the finite schedules used on
$F$. The cost is $o(m)$ bits. For $j_i=J_{r_i+B_i}-J_{r_i}$,
(2) gives
$$
              j_i/m\ge p(b_i+d_i-\delta)+o(1).                \tag{3}
$$
This includes the terminal residue since $G$ is nondecreasing.
Write $Z_r=y_r/L_r$. The ordinary symbol is
$$
 \left(y_{r_i}\bmod 2^{B_i},\
    \left\lfloor2^{mG(u_i)}(Z_{r_i+B_i}-Z_{r_i})\right\rfloor\right)
       \in(\mathbb Z/2^{B_i}\mathbb Z)\times\mathbb Z .
$$
The terminal residue keeps only the first component. Each residue
encodes exactly one parity word by successive lifting. Since
$Z_{r+1}-Z_r=(y_r\bmod2)/(2L_{r+1})$ and $J_{r_i}$ is fixed,
it determines the second component.

For a symbol alphabet let $P_i(z)$ count bases $a$ with $a,a+z$
in the alphabet, and $Q_i(z,w)$ those with all four corners
$a,a+z,a+w,a+z+w$. All norms use counting measure. Grouping
shifts by their residue projections only increases the power
sums, since base residue and projected shifts determine all
the symbols when present. Thus L14098 (1) applies. In detail,
for an interval of $B_i$ bits with odd count $j_i$,
$$
 \|P_i\|_q\ll V_q^{B_i} z_q^{-2j_i}\quad(q=10,11),\qquad
 \|Q_i\|_6\ll6.37675795^{B_i}1.52^{-4j_i},                       \tag{4}
$$
with $(z_{10},V_{10})=(1.722,3.97089988)$ and
$(z_{11},V_{11})=(1.678,3.81937414)$.

**Separation.** We detail the argument of
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886 (M5)–(M7)]]
to account for translated intervals and the negative floor.
Apply a difference of two members, or a difference of two such
differences, to $y_{r_i}$, $Z_{r_i}$ and the rounded increment.
Denote the results by $U_i$, $X_i=U_i/L_{r_i}$ and $\widehat V_i$.
For $j>i$,
$$
 \begin{aligned}
 |X_j-X_i|&\le2^{-mG(t_i)+o(m)},\\
 \widehat V_i&=2^{mG(u_i)}(X_{i+1}-X_i)+O(2^{o(m)}),\\
 |X_j-X_i|&\le2^{-mG(u_i)+o(m)}\quad(\widehat V_i=0).
 \end{aligned}                                                  \tag{5}
$$
Sum normalized increments, first from $r_i$, then from the
end of its window, using (2) and bounded rounding errors.
Moreover $|X_i|\le2^{m+o(m)}$ since differences cancel the
interval origin and the correction to each start in $Z_{r_i}$
is at most $Hm2^{\nu m}$.

Suppose the signed symbols vanish on a nonempty set $O$
with last observation $j$. Then for large $m$ at least one
$U_i$ in $O$ vanishes if
$$
       1+G(u_j)-\sum_{i\in O}(b_i+d_i)+|O|\delta<0.             \tag{6}
$$
Assume instead all are nonzero on a subsequence. Use coordinate
forms at two and three and consecutive differences in observed
order followed by the last coordinate at infinity. At two and
three the bounds for $X_i$ are $2^{-r_i-B_i}$ and $3^{J_{r_i}}$
since $2^{B_i}\mid U_i$. At infinity use (5). The log of
the product divided by $m$ is at most
$$
 1+\sum_{i\in O}(F(t_i)-b_i)-\sum_{i\in O,\ i<j}G(u_i)+o(1),
$$
bounded by the left side of (6) plus $o(1)$.

Clear the common power of three. This preserves the product
and yields integer vectors of height at most $2^{O(m)}$.
In each dimension at least two the forms at each place are
independent, rational and fixed. The strict margin therefore
gives a fixed nontrivial rational relation on a further
subsequence by the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

To descend in dimension, let each survivor represent a consecutive
group in observed order, initially a singleton. Keep the last
coordinate of each group with the old binary bound and the
ternary bound for its first coordinate, up to a constant.
Solve for the last participant in the relation. Its new ternary
bound is at most a constant times that of its immediate surviving
predecessor $i$, even if $i$ has zero coefficient. Such a predecessor
exists since the coordinates are nonzero. Delete $i$ and merge
the groups, keeping the participant. If $\iota$ began the
participant's former group, the change in the normalized log
upper bound is at most
$$
 t_i+b_i+G(u_i)-\lambda J_{r_\iota}/m+o(1)\le o(1),
$$
as $t_\iota\ge u_i$ and
$\lambda J_{r_\iota}/m=t_\iota+F(t_\iota)+o(1)$. A preceding
real difference retains its estimate from its own starting
index. Thus the strict margin persists. In dimension one a
nonzero integer has product of its absolute values at these
three places at least one. This contradiction proves (6).

**Completion.** A zero at a later site gives
$|U_i|\le2^{\delta m+o(m)}$ at every earlier site by (5).
Forward from $U_i=\widehat V_i=0$,
$$
             |U_j|\le2^{m(G(t_j)-G(u_i)+\delta)+o(m)}.         \tag{7}
$$
If the exponent rate is below the width at an agreeing residue,
divisibility forces a zero. When comparing two shifts agreeing
on a projection, fix one shift and its witnessing paths.
A bound $2^{\delta m+o(m)}$ on all needed $|U_i|$ gives at most
$2^{m n'\delta+o(m)}$ possible completions for $n'$ sites.
Indeed the integers determine residue discrepancies and adjacent
integers leave $2^{o(m)}$ choices per rounded increment by (5).
Include the site after the last needed increment. For two members
agreeing on projected symbols, even one zero gives equality
of the terminal pairs, since the odd counts at that site are
frozen. Hence those members coincide.

**Graph bound.** In any finite simple bipartite graph let
$P_L,P_R$ count ordered pairs of vertices sharing a neighbor
on their respective sides, including diagonal pairs. Each
pair is counted once. For a nonisolated left vertex the
number sharing a neighbor is at least the average degree of
its neighbors. Summing gives $P_L\ge\sum_{xy}\deg(y)/\deg(x)$
over edges from left to right. The reverse ratio bounds
$P_R$ from below, so the edge count is at most $\sqrt{P_LP_R}$.

## 4. Pair count with fixed widths

Use $\delta=\epsilon$, all widths $b$, and the following
constants for $q=10,11$.
$$
 \begin{aligned}
 \rho_q&=(q+1)/(2q),& \omega_q&=1-\rho_q,\\
 e_q&=p\log z_q,& f_q&=(\log V_q)/2,&
 \gamma_q&=(f_q-e_q)/\rho_q,\\
 A&=\rho_{10}(\gamma_{10}-\gamma_{11}),&
 B&=e_{10}-\omega_{10}\gamma_{11}. &&
 \end{aligned}
$$
Here $e_{10}>e_{11}>\omega_{11}\gamma_{11}>0$ and
$B>5A/7>0$. In the first two rows take order eleven alone.
In the last two fix a time $v$ specified below. At a block
start strictly before $v$ use order ten and otherwise eleven.
A block of order $q$ consists of $2ql$ ordinary windows.
Stop at the first block end satisfying
$$
       S=\sum_i(\rho_{q_i}b-\omega_{q_i}d_i)\ge1+\mu .
$$
Every summand is at least $(6-5\beta)b/11$, and a block adds
at most $12lb$. Thus $S<1+\mu+12lb$, the number $n$ of windows
is at most $n_*$ and there are at most $B_*$ blocks. For the
mixed case use the strict bound on $S$ before the final block
and add at most $22l$ windows. Append a terminal residue of
width $b$. Section 2 applies since $(n_*+2)b\le W$.

Fix that residue and the first symbol of every block, losing
at most $(B_*+1)bm$ bits. In each block color alternately.
Within each order orient each new block to give the greater
gain to the side with lower accumulated gain. The imbalance
stays at most $ql\beta b$, the maximum gain on one side of a
block. On each side sort the windows of each order by decreasing
gain, batch them in groups of $q$, and form $q$ lists by rank
within the batches. The first and last list gains differ by
at most $\beta b$ by telescoping the spreads of the batches.

Let $n_q,D_q$ denote the number and total gain of windows
of order $q$. Keep a whole side and one list per order on the
other side, as well as all fixed observations. This keeps at
least $\rho_q n_q$ ordinary windows for each order. The gain
omitted is at most
$$
 \sum_q\omega_q D_q + c_l\beta b,\qquad
 c_l=\begin{cases}5l+1&\text{one order},\\19l/2+2&\text{two orders}.\end{cases}
$$
Indeed each order omits at most $1-1/q$ of the opposite
side's gain plus $\beta b$. Since $G(0)\le0$, the expression
in (6) is bounded by
$$
  1-S+c_l\beta b-b+(n_*+1)\epsilon<0,
$$
where $c_l\beta b+(n_*+1)\epsilon<\mu$ in every row.
At most one ordinary window lies between successive kept
sites even across a block boundary, by the fixed first
symbols. Thus $\beta b+\epsilon<b$ propagates the zero by
(7) through the last residue. Section 3 now bounds the
completion factor by
$\mathcal B=2^{(n_*+1)\epsilon m+o(m)}$.

Make each member an edge between its two side vectors.
The graph is simple by (6) and frozen counts. For $P_L$ of
Section 3 consider the distinct realized left shifts between
vertices sharing a neighbor. Each has zero opposite shift.
A choice of one list per order on the left therefore determines
the shift to factor $\mathcal B$, by comparing two witnessing
differences as above. For fixed shift $z$ the product of
$P_i(z_i)$ on that side bounds the number of vertex pairs.
Let $a$ be the product of the orders used, retaining empty
lists with their multiplicities. By Hölder over the $a$
choices $I$ of a union of one list per order,
$$
 \begin{aligned}
 P_L&\le\sum_z\prod_{i\text{ left}}P_i(z_i)
 \le\prod_I\left(\sum_z\prod_{i\in I}P_i(z_i)^{q_i}\right)^{1/a}\\
 &\le\prod_I\left(\mathcal B
               \prod_{i\in I}\sum_w P_i(w)^{q_i}\right)^{1/a}
 =\mathcal B\prod_{i\text{ left}}\|P_i\|_{q_i}.
 \end{aligned}
$$
Each index occurs $a/q_i$ times. Apply the right side bound
and the graph inequality, restore fixed bits and take logs
divided by $m$. By (3) and (4) the limiting result is
$$
 \begin{aligned}
 E_3&=(B_*+1)b+(n_*+1)\epsilon+n_*e_{\max}\epsilon,\\
 \alpha&\le\sum_q((f_q-e_q)n_q b-e_q D_q)+E_3\\
 &\le \gamma_{11}(1+\mu+12lb)+A n_{10}b-BD_{10}+E_3 ,
 \end{aligned}                                                   \tag{8}
$$
where $e_{\max}=e_{11}$ or $e_{10}$ respectively. In the last
step subtract $\gamma_{11}S$ and drop the nonpositive term
$-(e_{11}-\omega_{11}\gamma_{11})D_{11}$. The first two rows
have no order ten windows, giving respectively
$\alpha<0.915007$ and $\alpha<0.909205$. This contradicts
$\alpha\ge s$ in both rows.

## 5. Comparing two resolutions on the finite interval

Use the last two rows and put $k'=k_4$. In the second count
take $\delta=\eta$ with $\eta\ge\epsilon+\beta b$.
For $1/7\le c\le1.04/7$ take $12k'$ early ordinary windows of
size $c/k'$ and let $v$ be the next acceptable start. Set
$D=G(v)-G(0)$. From $v$ we will use twelve late ordinary
windows of common size $s'\in[c/2,c]$ and gain $L$ in total,
then a terminal residue of width $L+2/k'$. For every candidate
the total width is
$$
              12c-D+12s'-L+L+2/k'\le24c+2/k'.
$$
The same upper bound holds for prefixes even before $L$
is known. Since each late width is at least $ps'$, we have
$L\le12(1-p)s'\le6c$. Thus prescribed widths and sizes are
at most $6c+2/k'$. The test of Section 2 applies since
$30(1.04)/7+4/k'<5$.

Run Section 4 at this $v$. Every pair window lies in
$A(\eta)$ by the upper slope bound for $F$ and monotonicity
of $G$. In $[0,v]$ this set has length at most $12c-D$,
since the gaps of the early run miss it apart from endpoints.
As $nb\ge20(1+\mu)/11>12c-D$, the pair run reaches past $v$.
Only the last order ten block can extend past $v$ among
blocks of that order. Gaps carry no gain. Hence
$$
                 n_{10}b\le12c-D+20lb,\qquad D_{10}\ge D .
$$
This uses the two tolerances at their fixed values. With
$$
 I_0=\gamma_{11}(1+\mu+12lb)+20Alb+E_3,\qquad
 D_*'=\frac{I_0+12A(1.04)/7-s}{A+B}
$$
we obtain $\alpha\le I_0+12Ac-(A+B)D$ and $D\le D_*'$.
These estimates hold for every candidate on the common profile.

Set $\mathcal A=(12k'+13)\eta$, $\Theta=\mathcal A+7\eta$.
On a mesh of maximum spacing $\eta$ including both endpoints
take the first $c$ with $7c>1+D+\mathcal A$. The left endpoint
fails and the right one works by $D_*'+\Theta<0.04$.
Since $D$ is nondecreasing in $c$, failure at the preceding
point gives
$$
 \mathcal A<\theta_c=7c-1-D\le\Theta,\qquad
 D\le u=\frac{I_0+12A(1+\Theta)/7-s}{B-5A/7}<D_*'.              \tag{9}
$$
For the late windows choose the first mesh value of $s'$ with
$12s'-L\ge6c$, again including both endpoints at spacing at
most $\eta$. The upper endpoint works since $12p>6$. The lower
can work only at equality. Monotonicity of $L$ gives
$$
             e=12s'-L-6c,\qquad 0\le e\le12\eta .
$$
Every late width is at least $p/14$. Freeze boundary counts
and also fix the low $\lfloor2m/k'\rfloor$ bits at time
$\lfloor mv\rfloor$, costing at most $2m/k'+o(m)$ bits.

## 6. Counting with two matchings

Split some ordinary windows into main groups $\mathsf X,\mathsf Y$
and match on another ordinary group $\mathsf M$ plus an optional
residue $\mathsf R$, either empty or the terminal residue. Use
$\mathcal M,\mathcal R$ for their product alphabets, with a single
value when empty. In each use below the triple
$(\mathsf X,\mathsf R,\mathsf Y)$ determines the member. Partition
each main group into six inner bundles. Independently partition
their union into twelve outer bundles. We will verify these
three rules for realized shifts up to a completion factor
$\mathcal B=2^{\mathcal A m+o(m)}$.

1. With zero $\mathsf Y$ shift, one inner $\mathsf X$ bundle
   determines the shift on $(\mathsf X,\mathsf R)$.
2. With zero $(\mathsf X,\mathsf R)$ shift, one inner $\mathsf Y$
   bundle determines the shift on $\mathsf Y$.
3. With zero $(\mathsf M,\mathsf R)$ shift, one outer bundle
   determines the shifts on both main groups.

**Counting rule.** For $N$ retained members there are at least
$N^2/(|\mathcal M||\mathcal R|)$ ordered pairs matching on
$(\mathsf M,\mathsf R)$ by Cauchy-Schwarz. At a fixed partner
shift $z$ on the main groups, each first member determines its
partner by the triple property. Make that first member an edge
between $(\mathsf X,\mathsf R)$ and $\mathsf Y$. In the resulting
simple graph, two vertices sharing a neighbor on one side and
their partners give four corners with shifts $z_i,w_i$ at each
ordinary position on that side. Here $w$ is the shift between
vertices, realized with opposite shift zero. For fixed $w$ the
product of $Q_i(z_i,w_i)$ on the side bounds its vertex pair
count, times $|\mathcal R|$ for the initial residue on the left.

Sum over distinct $w$ and apply Hölder over the six inner
bundles. Each sixth power sum projects onto its bundle to
factor $\mathcal B$ by rules 1 and 2, then sums freely over
the bundle. By the graph inequality the edge bound is
$$
 |\mathcal R|^{1/2}\mathcal B
          \prod_{i\text{ main}}\left(\sum_w Q_i(z_i,w)^6\right)^{1/12}.
$$
Apply Hölder over the twelve outer bundles in summing over
distinct $z$, using rule 3 before enlarging each projected sum.
This bounds the total matched pair count by
$|\mathcal R|^{1/2}\mathcal B^2\prod_{i\text{ main}}\|Q_i\|_6^{1/2}$.
With $\log N/m\ge\alpha-2/k'+o(1)$ this gives
$$
 \alpha\le\frac2{k'}+\mathcal A+
 \frac{\log|\mathcal M|}{2m}+\frac{3\log|\mathcal R|}{4m}
       +\sum_{i\text{ main}}\frac{\log\|Q_i\|_6}{4m}+o(1).        \tag{10}
$$

**Costs.** With binary entropy $H_2$, put
$$
 \begin{aligned}
 h&=H_2(p),& J&=-\log(1-p),& P&=p/(4(1-p)\ln2),\\
 R&=\log6.37675795,& C&=R-4p\log1.52,\\
 \sigma&=3(h+C)/7,& \tau&=\sigma-R/4,&
 \chi&=(J-h)/2,\qquad \Delta=J/2-R/4 .
 \end{aligned}
$$
All are positive. From (3) and (4),
$$
       m^{-1}\log\|Q_i\|_6\le C(b_i+d_i)-R d_i+(R-C)\eta+o(1).
$$
For $a$ ordinary windows of total width $b'$ and gain $d$,
the normalized log of their product alphabet is at most
$$
 h(b'+d)-Jd-2P d^2/b'+(J-h+4P d/b')a\eta+o(1).                 \tag{11}
$$
Indeed multiply the parity word binomial bounds and enlarge to
the single binomial with summed lengths and counts. By (3)
the aggregate odd fraction is at least
$x_*-pa\eta/b'+o(1)$, $x_*=p(1+d/b')\in[p,1]$. On $[p,1]$
the entropy is bounded by its tangent at $p$ minus
$(x-p)^2/(2p(1-p)\ln 2)$ by the second derivative. Below $p$
use just the tangent. The resulting decreasing majorant has
slope of magnitude at most $(J-h+4P d/b')/p$ up to $x_*$,
using $pH_2'(p)=h-J$. This proves (11). The residue alone
costs at most $h(L+2/k')+(J-h)\eta+o(1)$ by the tangent.

### First matching

Use alternating early sides for $\mathsf X,\mathsf Y$, each
split into six bundles of $k'$ windows also used as the outer
bundles. Match on the twelve late windows with no residue.
For rules 1 and 2 the agreeing size is $7c$ and the last gain
level is at most $D$, so (6) is negative by (9). This also
proves the triple property for two members agreeing on both
sides. Each early width is at least $pc/k'$ and each gain at
most $(1-p)c/k'=\beta pc/k'$. At most one early window is
skipped between agreeing sites or before $v$. Since
$$
            \eta<(1-\beta)p/(7k'),\qquad pc/k'<2/k',
$$
(7) propagates zero to $v$ by the fixed low bits there.
Backward completion now includes the last early increment.

For rule 3 the agreeing size is $7c+L+e$, and the last gain
level is at most $D+L$, again giving (6). An early zero
reaches the first late site since $D_*'+\eta<p/14$. A late
zero suffices directly for backward completion of both early
sides. Thus the three rules hold, each using at most $12k'+13$
sites for completion.

Here the matched width and gain are $6c+e,L$, and the main
size and gain are $12c,D$. The principal terms in (10) are
$$
 \frac{6hc-(J-h)L}{2}-\frac{PL^2}{6c+e}+\frac{12cC-RD}{4}.
$$
Using (9) and $d/b'\le\beta$ in (11) gives
$$
 \begin{aligned}
 \alpha &\le \sigma+\tau D-\chi L-c_1L^2+E_5,\\
 c_1&=\frac{P}{6(1+u+\Theta)/7+12\eta},\\
 E_0&=2/k'+\mathcal A+\sigma\Theta,\\
 E_5&=E_0+6(J-h+4P\beta)\eta+6h\eta+3k'(R-C)\eta .
 \end{aligned}                                                   \tag{12}
$$
In particular $L\le L_*=(\sigma+\tau u+E_5-s)/\chi$.
In both rows $D_*'+L_*+\eta<p/14$.

### Second matching

Take $n'=\lfloor Lk'/(840c)\rfloor$, $r=840cn'/k'$ and
repartition the early windows as follows.

| Group | Early count | Early size | Late windows |
| --- | ---: | ---: | ---: |
| $\mathsf M$ | $6k'-60n'$ | $6c-r/14$ | none |
| $\mathsf X$ | $6k'-144n'$ | $6c-6r/35$ | none |
| $\mathsf Y$ | $24n'$ | $r/35$ | all twelve |
| Omitted | $180n'$ | $3r/14$ | none |

The counts sum to $12k'$ and $n'/k'\le L_*/120<1/24$.
Give $\mathsf M$ the largest early gains and omit the smallest.
By comparison to the mean, their respective totals satisfy
$$
 D_M\ge D/2-\frac r{14}\frac D{12c}\ge fD,\qquad
 D_o\le\frac{3r}{14}\frac D{12c},\qquad f=1/2-L_*/24 .
$$
Take $\mathsf R$ to be the terminal residue. Divide the early
part of each main side into twelve equal parts, possible since
$k'$ is even. Add one late observation to each part of
$\mathsf Y$, including when $n'=0$. Pair parts within each side
to get the six inner bundles. For the outer bundles pair parts
across the two sides bijectively.

The total ordinary sizes of $\mathsf M,\mathsf X,\mathsf Y$
are $a_1=6c-r/14$, $b_1=6c-6r/35$, $z_1=6c+L+e+r/35$.

- Rule 1 observes size $z_1+b_1/6=7c+L+e$ through gain level
  at most $D+L$. By (6) and (9) there is an actual zero.
  This proves the triple property too. An early zero reaches
  the first late site. Consecutive agreeing late sites propagate
  a late zero through the last one, since gaps carry no gain.
  Equation (7) then bounds the signed integer at the terminal
  residue by $2^{\eta m+o(m)}$, enough to complete there and
  backwards.
- Rules 2 and 3 observe respectively $b_1+z_1/6=7c+(L-r+e)/6$
  and $a_1+(b_1+z_1)/12=7c+(L-r+e)/12$ in ordinary size.
  Both also observe the residue of width $L+2/k'$ at gain
  level at most $D+L$. Since $r\le L$, (6) holds in both.
  If the zero is early, it reaches an observed late site since
  $D+L+\eta<p/14$. A late zero reaches the terminal residue
  since $L+\eta<L+2/k'$. A zero there gives backward completion
  including the last late increment.

Again at most $12k'+13$ sites suffice. The matched width
$a_1-D_M$ lies between
$$
       m_*=6/7-L_*/14-u>0.8,\qquad
       6(1+u+\Theta)/7-fu .
$$
For the upper bound use $7c=1+D+\theta_c$, $D_M\ge fD$
and $6/7>f$. Now the main size is $12c+L+e-r/7$ and main
gain $D+L-D_M-D_o$. In (10) the principal terms are
$$
 \frac{ha_1-JD_M}{2}-\frac{P D_M^2}{a_1-D_M}
   +\frac{3hL}4+
     \frac{C(12c+L+e-r/7)-R(D+L-D_M-D_o)}4 .
$$
Use
$$
 -\Delta D_M+RD_o/4\le-\Delta D/2+
          (\Delta/14+3R/56)rD/(12c).
$$
Here $r\le L$ and $D/(12c)\le7D_*'/12$. Replacing $r$ by
$L$ in the remaining linear terms costs
$(h+C)(L-r)/28\le30(h+C)(1.04)/(7k')$. The matched group has
at most $6k'$ ordinary sites and $d/b'\le u/m_*$ in (11).
The main groups have at most $6k'+12$ sites. Therefore
$$
 \begin{aligned}
 \alpha&\le\sigma+(\tau-\Delta/2)D+wL-c_2D^2+E_6,\\
 c_2&=\frac{Pf^2}{6(1+u+\Theta)/7-fu},\\
 w&=-h/28+3C/14+3h/4-R/4+
            (\Delta/14+3R/56)7D_*'/12,\\
 E_6&=E_0+3k'(J-h+4Pu/m_*)\eta+3h/(2k')+3(J-h)\eta/4\\
    &\qquad +(6k'+12)(R-C)\eta/4+3C\eta+30(h+C)(1.04)/(7k') .
 \end{aligned}                                                   \tag{13}
$$

## 7. Eliminating the late gain

Use $L^2\ge L/250-1/250000$ in (12) and set
$v_*=\chi+c_1/250$. Average (12) and (13) with positive
weights $w,v_*$ so that the linear terms in $L$ cancel.
Thus
$$
 \alpha\le\Phi(D)=\sigma+\tau D+
 \frac{w(E_5+c_1/250000)+v_*(E_6-\Delta D/2-c_2D^2)}{w+v_*}.
$$
The quadratic is concave with positive derivative at $u$.
The following bounds, rounded outwards, use the parameters
in Section 1 and (8)–(13).

| $s$ | $D_*'$ below | $u$ below | $L_*$ below | $\Phi'(u)$ above | $\Phi(u)$ below |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $0.90643$ | $0.031554$ | $0.031492$ | $0.001780$ | $0.2132$ | $0.906412842$ |
| $0.9063109$ | $0.032713$ | $0.032658$ | $0.002027$ | $0.2130$ | $0.906310164$ |

Consequently $\alpha\le\Phi(u)<s$ in both remaining rows,
contradicting the extraction. This proves $\alpha(K)<s$
for all four rows.

Finally [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index|L16028 (c)]] applies for every
$0<g<1-s$, since $(1-s-g)/K<1-\lambda/2$. In the last row
$1-s-0.093689=10^{-7}$. The deadline coefficient there is
$10^7K=10^{D_*}$.
