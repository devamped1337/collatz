---
name: theory/models_computation/tao_power_rate/L16117_clipped_lag_products/_proof
desc: |
  Isolate the interval with one active row on two
  visitors. Apply the conditional arrival law to its
  length, and count products on a missed tail.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16117_clipped_lag_products/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/_index|L16117]].
Let $J_t$ count odd departures before shortcut date $t$
and write $k(y)$ for the count before first reaching one,
infinite on a miss.

## 1. Two visitors

Let $v_i(y)$ be the odd part of $R^i(y)$ and write
$$
 F_i(y)=\log\frac{R^i(y)}{3^i y}
       =\sum_{j<i}\log\left(1+\frac1{3v_j(y)}\right),\qquad
 b_i(y)=2+L_i(y)-L_{i+1}(y).
$$
Indeed $R^{J_t(y)}(y)=2^t T^t y$ by induction. Each
$b_i$ is binary since the growth factor belongs to
$(3,4]$. The bits vanish from count $k(y)$ on, and
$V_i=b_i(x)-b_i(x+1)$.

On a visiting row the sites through the first visit
are distinct. Section 4 of the
[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_proof|proof of L16116]]
bounds the correction from sites above $K$ in any such
segment by $O(K^{-\epsilon})$ for absolute $\epsilon>0$.
Fix $K\ge7$ making this less than $1/16$.
Use as a prefix the odd departures before the first site
at most $K$. It ends within a bounded number of odd
departures of the hit, since every visiting site at
most $K$ has finite remaining time and there are finitely
many of them. Replacing the remaining bits by zeros
changes the sums and any fixed-lag product sum by $O(1)$,
uniformly in the lag. For large enough $x$,
$\log(1+1/x)+1/16<1/12$.

Consider the overlap of the prefixes. The bit of either
row is the difference of the floors at
$\log x+\theta i$ and $\log x+\theta i-c$ after adding
the respective shifts from the start and the corrections
$F_i,F_{i+1}$. These shifts are between zero and $1/12$.
Consequently $V_i\ne0$ requires the unshifted angle to
be in one of the two closed arcs of width $1/12$ ending
at $0,c$ modulo one. Translation by
$2\theta\bmod1=1-2c$ takes their union off itself:
$2/5<c<5/12$ by $3^5<2^8$ and $3^{12}>2^{19}$,
so $1/6<1-2c<1/5$. Thus products at lag two vanish
within the overlap, and sums of $V_i$ there are bounded
by telescoping.

The portion with just one active prefix is a single
interval. Its length in $[s,t)$ differs by $O(1)$ from
$$
 l=|[s,t)\cap[\min(k(x),k(x+1)),\max(k(x),k(x+1)))| .
$$
On that portion all terms have one sign. The number of
ones on the active row is $cl+O(1)$ by telescoping the
log floors. No two consecutive bits there are one
because two growth factors multiply to more than eight.
There cannot be three consecutive zeros since
$(3+1/7)^3<32$. Hence in each triple the product of
the ends is the sum of the three bits minus one. Summing
over triples gives $\alpha l+O(1)$ products, all
nonnegative. Crossing terms cost $O(1)$. This proves
$$
 P_2(s,t)=\alpha l+O(1),\quad
 \sum_{s\le i<t-2}|V_iV_{i+2}|=\alpha l+O(1),\quad
 |D_t-D_s|=cl+O(1).                                           \tag{6}
$$
The finitely many smaller visiting pairs have bounded
active lengths. This proves (4).

For (5) choose the cutoff instead to make all prefix
shifts at most $\eta>0$ for large $X$. Replace each
prefix bit by $\mathbf1_{\{\{\log x+\theta i\}<c\}}$.
Only two arcs of total length at most $2\eta$ can cause
errors. By irrational rotation their total cost through
$N$ is $O(\eta N)+o(N)$ uniformly in the starting
angle. Uniformity over arcs follows from finite meshes
and geometric sums for nonconstant characters as in
L16116 Section 6. Each error affects at most two products
at any given lag, and the terminal changes cost
$O_\eta(1)$. Only the one-active interval contributes
in the resulting model. The overlap of the arc from
zero to $c$ with its translate by $-h\theta$ has length
$(c-\operatorname{dist}(h\theta,\mathbb Z))_+$ because
$c<1/2$. Uniform equidistribution on its
$(l-h)_++O_\eta(1)$ positions costs $o(N)$, also when
the length varies by discarding lengths $o(N)$.
Use (6) and then let $\eta$ go to zero.

## 2. The contribution on two visitors

Let $A_t$ denote unequal shortcut site and count records
at date $t$, and $\tau$ the first agreement. By (1) of
[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_index|L16116]] and support on $A_r$,
$D_r=0$ except with probability $o(N^{-1/2})$.
Use $u=(\lfloor N/2\rfloor-r)/\sqrt N$ there.
For $m'$ of [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115, (1)–(3)]],
if $\tau\le m'$ then the lifts agree at $N$, so (4)
bounds $P$ absolutely on $B$ outside this negligible
set. Also $\Pr(m'<\tau<\infty)=o(N^{-1/2})$.

Given $\tau=\infty$, the two visitor indicators tend
jointly to independent bits of mean $d$, independent
of the limiting pair of scaled counts in L16115.
On $B$, (3) there gives
$$
 k(y_i)=N/2+\frac{r_i\sqrt N}{c}+o_{\Pr}(\sqrt N),
 \qquad (y_1,y_2)=(x,x+1)
$$
with $r_i$ the two scaled counts there. Entry to the
cycle of one is either at one or at two, with the same
odd count as at one. Thus both counts lie in $[r,N)$
apart from vanishing conditional probability. By (6),
$P/\sqrt N=(\alpha/c)|r_1-r_2|+o_{\Pr}(1)$ on this
event. These bounds concern the joint event of $B$
and an error.

Under independent standard normals the half difference
has density $e^{-t^2}/\sqrt\pi$. L16115 (2) multiplies
it by $\sqrt\pi|t|$. Thus the absolute half difference
has tail $e^{-t^2}$ for $t>0$. Its continuity,
$a=2\alpha/c$, and $\sqrt N\Pr(\tau=\infty)\to C$
give the first limit in (1). For the second integrate
over $0<u<b$. The scaled tails are bounded by
$\sqrt N\Pr(A_r)=O(1)$ since $P=0$ off $A_r$.
Consequently the limit is
$$
 Cd^2\int_0^b e^{-(u/a)^2}\,du
       =aL d^2\operatorname{erf}(b/a).
$$

## 3. The contribution on different outcomes

Keep the conditioning on $A_r$ of L16116, with slope
difference $S=f(x+1)-f(x)$. A miss has every odd site
at least seven since $3$ reaches $5$ and $5$ reaches
$8$. Hence
$$
 0\le f\le\log(22/21)<\log(16/15)
$$
on a miss by taking the geometric mean of the factors
over an odd lap, or directly on escape. On a hit $f=c$.
By L16116 (2), $D_N/N=S/2+o_{\Pr_*}(1)$.
For each fixed threshold in the stated open interval
both tests and $M$ differ only on conditional probability
$o(1)$. All vanish off $A_r$, proving the absolute error.
The interval includes $1/10$ by
$(16/15)^{10}<2$ and $((4/3)(15/16)^2)^5>2$.
L16115 gives $\sqrt N\Pr(M)\to2Cd(1-d)$ since $M$
implies $\tau=\infty$.

On $M$ the hitting tail is zero in bits. On the missed
tail there are no adjacent ones or triples of zeros by
the same growth bounds as in Section 1. Its limiting
mean bit is $c-f$ by telescoping, since the correction
has mean $f$ on a periodic row and stays bounded on
escape. Thus the limiting time mean of $V_i V_{i+2}$
is $3(c-f)-1=\alpha-3f$ using the missed row's $f$.
This is at least $5-3\log(22/7)>0$. By L16116 (5),
$$
 \mathbb E_*\left[
 \mathbf1_M\left|P/N-(\alpha-3f)/2\right|\right]=o(1).
$$
Since $\sqrt N\Pr(A_r)$ is bounded, this proves
$\mathbb E(Y_b\mathbf1_M)=b\sqrt N\Pr(M)+o(1)$.
It also allows replacing $P/N$ by the indicated
half mean on $M$ at cost $o(1)$ after scaling the
expectation by $\sqrt N$. Apply the independent label
law of L16115 (2) on $\tau=\infty$ to a finite list
of components, then increase the list using boundedness
and total component mass one. Each order contributes
one half of the right side of (2). This proves (2),
including positivity by positive component masses.

## 4. The unclipped lower bound

By [[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009, (1)]],
$P\ge-1$. Its negative part vanishes off $A_r$, so
$\mathbb E P\ge\mathbb E Y_b-O(N^{-1/2})$. If every
start visits, $d=1$ and (1) gives supremum $aL$ in
(3). If a miss exists, $0<d<1$ by L16115. The mixed
part alone grows linearly in $b$ after the octave
limit, proving (3). Moreover (2) and the same bound
on the negative part give a strictly positive lower
limit of $\mathbb E P/\sqrt N$ in this case. Taking
the lower limit first and then increasing $b$ proves
$\liminf_X\mathbb E P\ge aL$ in both cases.
