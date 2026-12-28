---
name: theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_proof
desc: |
  Group centered digits into intervals for an upper bound.
  Force activity near each large mark by varying the exponent
  of three. A cover selected by departure mass gives the reverse
  bound and reciprocal moments along prime directions.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|L15407]].
Use the pair estimates, excursion bound, and metric of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Sections 1–3]].
The [elementary bounds](active_windows.md) use neither arithmetic
hypothesis. The reverse covering bound and the reciprocal moments
use the [local packing estimate](digit_packing.md) under the
finite-place rational Subspace Theorem, or its explicit version
as a separate hypothesis. Use binary logarithms unless written
$\ln$. Write $L(q)=\psi(0,q)$, with $h(q)$ the binary logarithm
of the larger of the absolute numerator and positive denominator
in lowest terms.

## 1. A finite expansion and its cost

For $q\ne0$ in $\mathbb Z[1/3]$ use the centered representative
modulo $4^i$ in $[-4^i/2,4^i/2)$ and put
$$
 u_i=4^{-i}[3^i q]^\pm_{4^i},\qquad
 c_i=4u_{i+1}-3u_i,\qquad S(q)=\{i\ge0:c_i\ne0\}.
$$
The reduction uses the inverse of the odd denominator. Successive
reductions agree modulo $4^i$ after multiplying the first by
three, so $c_i$ is integral with $|c_i|\le3$. Put
$x_i=(3/4)^i q-u_i$. Then $x_0=q$, $c_i=3x_i-4x_{i+1}$, and
$x_i=0$ as soon as $3^iq$ is integral and $|(3/4)^iq|<1/2$.
Consequently
$$
 q=\frac13\sum_i c_i(4/3)^i,\qquad
 1+\max S(q)\asymp1+h(q).
 \tag{1}
$$
For the reverse height estimate, ending at $j$ gives a denominator
dividing $3^{j+1}$ and a numerator over that denominator of
magnitude at most $3\cdot4^{j+1}$ by summing the powers.

Charge an integer interval $[u,v]$ in the nonnegative integers
$\sqrt{v-u+1+\sqrt{v+1}}$. Denote by $\mathcal H_Y(q)$ the
least total charge of a cover of $S(q)\cap[0,Y]$ and by
$\mathcal H(q)$ the full cost. One may trim to the outer marks
and merge overlaps, since neither operation increases total cost.
The total length covered bounds the number of marks, so
$\sqrt{\#(S(q)\cap[0,Y])}\le\mathcal H_Y(q)$.

Split (1) by a minimizing disjoint cover. Each interval
contributes $(4/3)^u r$ with $h(r)\ll v-u+1$ by the same
geometric estimate. The first $2u$ parities agree for this
translation. At that date restart with displacement $3^{J-u}r$
where $J\sim\mathrm{Bin}(2u,1/2)$. Its mean distance is at most
$$
 O\left(\mathbb E\sqrt{v-u+1+|J-u|}\right)
 \ll\sqrt{v-u+1+\sqrt{v+1}}
$$
by (3) of L15406 and Jensen's inequality. Summing by the
triangle inequality gives $L(q)\ll\mathcal H(q)$.

For integer $k$ of large height $h$, $u_i$ is the centered
fractional part of $k(3/4)^i$. If $c_i\ne0$ then
$\max(|u_i|,|u_{i+1}|)\ge1/7$. Thus any cover by $m$ intervals
of length $\sqrt h$ of the indices where $|u_i|\ge1/8$ covers
the marks after enlargement by one on the left. Trim to the
marks, whose indices are $O(h)$. Each resulting charge is
$O(h^{1/4})$, giving $L(k)\ll m h^{1/4}$. The sufficient spacing
condition is proved in [the elementary argument](active_windows.md).

## 2. Forcing activity near a digit

Fix distinct odd primes $p_1,\ldots,p_k$ and put
$C=\sum_i\log p_i$. For exponents in a cube of $M$ consecutive
integers in each direction write $q_e=q\prod_i p_i^{e_i}$,
requiring every $q_e\in\mathbb Z[1/3]$. If a finite interval
$I\subset[0,\infty)$ meets every $S(q_e)$ and $I^+$ enlarges it
by $10CM$ at each end, use
$$
 \sum_e\#(S(q_e)\cap I^+)^{-k}\le U(M).
 \tag{2}
$$
The [packing proof](digit_packing.md) supplies $U(M)=M^{o(1)}$
uniformly for fixed primes under the rational Subspace Theorem.
Alternatively assume (2) with $U(M)\ll E(M)^{O(1)}$ as specified
on the card. In either case take an increasing majorant at least
$\log^2(2+M)$, with the same type of bound. We allow it to
depend on the fixed prime list and to cover the single prime
three as well. Both bounds persist under fixed powers and
arguments bounded by a fixed power of $M$, since
$E(M^c)\le E(M)^{O_c(1)}$ for $c\ge1$.

Let $j\in S(q)$ be large and put $R=\lfloor\sqrt j\rfloor$.
For every $-R\le B\le0$, $S(3^B q)$ meets $I=[j-6R,j+1]$.
Otherwise the recurrence with zero digits gives
$|u_i(3^Bq)|\le(3/4)^{6R}/2$ for $i=j,j+1$. Multiplying by
$3^{-B}$ recovers $u_i(q)$ modulo one and makes both original
magnitudes less than $1/7$, since $3(3/4)^6<1$.
This contradicts $c_j(q)\ne0$. Use (2) for the prime three and
$M=R+1$. By Cauchy–Schwarz there are $\gg R^2/U(R+1)$ marked
pairs $(B,l)$ with $l\in I^+$. Choose $i=l$ or $l+1$ with
$|u_i(3^Bq)|\ge1/7$. At most two choices of $l$ give each
$(B,i)$.

For Haar $x$ and each such $(B,i)$ the count event
$J_{2i}(x)=i+B$ has probability $\gg1/R$ by Stirling's formula
in a fixed central window. Put $h_0=\lceil C_0\log j\rceil$.
Outside probability $O(j^{-3})$ both tracks $x,x+q$ have prefix
offsets at most $j^6$ up to $3j$, and all length $h_0$ blocks
of the first row have at most $0.55h_0$ odd steps there, by
their mean offsets, binomial tails, and a union bound for large
$C_0$. If the $h_0$ dates just before $2i$ were inactive, both
counts at $2i$ would coincide and the prefix numerators would
satisfy
$$
 3^{i+B}q+P_{x+q}-P_x=0\bmod 4^i,\qquad
 4^{-i}|P_{x+q}-P_x|\le2j^6 2^{-h_0}3^{0.55h_0}<1/7.
$$
Indeed the numerator difference multiplies by three or one on
each common parity. This contradicts the chosen residue magnitude.
For fixed $i$ the count events are disjoint in $B$. Sum their
probabilities and charge each active date at most $h_0+1$ times.
For $I_j=[2j-C_1R,2j+C_1R]$ with fixed large $C_1$ this gives
$$
 \sum_{t\in I_j}\Pr(t\text{ active})\gg R/U(R+1)^{O(1)} .
 \tag{3}
$$

## 3. Covering by departure mass

Write $p_s=\Pr(\text{departure from zero at }s)$ and
$\mu=\sum_s p_s\delta_s$. Its mass is $L(q)$. Every active
date belongs to an excursion from zero, so the uniform excursion
tail from L15406 gives
$$
 \Pr(t\text{ active})\ll\sum_{s\le t}\frac{p_s}{\sqrt{t-s+1}} .
$$
Sum on $I_j$, grouping $s$ by distance from $2j$ with radii
$r_b=2^b(4C_1R)$ from $b=0$ through the first $r_b\ge4j+4C_1R$.
The sum of the kernel on $I_j$ for fixed $s$ is $O(\sqrt R)$
inside the first radius and $O(R/\sqrt{r_b})$ in subsequent
shells. The left side of (3) is therefore at most
$$
 O\left(R\sum_b\frac{\mu([2j-r_b,2j+r_b])}{\sqrt{r_b}}\right).
$$
Thus for each large mark $j\le Y$ some $K_j=[2j-r,2j+r]$ has
$r\ge\sqrt{j+1}$ and $\mu(K_j)\gg\sqrt r/U(Y)^{O(1)}$,
absorbing the logarithmic number of shells.

Select disjoint $K_j$ greedily in decreasing order of radius.
The triples of those selected cover every center. Divide by two,
round outwards, and trim at zero. Each resulting interval has
charge $O(\sqrt r)$ since $\sqrt{j+r}=O(r)$. Add boundedly many
initial marks at a cost absorbed by $L(q)\ge1$. This proves
$$
 \mathcal H_Y(q)\ll U(Y)^{O(1)}L(q).
 \tag{4}
$$
Take $Y=\max(2,\max S(q))$. Any cover pays at least
$(1+\max S(q))^{1/4}$ at the last mark. This gives the
lower power $1/4$ up to the stated loss by (1). For $q=(4/3)^j$
the first $2j$ steps agree, and (3) of L15406 bounds
$\mathbb E L(3^{J-j})\ll(1+j)^{1/4}$ for
$J\sim\mathrm{Bin}(2j,1/2)$. This proves sharpness in the power.

## 4. Several prime directions

For $v_2(q)\le1$, every $q_e$ with $0\le e_i<M$ has a mark at
zero by the residue modulo four. Use $I=\{0\}$ in (2) and the
lower and upper estimates on $\mathcal H_Y$ at $Y=10CM$ to get
$$
 \sum_{0\le e_1,\ldots,e_k<M}L(q_e)^{-2k}
       \ll U(10CM)^{O(1)} .
 \tag{5}
$$
For $q=4^u q_*$ with $v_2(q_*)\le1$ the first $2u$ steps
agree for every translation in the cube. Restart with
$3^J q_*\prod_i p_i^{e_i}$ for $J\sim\mathrm{Bin}(2u,1/2)$.
Convexity of $x^{-2k}$ and uniformity in the common multiplier
give (5) for arbitrary $q$.

For $0<\alpha<1/2$ at most $M^{2k\alpha+o(1)}$ terms in this cube
have $L(q_e)\le M^\alpha$ by (5). For $q=1$ take every exponent
at most $cM^{2\alpha}$ for small $c$ to match this power by the
pair bound. For powers of two, binomial restart and convexity give
$$
 \sum_{r=0}^{M-1}L(2^r)^{-2}
 \le\sum_{b=0}^{M-1}L(3^b)^{-2}
      \sum_{r=b}^\infty2^{-r}\binom rb
 =2\sum_{b=0}^{M-1}L(3^b)^{-2}.
$$
Thus at most $M^{2\alpha+o(1)}$ of these $r$ have
$L(2^r)\le M^\alpha$. Again $r\le cM^{2\alpha}$ gives the
matching power by the pair bound.

Finally suppose $p_1=3$. Among
$q=\pm2^n3^b\prod_{i=2}^kp_i^{e_i}$ with $n,e_i\ge0$ and $b$
integral, $L(q)\le X$ forces all exponents to have magnitude
at most $X^{4+o(1)}$ by (4) and (1). For each fixed $n$ and
sign, start $b$ at the lower end of the range and use (5) on
a cube covering it and the other odd exponents. At most
$X^{2k+o(1)}$ satisfy the bound for each $n$ and sign.
Conversely the numbers
$$
 (4/3)^u 3^v\prod_{i=2}^k p_i^{e_i},
 \qquad 0\le u\le cX^4,\quad 0\le v,e_i\le cX^2
$$
are distinct by unique factorization. After $2u$ steps the
exponent of three becomes $v+J-u$ and the power of four disappears.
The pair bound and concavity give distance
$O_{\mathcal P}(\sqrt{1+kcX^2+\sqrt c X^2})$ for the fixed
prime set $\mathcal P$. Take $c$ small. This proves the exponent
$2k+4$.

## 5. The domain of finite translation length

For $q\in\mathbb Z_2\setminus\mathbb Z[1/3]$ the same prefix
description and wait probabilities apply. The intercept is now
binary integral. At a tie it cannot vanish, since (1) of L15406
would express $q$ as an integer divided by a power of three.
Hence each next move occurs almost surely, and the embedded
simple walk returns to zero infinitely often. By the departure
drift and monotone convergence the limit of the absolute gap
means is infinite. This identifies the full domain of finite
translation length.
