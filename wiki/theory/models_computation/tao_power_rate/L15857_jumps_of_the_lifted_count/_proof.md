---
name: theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/_proof
desc: |
  Express the jump as a difference of two arrival counts.
  Normalize by the height of each count before taking the
  binomial difference. The resulting source measures the
  product through entry. Select separated odd sites just
  before the excess crosses its threshold.
tags: []
sources: []
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/_index|L15857]]. Use binary logs
except for $\ln$. Set $\theta=\log 3$ and
$\gamma=1-\theta/2$, so $c=\gamma\ln 2$.

## 1. The product and the atom

For odd $u$ one has $U(2^a u)=2^a T(u)$. Thus $U$ commutes
with doubling and performs one odd departure with the initial
powers of two restored. Induction gives
$$
 U^k(x)=2^{t-k}T^t x,\qquad
 (2/3)^k U^k(x)=x\prod_{u}\left(1+\frac1{3u}\right)
$$
when $t$ is the completion date of the $k$th odd departure
and the product uses the first $k$ such departures.
Every positive path has infinitely many odd departures.
This proves $Q(x)=x/q(x)$, including divergence on periodic
basins. On a distinct segment the reciprocal sum is bounded
by integrating the elementary occupation estimate of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
against $du/u^2$ from one to infinity. Thus $q$ on escape
is bounded below by an absolute positive constant.

The earliest minimizing site of $2^{t/128}T^t x$ lies in
the component of $x$. By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
its limiting law is a probability, so component densities
$d_C$ sum to one and any component can be exhausted in
density by finitely many such labels. All $d_C$ are positive
by [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]].
The product measures on escaping components and their union
converge weakly by [[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]].
Taking the first moment gives $0<\kappa_C\le d_C$ and
the mean $\kappa$ on the union, by summability.
In fact on that union the joint measure of $(x/X,q(x))$
for $x\le X$, with weight $1/X$, tends to Lebesgue measure
on $[0,1]$ times the limiting product measure. Subtraction
at two fixed fractions of $X$ proves this on intervals in
the first coordinate with continuous tests in the second,
which suffice by uniform approximation. The boundary of
$x/X\le q(x)$ has zero mass in this limit. Integrating
that indicator gives (1), since $Q(x)\ge x$.

The even starts through the lifted cutoff number $A_k(Y/2)$.
Hence the downward jump of $\Phi_k$ at $2^k y$ is even
minus odd starts in the fiber. For odd $y$, the identity
$U^k(x)=2^k y$ implies $T^t x=2^{H-t}y$ with $t\le H$
by integrality. All remaining steps through $H$ are halvings.
Conversely $T^H x=y$ with $J_H(x)=k$ implies this identity
by the same halvings after the last odd step. Removing
the first halving from each even start in the fiber gives
exactly $N(H-1,k,y)$ starts, proving (2).

## 2. A source for ordinary counts

Let $A$ be any finite target set with at most $a+1$ sites
in each $[2^a,2^{a+1})$. For $y\in A$ let $M_y(h,j)$
count first entrances to $A$ at $y$ with clocks $h,j$,
including date zero. Use zero for impossible indices. Put
$$
 \begin{aligned}
 b&=\log y+h-\theta j,\qquad V_y(h,j)=2^{-b}M_y(h,j),\\
 E_y(h,j)&=V_y(h,j)-\tfrac12 V_y(h-1,j)-\tfrac12 V_y(h-1,j-1).
 \end{aligned}
$$
A first visit from $x$ satisfies
$$
 x\le 2^b\le C_0x,\qquad x2^{-b}=q_{\rm pre}(x),               \tag{4}
$$
where the product stops before entry. Indeed the sites
are distinct and Section 1 bounds the inverse product on
this segment. The support of $E$ has $b\ge1-\theta$.

For each fixed $p\ge0$ we claim
$$
             \sup_A\sum_{y,h,j}(1+|b|)^p|E_y(h,j)|<\infty .    \tag{5}
$$
Factoring out $2^{-b}$ leaves the three counts with
coefficients $1,-1,-1/3$. On the strip $l\le b<l+1$
take the starting interval
$I=(2^l/(2C_0),2^{l+2}]$ for the first count,
$I/2$ for the second, and $3I/2$ for the third. These
contain all contributing starts by (4) applied at heights
$b,b-1,b-1+\theta$, respectively. Compare the entire
vectors indexed by $(y,h,j)$ on these three intervals,
shifting the latter two clocks by $(1,0)$ and $(1,1)$.
Restriction to the strip only reduces the sum of absolute
differences.

Except for $O((1+l)^2)$ immediate hits, the even starts
cancel the second count. The odd starts after one step
give precisely the sites congruent to two modulo three
in $3I/2$ up to $O(1)$ endpoints and the same immediate
hit error. Thus the remaining comparison on $3I/2$ is
with one third of all starts there.

For large $l$ use delay $t=\lfloor l/4\rfloor$. The
starts in $3I/2$ meeting $A$ before $t$ number
$O((1+l)^2 2^t)$. At each earlier date $r$ the site
is at most $2^{l+t+O(1)}$ since a step at most doubles.
There are $O((1+l)^2)$ possible targets by the quotas,
each with at most $2^r$ preimages. On the other starts
the delayed site and count determine the first record by
continuation. Use that continuation on all starts, making
at most the stated error, and apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
to the delayed pair with step one, modulus three, delay
constant $1/8$, and saving $p+3$. The interval length
is comparable to $2^l$, and the class size differs from
a third of it by $O(1)$. Total variation bounds the sum
over the entire vector even with the continued first
label and both clocks. Dropping misses costs nothing.
After multiplication by $2^{-b}\le2^{-l}$ the strip costs
$$
       O_p\left(l^{-p-3}+(1+l)^2 2^{t-l}\right).
$$
This is summable with the weight in (5). Bounded strips
only use bounded starts, each contributing to at most
three source entries, proving (5).

## 3. The coefficient of the source

Let $p_n(i)=2^{-n}\binom ni$ for $0\le i\le n$ and zero
otherwise, including negative $n$. Iteration gives
$$
 V_y(h,j)=\sum_{a,i}E_y(a,i)p_{h-a}(j-i).
$$
Write $b'=\log y+a-\theta i$. For a fixed $A,y$, sum
this identity on $b\le L$ and divide by $L\ge1$. The
multiplier of each source is
$$
 \frac1L\sum_{n\ge0}\Pr(b'+n-\theta Z_n\le L),
                \qquad Z_n\sim{\rm Bin}(n,1/2).
$$
It tends to $1/\gamma$ at fixed $b'$ and is uniformly
bounded. Indeed $n>2(L+1)/\gamma$ costs an exponential
tail since $b'\ge1-\theta$. For fixed $b'$ the terms
below $(1-\epsilon)L/\gamma$ tend uniformly to one and
those above $(1+\epsilon)L/\gamma$ to zero by binomial
concentration, for fixed $0<\epsilon<1$. Then shrink
$\epsilon$. This also justifies absolute summation by (5).

On the left, changing the bound to $x\le2^L$ costs $O(1)$
before division by (4). Hence the following limits exist,
where the sum is over first visitors to $A$ at $y$,
$$
 e_{A,y}=\lim_{X\to\infty}\frac1{\ln X}
               \sum_{x\le X}^{\rm first}\frac{q_{\rm pre}(x)}x,
 \qquad
          \sum_{a,i}E_y(a,i)=c e_{A,y}.                        \tag{6}
$$
The $e_{A,y}$ are nonnegative and sum to at most one.
In each component $C$ they sum to at most $d_C$ by
partial summation. Moreover,
$$
 \lim_{M\to\infty}\sup_A
     \sum_{\substack{y\in A\\\text{no first visitor through start }M}}
                         e_{A,y}=0 .                           \tag{7}
$$
For every term in this sum all source entries have
$b'>\log M-1$ by (4), so (5) proves (7).

## 4. Differencing two rows

For each $y$ let $m_y$ be the least positive start ever
visiting it, and $\Delta_y$ the excess at its first visit
there. Put $u_y=\Delta_y/\sqrt H$. Uniformly over $A$,
$$
 \sum_{y\in A}\left|
 H\big(V_y(H-1,k)-V_y(H,k)\big)
        -2c e_{A,y}u_y\phi(u_y)\right|=o(1).                   \tag{8}
$$
Indeed each source entry multiplies the kernel with
$n=H-a$, $j=k-i$, and $w=n-2j=2i-a$,
$$
         p_{n-1}(j)-p_n(j)=\frac wn p_n(j)\qquad(n\ge1).
$$
At $n=0$ use $-[j=0]$ and at $n<0$ use zero.
The part with $b'>\epsilon H$ is negligible even after
scaling by $H$ by (5) with $p=2$. On the rest,
$$
          w=\frac2\theta(\log y+\gamma a-b').
$$
For $0\le n<H/2$ this gives $w\gg H$ if $\epsilon<\gamma/4$.
The kernel is exponentially small by the binomial bound
and zero at $n=0$. For $n\ge H/2$ the bound
$p_n(j)\ll n^{-1/2}\exp(-c_1 w^2/n)$ gives a kernel of
size $O(H^{-1}\exp(-c_2w^2/H))$ with absolute $c_1,c_2>0$.
Thus the scaled contribution on $b'>K$ tends uniformly
to zero on increasing $K$ after $H$, by (5).

On $b'\le K$ a contributing start and $m_y$ are at most
$2^{K+1}$. For any two fixed starts the differences in
first dates and odd counts at common sites are bounded.
There are only their finite prefixes and a shared tail
with fixed differences, or finitely many common sites
in the periodic case. Taking the maximum for the bounded
starts and allowing one shift gives $w=\Delta_y+O_K(1)$.
If $|w|=O(\sqrt H)$ then $a=O_K(\sqrt H)$ by the identity
for $w$, so $n/H\to1$. Stirling's formula gives
$H(w/n)p_n(j)=2u_y\phi(u_y)+o_K(1)$ in any fixed such
window. When $|w|/\sqrt H\to\infty$ both terms vanish
by the bounds above. These alternatives give uniform
convergence by subsequences. Sum using (5), (6), and
boundedness of $u\phi(u)$, then increase $K$. This proves
(8) with the sum of absolute errors as stated.

For the singleton $A=\{y\}$ at $y\in\mathcal Y_H$ a
second visit by $H$ would give a forbidden return. For
$A=S_H$ an earlier visit to a different target is also
impossible, by the two directions in the selection test.
Thus in either case all visits through $H$ are first
visits to $A$. The normalizing factors in $V$ differ
by two at our two dates, so (2) gives exactly
$$
                V_y(H-1,k)-V_y(H,k)=B_k(y).                    \tag{9}
$$

## 5. Selecting the atoms

Fix an escaping component $C$ with least member $m$.
For fixed $x\in C$ all sites are distinct. Applying (4)
to each as a singleton gives
$$
 D_H(x)=(2/\theta-1)H+(2/\theta)\log T^H x+O_x(1).
$$
The excess moves by one at a time, so the threshold is
reached at a date tending to infinity with a growing number
of steps left before $H$. The preceding site $y_m$ for
$m$ is odd and at excess $f=\lfloor\sqrt H\rfloor$.
If its date is $t$, then $t\ge f$ and
$$
 \log y_m\le\log m-t+\tfrac12(t+f)\log(10/3)
              \le\log m+f(\log(10/3)-1),
$$
since odd departures on escape multiply by at most $5/3$.
Thus $y_m$ tends to infinity within the prescribed size
range, cannot return, and eventually has quota exceeding
$m$. Earlier selections lie in different components, so
none can meet it in either direction. Hence $y_m\in S_H$
eventually, with $m_{y_m}=m$ and $u_{y_m}\to1$.

Every fixed $x$ in $C$ reaches $y_m$ by $H$ eventually,
because its path and that of $m$ agree after fixed
prefixes. By separation this is its first visit to $S_H$.
Thus (7) makes the sum of $e_{S_H,y}$ for all other
selected sites of $C$ tend to zero.

For $A=S_H$ or $\{y_m\}$, the labels in $C$ satisfy
$$
 \sum_{y\in A\cap C} q(y)e_{A,y}
   =\lim_{X\to\infty}\frac1{\ln X}
     \sum_{\substack{x\le X,\ x\in C\\ x\ {\rm visits}\ A}}
                           \frac{q(x)}x .
$$
This follows at each fixed $H$ since $q(x)=q_{\rm pre}(x)q(y)$.
The unrestricted mean on the right is $\kappa_C$ by
partial summation. The omitted mass tends to zero as $H$
increases. Indeed all starts with tilted minima in any
fixed finite part of $C$ eventually qualify, since those
minimizing sites reach $y_m$. Their densities exhaust
$d_C$, and $q(x)\le1$. Finally $q(y_m)\to1$ by convergence
of the reciprocal series along the escaping path. Thus
$e_{A,y_m}\to\kappa_C$ in both cases.

This proves the lower bound for the first limit in (3)
using (8) and (9). For the sum keep finitely many escaping
components, then bound the others by summability of $d_C$
and $|u|\phi(u)\le\phi(1)$. On eventually periodic paths
from starts through any fixed $M$ only finitely many sites
occur, so $u_y\to0$ uniformly there. Use (7) for the
remaining labels. This proves the sum limit.

For the two maxima use singletons. If $m_y\to\infty$,
(7) makes the scaled term negligible. Otherwise pass to
a subsequence with $m_y$ fixed. Bounded sites again have
$u_y\to0$. Unbounded sites tending to infinity must
move out along that fixed start's escaping path in some
$C$. Then $\Delta_y\to+\infty$ by (4), $q(y)\to1$, and
$q(y)e_{\{y\},y}\le\kappa_C$ by the product identity.
Consequently the negative part vanishes and the positive
part has upper limit at most $2c\phi(1)\kappa_C$ after
scaling. Since the positive $\kappa_C$ are summable,
their supremum is attained if nonempty. This proves (3).
