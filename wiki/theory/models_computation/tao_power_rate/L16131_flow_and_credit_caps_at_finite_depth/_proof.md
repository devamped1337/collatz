---
name: theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/_proof
desc: |
  Compare the paid flow to a conserved reference measure
  on whole levels. Use excursions at separated depths for
  a lower bound on losses. Prune the reference measure for
  the reverse bound. Pool the slopes and feasible endpoints
  to compute the exact finite optimum.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/_proof

We use the [[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/_index|tree, rewards, and bounds of the statement]].
Write $\log=\log_2$ and $T(2x)=x$, $T(2x+1)=3x+2$.
At gap $r$ the weight is
$y/x=(3+1/x)2^{-r}\le4\cdot2^{-r}$, so $K1\le4$.

## 1. Reference rate and credit

Here are the inputs from
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_proof|L16023, proof Section 1]].
Write $w(y)=1/y$, $P(wf)=wKf$. Then $P^j w$ tends on
each level in sum norm to $F$, with $PF=F$ and
$b=F(1)>0$. The cylinder masses $F(y)$ define a measure
$\nu$ on infinite rays with sites $Y_i$ at depth $i$.
It is supported on units, where $yF(y)\gg1$.
Put $H(y)=\alpha yF(y)$ and $\mu=\alpha\nu$. Thus
$KH=H$ and $\mu$ has mass $A$. For $j\ge i^{1/3}$,
$$
           \sum_{D_i}|P^jw-F|=o(1)\quad(i\to\infty).             \tag{6}
$$
Indeed for each such sequence the ratio on the ray tends
to one almost surely by (7) there. Integrate the bounded
negative part and use total masses $K^{i+j}1(1)\to b$.
This also gives uniformity by taking subsequences.

We need a one-sided estimate at **every** target and a
supply of near-optimal pairs. Let $\Lambda(x)$ be the site
of the first global minimum of $2^{l/16}T^l x$ over $l\ge0$.
A head $z$ satisfies $\Lambda(z)=z$. On the tree the
minimum occurs by the first visit to one, and is at an
odd site since a halving lowers the tilted value. Fix any
selection $s(z)\in[0,1]$ of unit heads on the tree. Put
$f(x)=c(x)s(\Lambda(x))$ on units and zero elsewhere.

At odd unit $v$, sum $(v/x)c(x)$ over odd starts strictly
arriving at $v$ with $i$ odd departures, meaning $T^l x=v$
and $T^j x>2^{(l-j)/16}v$ for $0\le j<l$. Include $l=0$.
The sum satisfies
$$
 S_v(i)=\alpha r(v)+O((1+i)^{-3}),\qquad r(v)\asymp1             \tag{7}
$$
uniformly, by
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020, ordinary strict rows at tilt $1/16$]].
Indeed $K1(x)$ equals $0,1,2$ on classes $0,1,2$ modulo
three up to $O(1/x)$, by summing the appropriate parity
of gaps with weights $3\cdot2^{-r}$ and absorbing the deleted
loop at one. For $i>0$ strictness gives $x>2^{i/16}v$.
The mean of the resulting table for $c$ is $\alpha$.
Use the three fixed classes in the strict estimate and
the bounded unrestricted row for small $i$.

Let $E_y$ consist of the unit descendants $v$ of $y$,
including $y$ if a unit, whose first tilted minimum
through the visit to $y$ occurs at $v$. Write $k_v$
for their depth relative to $y$. Cutting at the first
minimum through $y$ gives
$$
 K^j f(y)=\sum_{v\in E_y,\ k_v\le j}
                 (y/v)s(\Lambda(v)) S_v(j-k_v).
$$
Every such strict prefix fits the suffix, and the eventual
head stays $\Lambda(v)$. No earlier visit to $y>1$ is
possible by nonperiodicity. At $y=1$ an earlier visit
in the strict prefix contradicts strictness. A nonunit
start at the cut has zero contribution, since it admits
no odd predecessors and its reward vanishes.

For full selection $K^j c\ll H$ since $c\ll H$.
Fatou and (7) give $\sum_{E_y}y/v<\infty$. Dominated
convergence in the last sum and then in each row gives
$$
 H_s(y)=\lim_j K^j f(y)=\sum_{v\in E_y}d_v(y),\quad
 d_v(y)=\alpha(y/v)s(\Lambda(v))r(v),\quad KH_s=H_s .
$$
For full selection the sum at one is $A$ by the head
normalization in L16020 for heads reaching one. In fact
$H_s=H$ for full selection. To see this, $K^j1(y)$ has
limit $yF(y)$ and the same cut with reward one has
limit $\sum_{v\in E_y}(y/v)r(v)$. Nonunit cuts here
contribute only at $k_v=j$, with weight $y/v$. To justify
discarding them, sum instead over **all** qualifying cuts.
For fixed $y$ their reciprocal sum is finite. In octave
$2^m\le v<2^{m+1}$ the path to $y$ takes at least
$l=\lfloor m/2\rfloor$ shortcut steps for large $m$.
The weak minimum test and
$T^l v\le3^{J_l}(2^{-l}v+1)$ give
$J_l\log 3\ge15l/16-1$. Here $J_l$ counts odd departures
and the upper bound follows by summing the odd additions.
This forces more than $11l/20$ ones for large $l$.
Parity lifting gives one word per residue modulo $2^l$,
since adding $2^j$ preserves $j$ bits and flips the next
by the odd multiplier. A fair binomial tail now gives a
summable octave estimate. This proves the limit and
identifies the full selection.

Summing (7) with the delays gives, for an absolute $M$,
$$
 nH_s(y)-\sum_{j<n}K^jf(y)=
 \sum_{v\in E_y}d_v(y)\min(k_v,n)+e_n(y),\qquad
 |e_n(y)|\le M H_s(y).                                          \tag{8}
$$
The error converges by absolute summability in (7) and
domination by the series for $H_s$. Add $M H_s$ to the
left and take its nonnegative extended limit $q_s$.
By Fatou and $KH_s=H_s$,
$$
 H_s+Kq_s\le f+q_s,\qquad
 q_s(y)\le 2M H_s(y)+\sum_{E_y} k_v d_v(y).                    \tag{9}
$$
A finite value at one implies finiteness everywhere by
the inequality. In particular, keeping all heads of depth
at most $r$ and no others gives $q_s(1)\ll1+r$ and
$H_s(1)\to A$ as $r\to\infty$.

## 2. Excess over the reference measure

Any pair in (1) supplies a flow of mass $t$ through depth
$n$ with site masses $m(y)\le h(y)/y$. Split the assigned
mass in proportion to the available child masses, using
zero if their sum is zero. Write $\mu[y]=H(y)/y$.

For full selection in (8) the partial reward sum through
$l$ levels is at most $(l+M)H$. Telescoping the credit
inequality and using $Kh\ge h$ gives at depth $i<n$
$$
 (n-i)(h-H)\le g+M H,\qquad
 K^i g(1)\le g(1)+i(A-t)+M A.
$$
Consequently
$$
 \sum_{D_i}(m(y)-\mu[y])_+
 \le\frac{g(1)+i(A-t)+2M A}{n-i}.                              \tag{10}
$$
On any cut obtained by stopping through depth $i$ this
excess can only decrease by projection. The opposite
excess equals it plus $A-t$. Thus a loss on a set of
paths cannot be made up freely by sending extra mass
elsewhere. In particular if $g(1)=o(n)$ and $t\to A$,
the entire flow through any fixed fraction of the horizon
less than one agrees in sum norm there with the reference
law, in the limit.

## 3. High sites and large values of the rate

We detail the moving-level inputs to keep the uniformities
explicit. Call $y\in D_i$ high if $y\ge2^{i/1000}$.
For independent positive gaps of probabilities $2^{-r}$
let $R_l$ be the function of the first $l$ trits obtained
by summing $3^l2^{-\sum r}$ over all admitted inverse
lists at the given residue. The $R_l$ converge in first
mean for ternary Haar probability and have upper tails
$O(u^{-2})$ for $u\ge1$ by
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]].

Use [[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|L16106, proof Section 4, (9)–(11)]]
with some sufficiently small absolute $\eta>0$.
For even $i$, let $E$ be any event through depth $i/2$,
identified with the corresponding subset at level $i$.
Prescribing one class modulo $3^l$, $l\le\eta i$, in the
sum of $1/y$ over high $y\in D_i\cap E$ gives
$$
 3^{-l}\left(\sum_{D_i\cap E,\ {\rm high}}1/y+O(i^{-8})\right).
                                                                    \tag{11}
$$
This is the separated-level case of the class estimate there.
The sum in parentheses before the error is $\nu(E)+o(1)$
uniformly, by (6) at depth $i/2$ and the negligible low
reciprocal mass in Section 4 there. Without $E$ the bound
$\sum_{\rm high} f(y)/y\ll\int f$ holds at all levels for
any nonnegative function of these trits. With
$l=\lfloor\eta i\rfloor$, almost every ray is eventually
high and satisfies $H(Y_i)\le2R_l(Y_i)$ by the ratio
comparison there. The same proof gives
$$
 \sum_{D_i}\left|K^k1(y)/y-F(y)\right|=o(1)
                     \qquad (i,k\to\infty).                      \tag{12}
$$
Indeed (6) suffices for $k\ge i^{1/3}$. For smaller $k$,
on high sites $K^k1=(1+O(k2^k2^{-i/1000}))R_k$ since
each inverse site is at least $y/2^k$ and each factor
differs by $1+1/(3x)$ from its slope. The bound on high
sums transfers $\int|R_k-R_l|=o(1)$ there. Compare with
$F$ by (6) for $l$, then use total masses and the
negligible low mass of $F$.

For the caps in (2) it follows that
$$
 \limsup_n\mu\{\exists i\in\{1,\ldots,n\}:H(Y_i)>u_{n,i}\}
                      \ll\limsup_n D_n'.                        \tag{13}
$$
Outside a set of arbitrarily small mass, the high-site
and ratio tests hold after a common depth. At each such
level the mass on a violation is bounded by an absolute
constant times $\int_{R_l>u_{n,i}/2}R_l\ll1/u_{n,i}$.
The finitely many earlier levels cost $o(1)$ by divergence
of the smallest cap. Send the discarded mass to zero.

For the converse we need peaks on a positive mass of
**distinct** paths. In $l$ independent gaps let
$Z_j=\log 3-r_j$. For $u\ge2$ a contiguous sum reaches
$\log u$ with probability at least
$$
                 1-e^{-c_1 l/u}-O(e^{-c_1 l})                    \tag{14}
$$
for an absolute $c_1>0$. Renew at each first fall of at
least one from the preceding renewal value. The waiting
time has an exponential tail by the negative drift, since
$\mathbb E2^{sZ_j}<1$ for small $s>0$. In each trial the
martingale of the exponentiated sum in base two starts
at one and stops at the fall or the upper crossing. Its
stopped value is at most $1/2$ on a fall, at most $3u/2$
otherwise, and is bounded through the stop. The upper
exit probability is thus at least $1/(3u)$. The first
$\lfloor c_2 l\rfloor$ independent trials finish by $l$
except with exponentially small probability by the
exponential moment of the duration and small fixed $c_2$.
This proves (14) without conditioning on the finishing time.

Transfer this to gaps $i+1$ through $i+l$ under $\mu$,
with $i$ a large power of four and $l=\lfloor\eta i/2\rfloor$.
For **any** event of these gaps of independent probability
$p$, its intersection with the earlier $E$ of (11) has
mass at least
$$
                      c_3 p\,(\mu(E)-\epsilon_i)                  \tag{15}
$$
for absolute $0<c_3<1$ and $\epsilon_i\to0$ independent
of both events. In fact from a high $y$ retain lists
ending at a unit $x$. The end mass is at least
$c_4/x\ge c_4\,3^l2^{-\sum r}/y$ since $H\gg1$ on units.
Each list admits one class modulo $3^l$ and the unit
condition retains two of its three lifts by the affine
formula. The root loop cannot occur from a high site.
Apply (11) with $l+1$ and sum the list weights to obtain
(15). The error is proportional to $p$, essential for
rare hits. All lower bounds on $H$ are uniform since
$\alpha\ge2/3$.

Along each ray $H(Y_j)\ge(Y_j/Y_k)H(Y_k)$ for $j<k$,
and $Y_j/Y_k$ is at least the product of the intervening
slopes. Hence a success in (14) with $u=C_0 L u_{n,2i}$
forces $H(Y_j)\ge L u_{n,j}$ somewhere in the block,
for large absolute $C_0$ and $L>1$. Fix $0<\delta<1$
and use powers of four $i\ge i_0$ with $2i\le\delta n$.
Previous block failures are determined through $i/2$.
By (15), if their mass is $v$, the new failure mass
is at most $(1-c_3p)v+c_3p\epsilon_i$. Iterating gives
at most
$$
          \sup_{i\ge i_0}\epsilon_i+A\exp(-c_3\sum_i p_i).
$$
One may take $p_i$ from (14), bounded below by
$c_5\min(1,i/(L u_{n,2i}))-O(e^{-c_5 i})$.
The sum of $i/u_{n,2i}$ is at least one sixth of
$\sum_{2i_0\le j\le\delta n}1/u_{n,j}$ by grouping
$2i\le j<8i$. The latter sum is at least
$\lfloor\delta n\rfloor D_n'/n-O(i_0/u_{n,1})$.
For finite $D$, truncating individual terms at one
keeps at least the lesser of one and the untruncated
sum. For $D=\infty$ the truncated sum also diverges.
Indeed $i/u_{n,2i}$ increases by at most a factor four
at the next index and the initial term tends to zero.
An unbounded maximum would require arbitrarily many
terms above one on the way up. If the maximum is
bounded, divergence persists under truncation.

Taking $n\to\infty$ then $i_0\to\infty$ proves that the
lower limiting hit mass is $\gg\min(1,\delta D/L)$,
and equals $A$ for $D=\infty$. Stop at the first hit
or depth $\lfloor\delta n\rfloor$. On hits $m$ is at
most $1/L$ of $\mu$. Thus (10) bounds the hit mass
times $1-1/L$ above by
$(A-t)/(1-\delta)+o(1)$, using $t\le A+o(1)$ from
the root budget. Taking $\delta=1/2,L=2$ proves the
upper bound of (2). At infinite $D$ send $L\to\infty$
and $\delta\downarrow0$ for the zero limit.

## 4. Arithmetic construction for moving bounds

First use the full tree in (3). For $l\to\infty$ with
$l=o(n)$ and $4^l\le u_{n,1}$ there is no clipping
in the last $l$ steps. At depth $n-l$ replacing
$\alpha K^l1$ by $H$ costs $o(1)$ in reciprocal sum
norm by (12), and hence at the root since clipping is
1-Lipschitz and the product of edge weights to $y$ is
$1/y$. With $H$ there, the recursion dominates the
conserved measure obtained from $\mu$ by deleting
every path violating a cap. This and (13) give the
claimed lower rate, using also $t\ge0$.

To bound the credit use the selection of (9) with
$r=\lfloor\sqrt{\ln n}\rfloor$. The positive part in
(3) and the supersolution (9) give
$$
 g(1)\le q_s(1)+\sum_{i<n}\sum_{D_i}
              (\alpha K^{n-i}1-H_s)_+/y=o(n).
$$
Indeed $h\le\alpha K^{n-i}1$. Replacing $H_s$ by $H$
costs at most $n(A-H_s(1))=o(n)$ by conservation.
The other level errors tend to zero when both indices
diverge by (12) and are uniformly bounded by the bounded
total masses. This proves the estimate.

Dropping gaps above $10n$ loses operator norm at most
$4\cdot2^{-10n}$. The root rate changes by at most
$n4^n2^{-10n}$ by iteration. The rates decrease, and
only the reduced reward can increase the required credit,
by at most $4\cdot2^{-10n}\sum_{i<n}4^i$ at the root.
Extending by zero respects (1), since the discarded
subtrees carry zero and the full reward is larger.

## 5. A bound independent of the initial choice

Suppose $g\le G$. Set $e=(h-H)_+$. Then $e\le Ke$ and
through depth $\lfloor n/2\rfloor$ we have
$$
                       e\ll(1+G)/n .
$$
Indeed where $h>H$, $H<h\le G+4$, so use the pointwise
bound before (10). We claim, with $k=\lfloor n/16\rfloor$,
$$
               \sum_{D_k} e(y)/y\ll(1+G)/n^2.                   \tag{16}
$$

Scale $e$ by a constant times $n/(1+G)$ to be at most
one on this half. From each level-$k$ vertex transport
its scaled excess divided by the vertex to level
$\lfloor n/2\rfloor$ by successive splitting. This
forest has capacities $1/y$ throughout. At level
$i=\lfloor n/4\rfloor$ the total mass on high sites
is $O(1/n)$ by
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_proof|L16106, proof (12)]].
Indeed for horizon $\lfloor n/2\rfloor$ and no extra
terminal cap it bounds the sum over all high sites
of the subtree capacities with caps $n/y$ by $O(1)$.

For low sites at $i$ follow the path toward level $k$.
At a site $x$ take $l=\lfloor(\log x)/4\rfloor$ shortcut
steps and strip remaining twos. If $l$ is bounded by a
large absolute constant or $J_l>11l/20$, call the site
bad and take just one odd step instead. The reciprocal
sum of **all** bad sites is finite by parity lifting and
the binomial tail on each octave. A good block lowers
the binary logarithm by at least $l/10$ by the affine
bound in Section 1, and uses at most $l$ odd steps.
Each bad step increases it by at most one. Stop before
a block would pass level $k$. If there were $v$ bad
steps, all completed good blocks together use at most
$10(i/1000+v)$ odd steps. The unfinished block can
omit at most $1+i/1000+v$ since this bounds one plus
the log height reached. Thus $i-k\le11i/1000+12v+1$,
so $v\gg n$. Integrating the bad-site count under the
forest flow costs at most the finite reciprocal sum.
This bounds the low mass by $O(1/n)$ as well and
proves (16). In particular on stops through depth $k$
the excess of $m$ over $\mu$ is $O((1+G)/n^2)$.

At any depth through $k$, telescope for
$l=\lfloor(\log n)/4\rfloor$ further steps to obtain
$l h\le G+O(4^l)$. Hence $h\le C_6 n W$ there with
$W=\max(1,G/(n\ln n))$. With $h\le Bn$ and
$G=D n\ln n$ for fixed finite $D\ge1$, one may instead
use $W=\min(B,D)$. For $G\le n^2$ use just the largest
power of four $i$ with $2i\le k$ in (14)–(15), with no
earlier restriction and threshold a sufficiently large
constant times $nW$. The hit mass where $H>2C_6 nW$
is $\gg1/W$, uniformly since $1\le W\le n$ and
$i\asymp n$. At the first such hit the opposite excess
is at least half the hit mass. This gives (5) by (16)
and the upper bound in (4) for finite $D$. For $G>n^2$
use (16) alone and increase $C$. For infinite $D$
in (4) use (2) if $B$ is finite and the root budget
otherwise.

## 6. Pruning for both caps

Retain the selection from Section 4. Start with
$h=H_s,g=q_s$ restricted through depth $n$. At sites where
either $H_s>Ln$ or $q_s>C_7 H_s\ln n$ discard the whole
subtree, for a fixed $L>0$ and a sufficiently large
absolute $C_7$. Zero the credit in discarded subtrees
and replace $h(y)/y$ throughout by the surviving mass
of the conserved flow. Conservation persists, and on
retained sites both terms on the left of the budget
can only decrease.

The first deletion costs $O(1/L)+o(1)$ by (13) since
$H_s\le H$ and the root rate is bounded. To bound the
second use (9). For $R_0=\lceil C_8\ln n\rceil$, terms
with $k_v\le R_0$ in (9) cost at most $R_0 H_s$.
Take $C_7$ large compared with $C_8,M$. Then the total
deleted mass is bounded by the sum over all such sites
of $\sum_{k_v>R_0}k_v d_v(y)/y$ for large $n$.

Fix $k_v=j>R_0$. Each $v$ gives at most one $y$, and
has depth at most $n+j$. Its head is selected and
$j>r$, so $v$ is not itself a head. Its first global
minimum is strictly after the visit to $y$, with
tilted value below $v$, whence $\log v>j/16$.
In octave $m$ the weak minimum test through
$l=\min(m,j)\ge j/16-1$ costs $O(e^{-c_9 j})$ in
reciprocal mass as in Section 1. Beyond $m>4(n+j)$
use also $J_m\le n+j$ since a first visit to one cannot
occur before $m$, giving $O(e^{-c_9 m})$ there.
Thus the cost is
$$
          \ll\sum_{j>R_0} j(1+n+j)e^{-c_9 j}=o(1)
$$
for large $C_8$. On retained sites the **original**
$H_s$ is at most $Ln$, so the unchanged credit is at
most $C_7 Ln\ln n$. Choose $L=W/\max(1,C_7)$ and
use a slowly increasing sequence by diagonalization
for infinite $W$. This proves the lower bound of (4).

In particular, choosing a sufficiently large fixed $W$
and dividing this flow by $Wn$ gives a harmonic rate
$h_0\le1$ through depth $n$ with $h_0(1)\gg1/n$.
With credit limit $dn^2/2$ the same construction with
slowly growing $W$ gives root rate tending to $A$.
Add $h'=(dn/2)h_0$ and $g'=(n-i)h'$ on $D_i$. Since
$h'+Kg'=g'$ this uses no extra reward. It respects the
remaining half of the credit limit and adds $\gg d$ at
one. This and (5) prove the fixed-excess bounds.
The convergence at $G=n\lceil\sqrt n\rceil$ follows
from (4) with arbitrarily large fixed $D$ and (5).

## 7. The feasible endpoint

At a unit with $r$ levels remaining the least necessary
credit for rate $t$ is
$$
       \sum_{i<r}(t-u_i)_+ \quad(0\le t\le u_r),
       \qquad 0\le u_0\le\cdots\le u_r ,
$$
with infeasibility above $u_r$. At $r=1$ use
$(u_0,u_1)=(c,c+G)$ since the final level can supply
any rate for zero credit. Each unit has a unit child
even with gaps through six. The three choices of the
right parity give all three possible lifted trits modulo
nine, so at least two give units before deleting the loop.

For $r\ge2$ pool the child lists coordinatewise with
weights $y/x$ over unit children to get $b_0,\ldots,b_{r-1}$.
Other children must carry zero rate and can take zero
credit. Supplying $t\le b_{r-1}$ costs at least
$\sum_{i<r-1}(t-b_i)_+$ in weighted child credit, by
summing each positive part separately. Equality follows
by interpolating between successive child knots with
the same fraction in every list, using zero as an
extra starting point. At a repeated pooled knot take
the corresponding child knots. All rates are bounded by
$G+4$ at internal sites, so these sums converge.

For $v\ge0$ put
$$
 p(v)=\min_{0\le j\le r-1}
                      \frac{v+\sum_{i<j} b_i}{j+1}.
$$
This is the largest $t$ satisfying
$t+\sum_{i<r-1}(t-b_i)_+\le v$ by taking the maximum
over all initial sums. The new list has
$$
 \begin{aligned}
 u_r&=\min(b_{r-1},p(c+G)),\qquad u_0=\min(u_r,p(c)),\\
 u_{i+1}&=\min(u_r,\max(u_0,b_i))\qquad(0\le i<r-1).
 \end{aligned}
$$
Indeed the necessary credit is the positive part of
$t$ plus the pooled cost minus $c$, with that whole
difference inside the positive part. It vanishes up to
$u_0$, then away from knots has slope one plus the
number of pooled breakpoints below the argument.
This proves the recursion and the root endpoint
$T_n(G)$.

Dropping all gaps above $R$ including in $c$ omits weight
at most $6\cdot2^{-R}$ per row. If the previous maximal
knot error is $d$, each new error is at most
$6d+6(G+7)2^{-R}$ by the displayed averages, minima, and
maxima. Iteration proves the asserted bound.
