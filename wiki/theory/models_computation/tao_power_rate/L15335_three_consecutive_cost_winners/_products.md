---
name: theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_products
desc: |
  The reciprocal sum over permanent middles and the full product
  over their components have decreasing rational upper bounds.
  Intervals from just the passing middles suffice for the product.
tags: []
sources: []
created: 2026-12-26T05:52:34Z
updated: 2026-12-26T05:52:34Z
---

# theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_products

***

Use the [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|two tests for middle values]]
and the levels, marks, and labels in their [proof](_proof.md).
Take $U_d=C_d$ for every $d$, or $U_d=E_d$ for every $d$.
Let $\mathcal C$ consist of all components missing one in the
first case, just the escaping components in the second. Put
$$
 \lambda=49/50,\qquad A_d=U_d\cap[1,2^d),\qquad
 A=\bigcap_{d\ge2}U_d .
$$
Thus $A$ consists of the permanent middles in $\mathcal C$.
For a unit $x$ put
$$
 P_i(x)=\prod_{0\le t<i}\left(1+\frac1{3S^t x}\right)
       =\frac{2^{H_i(x)}S^i x}{3^i x}.
$$
For each $C\in\mathcal C$ define
$$
 R_C=
 \begin{cases}
  2^s/3^r & \text{on a cycle of least odd period }r
                    \text{ and duration }s,\\
  \sup_{x\in C,\ (x,6)=1}\lim_{i\to\infty}P_i(x)
                    & \text{on escape}.
 \end{cases}
$$
These are the component factors in
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|the meeting product of L13827]].
The factor $4/3$ at one is omitted throughout.

Both limits below are finite. The approximations on the left
are rational and decreasing for $d\ge2$.
$$
 \begin{aligned}
 \sum_{q\in A_d}\frac1q+\frac{2\lambda^d}{1-\lambda}
     &\longrightarrow \sum_{q\in A}\frac1q,\\
 \frac{J_d}{(1-\lambda^d)^{2700}}
     &\longrightarrow\prod_{C\in\mathcal C}R_C.
 \end{aligned}                                                 \tag{1}
$$
To form $J_d$ we use only the passing middles and their paths,
retaining earlier paths as described below. No rate of
disappearance of a fixed middle is implied.

## The reciprocal sum

For $0\le m\le d-1$ take the units $x$ in $[2^m,2^{m+1})$
winning through odd depth $d-1$. Then $T^m$ is injective on
these units. Indeed, continue two coincident images to the
next odd site $v$, allowing zero further steps. The total
shortcut durations $h$ agree, and the respective odd counts
$a,b$ are at most $m$. Both starts win at $v$ at their
respective depths, since a strict loss persists. Equal counts
give equal starts. If $a>b$, prepending unit parents strictly
improves the optimal reward with each increase of depth, so
$$
 \frac{2^h v}{3^a x}>\frac{2^h v}{3^b x'}.
$$
This gives $x'>3^{a-b}x$, impossible in the shell. Interchanging
the starts covers $a<b$.

Write $N$ for the number of these units. The parity words of
length $m$ are distinct since each fixes a class modulo $2^m$.
With $s$ odd steps the affine formula in the proof gives
$T^m x<3\cdot3^s$. Summing square roots of the distinct images,
$$
 \frac23 N^{3/2}\le\sqrt3(1+\sqrt3)^m.
$$
Hence $N\le 2\cdot2^m\lambda^m$, since
$(3\sqrt3/2)^{2/3}<2$ and $(1+\sqrt3)^2<8\lambda^3$.
The reciprocal sum in the shell is at most $2\lambda^m$.
This applies to $A_d$ and, with arbitrary $m$, to $A$.

The new values in $A_{d+1}\setminus A_d$ all belong to shell
$m=d$ by nesting of $U_d$. Their reciprocal sum costs at most
$2\lambda^d$, exactly the drop of the added term in (1).
Membership stabilizes on every fixed shell. The uniform
summable bound proves the first limit.

## An interval for each permanent middle

Write $h(x)$ for the shortcut label of a unit $x$ on level $j$,
so $h(x)=t_{j+a}-H_a(x)$ when $S^a x=r_{j+a}$. Put
$$
 Q(x)=2^{h(x)}x/3^j,\qquad
 B_j=Q(w_j)=2^{k_j}w_j/3^j .
$$
Keep all lifts of the level in a cyclic component. We have
$Q(S^i x)=Q(x)P_i(x)$. The permanent winner $w_j$ minimizes
$Q$ at its level by comparing at an equal-depth meeting.
The adjacent comparison (1) of the proof gives
$$
        0<B_{j+1}-B_j\le 2^{k_j}/3^{j+1}.                    \tag{2}
$$

On a cycle $B_{j+r}=R_C B_j$. On escape every unit path has
the same limiting phase $L$ by meeting and the uniform
reciprocal bound for distinct departures in the proof.
In fact $B_j\to L$ as $j\to+\infty$. All paths from those
levels avoid any prescribed finite set eventually, since
each site has only one level. Thus $L/B_j$ tends to one by
the same bound. Also $\inf_j B_j>0$ since the whole reward
of a distinct path is uniformly bounded. Taking the supremum
over units gives $R_C=L/\inf_j B_j$.

For a mark $j$ with $q=w_j$ take the interval
$$
              [\ln B_j,\ln B_t),
$$
where $t>j$ is the next mark. If there is no next mark, use
$t=+\infty$ and $B_t=L$. On escape marks are unbounded below
by the backward count, so these intervals cover the open
interval from $\ln\inf_j B_j$ to $\ln L$ disjointly. On a
cycle use one lap and reduce modulo $\ln R_C$. Again the
intervals partition a length $\ln R_C$. In both cases each
permanent middle occurs just once.

Define the rational bound
$$
 c_d(q)=\min\left\{1+\frac{27}q,\quad
          \min_{1\le i\le d}\left(P_i(q)+\frac{28\lambda^i}q\right)
           \right\}.                                          \tag{3}
$$
We claim $B_t/B_j\le c_d(q)$. For $u\ge0$ put
$b_u=2^{k_{j+u}-k_j}/3^u$. If $u\le t-j$ there is at most one mark in
$[j,j+u)$, and the arrival at $j$ is even. The label bound
(4) of the proof and integrality give
$$
 b_u\le\frac{2^{\lfloor(3u+5)/2\rfloor}}{3^u}
 =\begin{cases}
  4(8/9)^m & u=2m,\\
  (16/3)(8/9)^m & u=2m+1 .
 \end{cases}
$$
By (2), $(B_{j+u+1}-B_{j+u})/B_j\le b_u/(3q)$.
Summing the displayed majorant divided by three from $u=i$
to infinity gives $28(8/9)^m$ at $i=2m$ and
$(80/3)(8/9)^m$ at $i=2m+1$. Both are at most $28\lambda^i$.
At zero replace the first bound $4$ by $b_0=1$ to save one
in the sum. Thus $B_t/B_j\le1+27/q$. For $i<t-j$ use also
$B_{j+i}/B_j\le P_i(q)$ and bound the remainder by
$28\lambda^i/q$. For $i\ge t-j$ monotonicity already gives
$B_t/B_j\le P_i(q)$. This proves (3).

## Comparison with the sum of reciprocals

For $a=2,3,4$ put $c_a^*=7,19,27$, respectively. For each
component the preceding calculation gives the sharper bounds
$$
 \begin{aligned}
 \sum_{q\in A\cap C}\ln(1+1/(3q))
 &\le\ln R_C
 \le\sum_{q\in A\cap C}\ln\frac{q+c^*_{g(q)}}{q+5}\\
 &\le\sum_{q\in A\cap C}\frac{c^*_{g(q)}-5}{q+5}
 \le22\sum_{q\in A\cap C}\frac1{q+5}.
 \end{aligned}                                                 \tag{4}
$$
The lower estimate uses the first increment at each mark,
which is direct. For the upper estimate, keep the actual
first label gain $a=g(q)$ and the arrival potential
$\delta_{j+1}$ of the proof. Up to the next mark the label
gain after $u\ge1$ steps is at most
$a+\delta_{j+1}+3(u-1)/2$. This includes the step count
$u=t-j$ if $t$ is finite. Taking integer parts gives the
following majorants $v_u$ for $b_u$, with $v_0=1$.
$$
 \begin{array}{c|cc|c}
 a & v_{2m}/(8/9)^m\ (m\ge1) & v_{2m+1}/(8/9)^m\ (m\ge0)
   & \sum_{u\ge0}v_u/3\\ \hline
 2 & 1 & 4/3 & 7\\
 3 & 4 & 8/3 & 19\\
 4 & 4 & 16/3 & 27
 \end{array}
$$
For $n\ge1$, the sum $\sum_{u\ge n}v_u/3$ in the first and
third rows is $7v_n$ at even $n$ and $5v_n$ at odd $n$.
The second row interchanges the two coefficients.
If $n=t-j$ is finite, the unused tail is therefore at least
$5b_n$, where $b_n/q=B_t/(B_j w_t)$. Applying (2) through
$u=n-1$ gives
$$
           \frac{B_t}{B_j}\left(1+\frac5{w_t}\right)
                   \le 1+\frac{c_a^*}{q}.
$$
At a final mark on escape omit the factor in parentheses.
Sum logarithms over the marks. Every mark is the next mark
of exactly one earlier mark, using cyclic order on a lap.
All terms are summable by the reciprocal bound and (3).
This proves (4), including finiteness after summing over $C$.

## Forming the finite product

Start with an empty directed graph for the chosen family.
Keep this same graph over all stages. At stage $d$
insert the paths $q,Sq,\ldots,S^d q$ for $q\in A_d$, with
edges given by $S$. Retain all vertices and edges from every
earlier stage, including paths from discarded middles.
A vertex has an outgoing edge only when that step has been
inserted. Identical sites and repeated edges count just once.
Only current middles contribute intervals. In particular, if
a middle leaves the test, delete its interval but keep every
connection witnessed on its path.

Each weakly connected part of this finite graph has one sink
or one directed cycle since the outdegree is at most one.
Ignore parts containing one, and for $E_d$ ignore every
part with a visible cycle. This omits their intervals only.
In each remaining part choose $y$ to be its sink, or any
one site of its directed cycle. For each
current $q$ there let $n_q$ be the first index with $S^{n_q}q=y$.
Place the interval
$$
 \left[-\ln P_{n_q}(q),\ -\ln P_{n_q}(q)+\ln c_d(q)\right).     \tag{5}
$$
With a visible cycle project onto the circle of circumference
$\ln(2^s/3^r)$ for that cycle. Let $\ln J_d$ be the sum over
parts of the lengths of the unions, each taken in its own
line or circle. An empty sum gives $J_d=1$.

This procedure computes $J_d$ by rational arithmetic. Exponentiate
the endpoints, reducing into $[1,2^s/3^r)$ by powers of $2^s/3^r$
on a circle. A width of at least one period covers the whole
circle. Otherwise split at a wrap if needed. Merge overlapping
intervals in increasing order and multiply right endpoints
divided by left endpoints for the resulting pieces.

## Monotonicity and the limit

Within an old part all surviving left endpoints translate
together when the sink advances, by the negative log reward
of the common extension. If the enlarged part has a cycle,
the same statement holds modulo its period, since extra laps
have exactly that log reward. Changing the chosen cycle site
is just a rotation. Neither translation, projection, nor
merging parts increases the total length. The graph retains
all earlier paths so no old part can split. A part containing
one still contains one after any merger, and a visible cycle
remains visible. Hence ignored parts stay ignored. The widths
of surviving middles cannot increase by (3). Thus
$$
 \ln J_{d+1}-\ln J_d\le
       27\sum_{q\in A_{d+1}\setminus A_d}1/q\le54\lambda^d .
$$
The log of $(1-\lambda^d)^{-2700}$ drops by at least
$2700(\lambda^d-\lambda^{d+1})=54\lambda^d$, by integrating
$1/(1-u)\ge1$. This proves monotonicity.

For a genuine middle $q$ the left endpoint in (5) equals
$\ln B_j-\ln Q(y)$ with lifts chosen along its route to $y$.
On escape this is a translation within the component. On a
cycle the same identity holds modulo its period, even before
the cycle is visible. Consequently any finite selection of
permanent middles contributes at least the sum of its true
interval lengths once all are scanned. Indeed, within each
part their true intervals are disjoint after translation
or projection, and (3) covers them. An unseen cycle can only
reduce length upon projection. No such part is ignored.
Exhausting the permanent middles proves the lower bound
$\liminf_d\ln J_d\ge\sum_C\ln R_C$.

For the reverse bound fix a shell cutoff $M$. Eventually
the current middles below $2^M$ are exactly the permanent ones
there. Those of the same component are then connected in the
graph, since their paths meet at finite dates. Each cyclic
component represented there eventually displays its cycle,
bounding the union length by $\ln R_C$. On escape, translate
the intervals back by $\ln Q(y)$. Each starts at $\ln B_j$
and has limiting right endpoint at most $\ln L$, since
$c_d(q)\le P_d(q)+28\lambda^d/q$ and $P_d(q)\to L/B_j$.
There are finitely many such middles below the cutoff, so the
limsup of their union length in each component is at most
$\ln R_C$. All remaining intervals together have length at
most $54\lambda^M/(1-\lambda)$ by the shell estimate. Let
$M$ increase and use $(1-\lambda^d)^{-2700}\to1$. This proves
the product limit in (1).

## Comparisons already in the graph

One may reduce $J_d$ further using only the retained edges.
For a current middle $q$ set $r_q=1+1/(3q)$. At every stored
meeting $S^a q=S^b x$ with a stored vertex $x$, a permanent
middle must satisfy
$$
 \begin{aligned}
  P_a(q)&>P_b(x) &&(a=b,\ x\ne q),\\
  P_a(q)&\ge r_q P_b(x) &&(a>b).
 \end{aligned}                                                \tag{6}
$$
In the second line equality requires $a=b+1$ and $x=Sq$.
The first line uses uniqueness. In the second remove the
departure from $q$. The site $Sq$ must win at depth $a-1$.
If $b<a-1$, first prepend $a-1-b$ unit parents to the other
route. This increases its reward strictly. Otherwise use
uniqueness once more.

Discard the intervals of middles failing (6) or its equality
condition, keeping every edge. It suffices to check routes
to the chosen sink or cycle representative. From a meeting
one may continue the two routes together without changing
the difference of depths or the ratio of rewards. For a
cycle of period $r$ and ratio $R_C$ let the chosen routes
have difference $a-b$ and ratio $P_a(q)/P_b(x)$. Extra laps
change the difference by $kr$ and multiply the ratio by
$R_C^k$, for arbitrary integral $k$. Test equal depths when
possible and the least positive difference. All larger positive
differences have strictly larger ratio. Include the comparison
of $q$ with itself with one extra lap on the first route. This gives a finite rational test.
Once witnessed, a failure persists in the larger graph.

Let $D_d$ be the remaining middles in the parts being counted,
and $J'_d$ their union factor. Then
$$
 \prod_{q\in D_d}r_q\le J'_d\le
       \min\left(J_d,\prod_{q\in D_d}c_d(q)\right).
$$
In fact $c_d(q)\ge r_q$ by (3). The shorter intervals in (5)
with width $\ln r_q$ are disjoint in each part. Distinct
remaining middles cannot have equal depth to the representative,
since the first line of (6) cannot hold in both orders. For
$a>b$ the second line puts the right endpoint for $q$ at
or before the left endpoint for $x$. This also works on a
circle by comparing all lifts, including different lifts of
the same middle. The other bounds follow by containment and
subadditivity. The proof of monotonicity still applies, since
no discarded interval can reappear. The same lower limit
argument works since no permanent middle is discarded. Thus
$J'_d$ may replace $J_d$ in (1).

Two examples show why both the order and the width matter.
The [evidence](evidence/_index.md) checks the routes.

* At depth eleven the passing middles $313,265,193$ provide
  $S^{14}(313)=S^{10}(193)=91$. The route from $313$ uses
  the stored continuation from $265$. The ratio of rewards
  is $24704/25353<1$.
* At depth thirteen the passing middles $7165,3229,5101$
  provide $S^{14}(7165)=S^8(5101)=2045$. The route through
  $1363$ continues on the path from $3229$. The ratio is
  $5223424/5223285$, greater than one but less than
  $r_{7165}=21496/21495$.

In each case the original middle test still passes at depth
fourteen and fails at fifteen.
