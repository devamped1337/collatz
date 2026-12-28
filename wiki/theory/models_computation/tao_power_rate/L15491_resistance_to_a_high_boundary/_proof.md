---
name: theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof
desc: |
  Control the edge loads of paths ending at tilted minima, and
  measure distances by capped ternary densities. The two methods
  give matching constants for wired and killed capacities.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]].
The arithmetic inputs are the head and strict-arrival estimates
of L13778 and L13814, the ternary estimates of L13756 and L13779,
and the visitor estimates of L14315 and L15317. The density is
positive by L14133. The proofs for [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces|pieces]]
use also L14115 and the two mark estimates named on the card.

## 1. Normalization

Work on one fixed component $D$ of density $d$. Logarithms are
natural unless marked. Use the constants $c,K,r$ on the card. Put
$$
 z_y=\ln(y)/N,\qquad B_N=N\ln N,\qquad
 L_N=rB_N/d,\qquad t_N=rN^2\ln N,\qquad
 \nu_N(y)=\frac1{dNy}.
$$
We write $f(z)$ for the function $y\mapsto f(z_y)$. On the half
line the image of $\nu_N$ converges against continuous functions
of compact support to Lebesgue measure, by partial summation from
the density $d$. Bounded test functions with only finitely many
jumps on each compact interval and exponential decay work too,
by the bound $O(1/N)$ on each octave's mass.

Use
$$
 \mathcal E(f,g)=\sum_{y\in D}
 \frac{(f(y)-f(Ty))(g(y)-g(Ty))}{8y},\qquad
 \mathcal E_N=L_N\mathcal E.
$$
Omit the second argument for the quadratic form. A strip potential
is one at $z\le a$ and zero at $z\ge b$, with $0<a<b$ fixed.
For a point potential replace the first condition by $f(m)=1$
at fixed $m\in D$. Minimizing energy gives conductance and the
minimizer is harmonic at free vertices by differentiation.
There are only finitely many free vertices. Every one connects to
the upper set by doublings. With killing, the point condition
alone is imposed, and the cost after scaling is
$$
 \mathcal E_N(f)+p^2\|f\|_{L^2(\nu_N)}^2
 \qquad(p>0).                                                   \tag{1}
$$
This adds an edge from each $x$ to ground at potential zero, of
unscaled conductance $p^2/(t_N x)$. In all cases clipping to
$[0,1]$ reduces or preserves the cost. For (1) a minimizing
sequence clipped this way has a pointwise convergent subsequence
by a diagonal choice. Each finite partial cost passes to the
limit, so the full cost there achieves the infimum.

For a lower bound on unscaled cost take paths from potential one
to potential zero with total nonnegative weight $M$. If $I_y$ is
the total absolute load on the arrow indexed by $y$, counting
multiplicity, telescoping gives
$$
 M^2\le\mathcal E(f)\sum_y8y I_y^2.
$$
With killing include ground edges on both sides of the product,
using their reciprocal conductances for the second factor.
This is just Cauchy's inequality.

## 2. Loads and truncation

Let $h(x)$ first minimize $2^{i/128}T^i x$ and $H(x)=T^{h(x)}x$.
The path through $H(x)$ has no repetition. Removing a lap would
decrease the final tilted value. Also $h(x)\le128\log_2 x$,
so the path stays below or at $x^{129}$. By L13778 the head
$H(x)$ of a uniform start through $X$ has law converging in
total variation to $\pi$, with $\pi(D)=d$.

Say $x$ arrives strictly at an odd $w$ if for some $i\ge0$,
$$
 T^i x=w,\qquad T^l x>2^{(i-l)/128}w\quad(0\le l<i).
$$
On arrival the global minimum occurs at $i+h(w)$. In particular,
if $H(w)=w$ this arrival is equivalent to $H(x)=w$. For $X\ge w$,
L13814 (1),(2) give, with its bounded coefficients $b_w$,
$$
\begin{aligned}
 \#\{x\le X:\text{strict at }w\}
 &\ll X/w,\qquad \sim (2b_w)X/w\quad(3\nmid w,\ X/w\to\infty),\\
 \sum_{x\le X:\,\text{strict at }w}\frac1x
 &=\frac{2b_w\ln(X/w)+O(1)}{w}.                              \tag{2}
\end{aligned}
$$
For $3\mid w$ only initial halvings are possible and $b_w=0$.
For the other targets, first use the odd counts. At bounded $X/w$
the possible lengths are bounded by $128\log_2(X/w)$ and each
inverse step has at most two choices. Initial halvings preserve
strictness, so sum the odd counts at $X/2^l$ with $2^l w\le X$.
For reciprocal sums include factors $2^{-l}$, giving the stated
bounded error since $\sum_l l2^{-l}$ converges.

Write $R_y$ for the density of starts visiting $y$ strictly before
their first tilted minimum. We restate the decomposition in
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315 §1]],
including its use on cycles in
[[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_proof|L15317 §1]].
For $j\ge0,\ k\ge1$ let $\mathcal W_{jk}(y)$ contain the odd $w$
with
$$
 T^j w=(2^k y-1)/3,\qquad
 2^{i/128}T^i w\ge w\quad(1\le i\le j),\qquad j+k<h(w).
$$
Here $k$ counts steps since the last odd departure before this
visit. The first tilted minimum up to that departure occurs at
$w$, exactly $j$ steps before the departure. It is odd since an
even step lowers the tilted value. The prefix arrives strictly
at $w$. Conversely concatenation gives precisely such a visit.
Pure halvings before the visit give only starts $2^l y$ and
have density zero. These disjoint cuts apply also at periodic
$y$, because there is no repetition through the stop. Thus
$$
 R_y=\sum_{j,k}\sum_{w\in\mathcal W_{jk}(y)}\frac{2b_w}w,\quad
 U_{jk}(y)=\sum_{w\in\mathcal W_{jk}(y)}\frac1w,\quad
 U(y)=\sum_{j,k}U_{jk}(y).
$$
The bounds in L14315 (7) on $I_Y=(Y,2Y]$ are
$$
 yU_{jk}(y)\ll3^j2^{-k},\qquad
 \sum_{y\in I_Y}U_{jk}(y)\ll(1+j)2^{-\delta j}
$$
for some $\delta>0$. They justify taking the density termwise
by (2). In fact for some $1<q<2$ and $\eta>0$,
$$
 \sum_{y\in I_Y}\frac{(yU(y))^q}y\ll1,\qquad
 \sum_{y\in I_Y}\sum_{j+k>J}U_{jk}(y)\ll2^{-\eta J}.            \tag{3}
$$
For the first estimate sum the $q$th roots of the bounds
$O((3^j2^{-k})^{q-1}(1+j)2^{-\delta j})$ with $3^{q-1}<2^\delta$.
For the second split at $k=4j$ using the supremum above this
split. We also have $R_y\ll U(y)$.

Set $Q(y)=y$ times the density of starts ever visiting $y$.
Then $yR_y\le Q(y)$ at all sites. L14315 (1) gives
$$
 \Pr_{I_Y\cap D}(Q(y)>u)\sim K/u^2
 \quad(u\to\infty,\ u\le Y^{a_0})                              \tag{4}
$$
for some $a_0>0$ and uniform sampling. The same estimate holds
without conditioning on $D$. For any fixed $A,L>0$ this implies
$$
 \sum_{z_y\le L,\ yR_y>AB_N}R_y=o(1).                          \tag{5}
$$
Here the sum may include all positive integers. For the
$O(\ln B_N)$ octaves below $Y=(AB_N)^{1/a_0}$ the cost is
$O(B_N^{1-q})$ each by (3). Above this dividing line use (4)
through $Y^{a_0}$, at cost $O(1/B_N)$ per octave by integration,
and (3) beyond that at cost $O(Y^{-a_0(q-1)})$ each. These bounds
sum to $o(1)$.

For continuous $f\ge0$ on $[0,L]$ and $0\le a<b\le L$ we have
$$
 \limsup_N B_N^{-1}\!
 \sum_{y\in D,\ a\le z_y\le b}
 \frac{f(z_y)}y\min(yR_y,AB_N)^2
 \le 2Kd\int_a^b f(v)\,dv.                                      \tag{6}
$$
The small octaves cost $O(B_N^{2-q}\ln B_N)=o(B_N)$ together.
On every other octave integrate $2u$ times (4) up to $AB_N$,
using the fit above a sufficiently large fixed threshold. The
unweighted sum of capped squares on $I_Y\cap D$ is at most
$(2Kd+o(1))Y\ln B_N$ uniformly. Integrating in $dY/Y^2$ puts
weight $1/y$ on each interior point since
$\int_{y/2}^y dY/Y^2=1/y$. End octaves cost $O(\ln B_N)$ in this
range. Approximate $f$ by step functions and use
$\ln B_N\sim\ln N$. A bounded enlargement in log height before
division by $N$ makes no difference, by the same end estimates.

## 3. A distance using a short ternary residue

Use $R^{(j)}$ for the law on trits in L13779, distinct from $R_y$.
For independent gaps with probabilities $\Pr(g_i=k)=2^{-k}$,
$k\ge1$, and $s_i=\sum_{l\le i}g_l$, put
$$
 R^{(j)}(v)=3^j\Pr\left(\sum_{i=1}^j3^{i-1}2^{-s_i}
                     \equiv v\bmod3^j\right).
$$
Write $\nu$ for Haar probability on $\mathbb Z_3$, $R$ for the
limiting density, $W=R/c$, and $W_j=R^{(j)}/c$. By L13779 (a)
and the limit of L13756 (E3),
$$
 \nu(W>t)\sim K/t^2,\qquad W_j=\mathbb E(W\mid v\bmod3^j),
 \qquad\|W_j-W\|_1\ll_A j^{-A}\quad(A>0).
$$
Fix $0<\epsilon<1/4$, $j=\lceil N^{\epsilon/3}\rceil$,
$B=N^{1-\epsilon}$, and $g=\min(W_j,B)$. Then
$$
 \int g^2\,d\nu\le(2K+o(1))\ln B,\qquad
 \int gR\,d\nu=(2cK+o(1))\ln B.                                \tag{7}
$$
For the first bound apply conditional Jensen to the convex
majorant equal to $w^2$ through $B$ and $2Bw-B^2$ thereafter.
Its expectation is $\int_0^\infty 2\min(u,B)\nu(W>u)\,du$.
For the second, replacing $W_j$ inside the cap by $W$ costs
$O_A(N^3j^{-A})$ on $W\le N^3$ and $O(BN^{-3})$ elsewhere.
Then integrate $W\min(W,B)$ by the same tail.

For $0<a<b$, L13814 (3) transfers the first bound to $D$, giving
$$
 \limsup_N B_N^{-1}\!
 \sum_{y\in D,\ a\le z_y\le b} g(y)^2/y
 \le 2K(1-\epsilon)d(b-a).                                    \tag{8}
$$
Indeed on each octave split $y=2^l w$ with $w$ odd. For
$l\le(\log_2 Y)/2$ the proportion belonging to $D$ in each
trit class of the odd part is $d+o(1)$, subtracting counts
at both endpoints. Here $j=o(\ln Y)$ and multiplication by
$2^l$ permutes the classes. Larger $l$ cost $O(B^2Y^{-1/2})$
after dividing by $Y$. Integrate as in (6).

Give arrow $y\to Ty$ length $g(y)[z_y\ge a]$. On the whole graph
let $\ell(x)$ be shortest distance to $A=\{z\le a\}$, allowing
infinity. For every fixed $\xi>0$,
$$
 \ell(x)\ge 2K(1-\epsilon)B_N(z_x-a-\xi)_+                    \tag{9}
$$
on $a\le z_x\le b+1$ with at most $O_M(YN^{-M})$ exceptions
in each octave $I_Y$, for every $M>0$. Even if only a part of
an octave lies in the stated range, $Y$ denotes the full width.

Here are the details. Let $F=\bigcup_{i\ge0}T^i A$. For some
$\alpha<1$,
$$
 |F\cap[1,Y]|\ll Y^\alpha+e^{aN}\ln(2Y).                       \tag{10}
$$
At $h=\lceil\log_2 Y\rceil$, the image of $[1,Y]$ has size
$O(Y^\alpha)$. Indeed $h$ departure bits run bijectively over
all words per full block of $2^h$ starts. Adding $2^i$ preserves
the first $i$ bits and toggles the next by the odd slope numerator.
The starts with more than $3h/5$ ones cost $O(Y^{1-\delta'})$
by a fair binomial tail. For the others, summing the positive
affine terms gives
$T^h x\le 3^{3h/5}(2^{-h}x+1)\le2\cdot3^{3h/5}$.
A finite subset $J$ of $F$ loses at most $|A|$ in taking one
image. Enlarge it to a finite union $S$ of forward paths from
$A$. Then $S\setminus TS\subset A$, and $|J|-|TJ|$ increases
weakly under inclusion. Iterate $h$ times to get (10).

A simple path from $x$ to $A$ must follow the forward arrows
until reaching $F$. Once it uses an arrow backwards, the only
forward arrow at the new site leads back, so the remaining
steps must all be backwards. The turning point belongs to $F$.

Fix $0<\delta<\xi/4$. Use blocks of $n=\lfloor\omega N\rfloor$
steps from starts in $a+\delta\le z\le b+2$, with fixed $\omega$
small enough in terms of $a,\delta,1-\alpha$. All steps stay
above $a$. The fraction meeting $F$ in this block is exponentially
small in any such octave. By (10) it is bounded by a constant
times
$$
 \frac{(n+1)2^n}{Y}
 \left((2^{n+1}Y)^\alpha+e^{aN}\ln(2^{n+2}Y)\right)
$$
since each site has at most two predecessors. Also the first
$n$ parities are within $O(2^n/Y)$ in total variation of fair
independent bits.

Take $\rho>0$ small. Apart from a set of words of fair probability
$O_M(N^{-M})$ for every $M$, the following hold for $x_i=T^i x$.

1. Uniformly for $0\le i\le n$,
   $|\ln(x_i/x)+ci|\le\rho n$. Binomial concentration for all
   partial counts gives this even with any smaller fixed positive
   tolerance. The accumulated affine correction is $O(ne^{-aN})$.
2. The first $\lfloor(1-\rho)n\rfloor$ dates have total score
   $\sum g(x_i)\ge(1-2\rho)2cK n\ln B$. For $i\ge4j$, use the
   preceding $4j$ parities. With failure $O(ne^{-c'j})$ every
   such window has at least $j$ odd departures, and then $x_i$
   modulo $3^j$ is determined by the window. In the affine formula
   the $l$th most recent odd step contributes $3^{l-1}2^{-s_l}$
   where $s_l$ is its distance in steps. On infinite backwards
   fair bits these distances have the gap law above. Completing
   bad windows arbitrarily therefore gives a mean score as in
   (7), up to $O(Be^{-c'j})$. Within each residue class of dates
   modulo $4j$ the windows are disjoint and independent. For a
   sum $S$ of independent terms between zero and $B$, the lower
   tail at $(1-\rho/2)\mathbb ES$ is at most
   $\exp(-c_\rho\mathbb ES/B)$ by bounding the exponential of
   each negative term by its secant. Thus the total failure is at
   most $4j\exp(-c''_\rho n\ln B/(jB))$ plus the window failures.
   This is smaller than every inverse power. Dropping the first
   $4j$ dates loses a vanishing fraction of the mean.
3. There is a strict arrival at an odd site at some date in
   $[(1-\rho)n,n]$. Take the first tilted minimum through
   $n'=\lfloor(1-\rho/4)n\rfloor$. By part 1 with tolerance
   smaller than $\rho(c-\ln2/128)/16$, it lies after
   $(1-\rho/2)n$ except with exponentially small probability.
   If it is even it is at $n'$. Follow halvings to the next
   odd site. Each lowered score is a strict record and the
   chance of all remaining bits being even is exponentially small.

Concatenate at the selected strict arrivals until $z<a+\delta$.
Each successful block drops log height by between
$(c(1-\rho)-\rho)n$ and $(c+\rho)n$. Only boundedly many blocks
are used. Strictness concatenates, so any subsequent bad start
$w$ costs at most $O(1/w)$ of the original octave by (2).
Summing the bad sets on $O(N)$ possible octaves preserves
the all-powers saving. Every selected block avoids $F$, hence
is forced on every simple path to $A$. Together they contribute
at least
$$
 2K\ln B\cdot\frac{(1-2\rho)c}{c+\rho}
 N(z_x-a-\delta)_+ .
$$
Take $\rho$ sufficiently small for this fixed range to get (9).

## 4. Matching the strip and point costs

Let $H_{ab}$ be one below $a$, zero above $b$, and linear between.
There are strip potentials $0\le f_{ab,N}\le1$ with
$$
 \limsup_N\mathcal E_N(f_{ab,N})\le1/(b-a),\qquad
 \|(f_{ab,N}-H_{ab}(z))_+\|_{L^2(\nu_N)}\to0.                   \tag{11}
$$
Take $0<2\xi<b-a$, subtract $\ell(x)$ divided by
$2K(1-\epsilon)B_N(b-a-2\xi)$ from one, and clip to $[0,1]$.
Finally set the function to zero at $z\ge b$. On an edge
crossing $b$, the interior endpoint is within $\ln2/N$ of $b$,
so (9) already makes its value zero except for $O_M(N^{-M})$
of a bounded number of octaves. Each site has at most three
incident arrows with reciprocal labels comparable to its own.
Thus those edges contribute $o(1)$ to scaled energy. On the
other edges the difference is bounded by the length divided
by the same denominator. If distance is infinite throughout a
component, take value zero there. From (8) the limiting upper
bound is
$$
 \frac{b-a}{(1-\epsilon)(b-a-2\xi)^2}.
$$
By (9) the upper excess over the linear profile has second norm
$O_{a,b}(\xi)+o(1)$. Send $\epsilon,\xi$ down to zero diagonally.
The gradient is supported on arrows with label height in
$[a-\ln2/N,b+\ln2/N]$.

For the converse take finitely many heads in $D$ of total mass
$d_0$ arbitrarily close to $d$. Connect $m$ to them by fixed
finite paths. Use uniform starts through $X$ with these heads
and $z_x\ge b$. From $m$ follow the joining path and then reverse
the path to the head, stopping on first reaching the upper wire.
Take $X\to\infty$ at fixed sufficiently large $N$. The mass
tends to $d_0$. The reversed portions never repeat a site and
their limiting load at $y$ is at most $R_y$. We may pass to a
subsequence for the finitely many truncated paths. Remove paths
using a reversed edge with $yR_y>B_N$. This costs $o(1)$ mass
by (5), since crossing arrows have $z_y\le b+\ln2/N$.

The joining paths have bounded norm for fixed head set. By
the triangle inequality and (6), the sum of squared loads times
resistances is at most
$$
 \left(O(1)+\left(8\sum_{y\in D,\ z_y\le b+\ln2/N}
       \frac{\min(yR_y,B_N)^2}{y}\right)^{1/2}\right)^2
 \le(rd b+o(1))B_N .
$$
For a strip start at the last lower visit before reaching the
upper wire. Only $z_y\ge a-\ln2/N$ remains, and $b-a$ replaces
$b$. The lower cost bound in §1 and $d_0\uparrow d$ give scaled
limiting lower bounds $1/b$ and $1/(b-a)$ respectively. Equation
(11) supplies the latter upper bound and, on letting $a\downarrow0$,
the former too. If $h_{ab,N}$ is the minimizing strip potential,
orthogonality to differences with zero boundary gives
$$
 \mathcal E_N(h_{ab,N})\to1/(b-a),\qquad
 \mathcal E_N(f_{ab,N}-h_{ab,N})\to0.                         \tag{12}
$$

## 5. Killing at every site

Take $p=1$ in (1). For the upper bound use a finite convex
combination of the trials in (11) on disjoint closed intervals
$[a_i,b_i]\subset(0,\infty)$ with positive gaps. With coefficients
$w_i$ and $F=\sum_i w_i H_{a_i b_i}$, the limiting upper bound
for the cost is
$$
 \int_0^\infty\big((F')^2+F^2\big)\,dv.
$$
Indeed for large $N$ the gradients have disjoint supports.
The positive excess over $F(z)$ tends to zero in second norm.
These profiles and their derivatives approximate $e^{-v}$ and
$-e^{-v}$ respectively in second norm. Use linear interpolation on
a growing interval, constant one on a short initial interval
and decreasing linearly to zero on a last unit interval. For
each fixed partition shorten each sloping segment slightly,
keeping its drop, and fill the gaps by constant pieces. The
limiting cost is one.

Conversely choose finitely many heads as in §4. For fixed
$L>0$ and each $z_x\le L$ with chosen head send weight
$e^{-z_x}/(Nx)$ through the joining path, the reversed path
to $x$, and the ground edge at $x$. The selected starts form a set of
density $d_0$ by the head law. Partial summation gives total
mass tending to $d_0(1-e^{-L})$. The part of the
squared flow norm due to ground edges is at most
$$
 \frac{t_N}{N^2}\sum_{x\in D}\frac{e^{-2z_x}}x
 \sim \tfrac12 rd B_N.                                        \tag{13}
$$

For the reversed paths we cannot simply apply the density
calculation of §4, since the source weights depend on $N$.
They use only $z_y\le129L$. At each odd $w$, integrating (2)
at cutoff $we^v$ against $e^{-v/N}dv/N^2$ gives
$$
 \sum_{x\ \mathrm{strict\ at}\ w}\frac{e^{-z_x}}{Nx}
 =\frac{e^{-z_w}}w\left(2b_w+O(1/N)\right).                     \tag{14}
$$
In the decomposition of §2, drop paths using any reversed edge
with $j+k>J$ for $J$ a sufficiently large multiple of $\ln N$.
By (3),(14) the total lost mass is $O_L(N2^{-\eta J})=o(1)$.
For retained terms $|z_y-z_w|\le J\ln2/N$. Initial halvings
alone contribute at most $2/(Ny)$. Thus the reversed load is
bounded by $A_y+E_y$, where for a sufficiently large constant $C_0$,
$$
 A_y=(1+C_0J/N)e^{-z_y}R_y,\qquad
 E_y=\frac{C_0}N\left(U(y)+\frac1y\right),\qquad
 \sum_{z_y\le129L}\frac{(yE_y)^q}y\ll_L N^{1-q}.                \tag{15}
$$
Remove all paths using a reversed edge with
$y(A_y+E_y)>2B_N$. The lost mass is $o(1)$ by (5) at $A=1/2$
and (15). Indeed above twice a threshold a sum of two nonnegative
terms is bounded by twice the sum of those exceeding the threshold.

The retained load is at most the sum of the two terms each clipped
at $2B_N/y$. The error term now costs
$O_L(B_N^{2-q}N^{1-q})=o(B_N)$ in squared norm. For the main term
apply (6) with weight $e^{-2v}$ and cap multiplier $2e^{129L}$.
The squared norm costs at most
$$
 (rd+o(1))B_N\int_0^\infty e^{-2v}\,dv .
$$
The triangle inequality absorbs the error and fixed paths.
Together with (13) this gives total squared norm at most
$(rd+o(1))B_N$. Letting $L\to\infty$ and $d_0\uparrow d$ after
the bound of §1 proves that the minimum scaled cost tends to one.

For arbitrary fixed $p>0$, the scale $N/p$ gives
$t_{N/p}\sim t_N/p^2$ and $L_{N/p}\sim L_N/p$.
Squeeze the killing by the rates for $N/(p\pm\delta)$, using
monotonicity of the unscaled cost. The minimum of (1) therefore
tends to $p$. The upper tests also work directly with target
profile $e^{-pv}$, with limiting cost
$\int_0^\infty 2p^2e^{-2pv}\,dv=p$.
