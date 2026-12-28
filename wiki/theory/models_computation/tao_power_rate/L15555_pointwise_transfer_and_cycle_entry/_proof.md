---
name: theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_proof
desc: |
  Two choices of height give a uniform contraction in the tail
  and the critical bound at crossings. A forward sum and a
  chain of doublings give opposite sources for the same equation.
tags: []
sources: []
created: 2026-12-26T11:41:02Z
updated: 2026-12-26T11:41:02Z
---

# theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_proof

***

For the [[theory/models_computation/tao_power_rate/L15555_pointwise_transfer_and_cycle_entry/_index|pointwise criteria]]
we work entirely at positive integers. Only the first
bound in (1) uses an occupation estimate. The last criterion
also uses blocks of simultaneous first visits.

## 1. Growth above a cutoff

Write $a(x)=1/2$ at even $x$ and $a(x)=3/2$ at odd $x$.
Then $w(x)=a(x)^s/\lambda$. The function
$\lambda=2^{-s}+(3/2)^s/3$ is strictly convex in $s$ and
equals one at $s=1,2$. Thus $0<\lambda<1$ and $d>0$.

Both branches satisfy $Tx+1/4=a(x)(x+1/2)$. For
$V(y)=k(y)/(y+1/2)^s$ it follows at every site with
$k(y)\ge Ak(y)$ that
$$
 \sum_{Tx=y} V(x)
  =\frac{\lambda Ak(y)}{(y+1/4)^s}
  \le \theta(y)V(y),\qquad
 \theta(y)=\lambda\left(\frac{y+1/2}{y+1/4}\right)^s.            \tag{2}
$$
At all sufficiently large sites $\theta(y)$ is at most
some fixed $\theta<1$. Hence each forward step ending there
with the inequality in force increases any positive $V$
by a factor at least $\theta^{-1}$. A cycle consisting of
such steps is impossible if $V$ is positive at one of its sites.

Every cycle contains an odd departure, and every odd
departure lands on a unit. Since $T$ preserves units, the
whole cycle consists of units. Likewise every positive start
reaches a unit, by initial halvings and at most one odd step.
An unbounded path cannot repeat a site and therefore escapes
every finite interval.

## 2. The maximum at crossings

On the escape in (1), keeping a single summand at each
step gives
$$
 k(y_n)\ge k(x)\lambda^{-n}(y_n/x)^s
       \prod_{\substack{0\le i<n\\ y_i\ {\rm odd}}}
           \left(1+\frac1{3y_i}\right)^{-s}.
$$
Use $\ln(1+t)\le t$ and
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150's elementary bound]]
$\sum_i1/y_i<200$ for unbounded orbits. This proves the
explicit lower bound in (1).

For the second part put $r=s+d$, so $(3/2)^r=3p$.
On an odd departure $z\to Tz$ the quotient $k(z)/(z+1)^r$
cannot decrease, since $Tz+1=3(z+1)/2$. On an even
departure it gains at least the factor
$$
      q\left(\frac{z+1}{z/2+1}\right)^r
             \ \longrightarrow\ q2^r=\frac{2^d}{\lambda}=3^d>1.
$$
There are infinitely many even departures. Each consecutive
odd step reduces by one the exponent of two dividing the
current site plus one. On escape, eventually every even
departure gives a gain bounded away from one. The quotient
starts positive and stays positive, so it tends to infinity.
This proves (1) even at exponent $s+d$.

For every $X>x$ take the first $y_n\ge X$. Then
$y_{n-1}<X\le y_n$ and $n$ tends to infinity with $X$.
Thus $k(y_n)/X^{s+d}$ tends to infinity. This contradicts
(M). The argument also applies after dropping any finite
initial part of the path if it leaves a positive starting
value and all the subsequent inequalities.

## 3. Fixed $s$ and the product on cycles

Suppose $k$ is positive on units, $k\ge Ak$ everywhere,
and (M) holds. Section 2 excludes escape. On a cycle $C$
multiply the inequalities $k(Tx)\ge w(x)k(x)$. At an odd
$v\in C$, the other predecessor $2Tv=3v+1$ is a unit
outside $C$, because $v$ is the unique cycle predecessor
of $Tv$. Its contribution makes one inequality strict.
All factors on $C$ are positive, giving $\prod_C w<1$.

Conversely suppose every start reaches a cycle with product
below one. For each unit $x$ define
$$
 \begin{aligned}
 W_n(x)&=\prod_{0\le i<n} w(T^i x),\\
 H_x(y)&=\sum_{\substack{n\ge0\\T^n x=y}} W_n(x),\\
 D_x(y)&=\sum_{\substack{a\ge1\\2^a x=y}} q^{-a}.
 \end{aligned}                                                    \tag{3}
$$
The empty product is one. The tail of the forward sum
splits into geometric series by successive laps of the
reached cycle. In particular $\sum_y H_x(y)/y^s$ is finite
for each $x$. Also
$$
             \sum_y D_x(y)/y^s=x^{-s}\sum_{a\ge1}\lambda^a.
$$
Removing the last step in $H_x$ and halving once on the
chain in $D_x$ gives
$$
       H_x-AH_x={\bf1}_{\{x\}},\qquad
       D_x-AD_x=-{\bf1}_{\{x\}}.                                 \tag{4}
$$
Indeed $AD_x$ has term $q q^{-a}$ at $2^{a-1}x$ for
$a\ge1$, including one at $x$.

Write $B_x=\sum_y(H_x(y)+D_x(y))/y^s$. Taking
$$
     k=\sum_{x\ {\rm unit}}\frac{2^{-x}}{1+B_x}(H_x+D_x)
$$
gives a summable quotient $k(y)/y^s$ by nonnegativity.
Thus $k$ is finite at every site. It is positive on every
unit by the empty products. Equation (4) gives $k=Ak$.
A summable quotient is bounded. A bounded quotient gives
(M) since $Tx\le(3X+1)/2$ at a crossing. This proves
all fixed-parameter equivalences.

At $s=3/2$ we have $\lambda^2=(2+\sqrt3)/4$. The condition
$\theta(y)<1$ from (2) becomes
$$
     (4+2\sqrt3)(2y+1)^3<(4y+1)^3 .
$$
The ratio $(4y+1)/(2y+1)$ increases. At eleven,
$45^3-4\cdot23^3=42457>0$ and
$42457^2-12\cdot23^6=26166181>0$. Thus (2) excludes cycles
entirely above ten under the weakened hypotheses.
Section 2 still excludes escape. The paths
$$
 \begin{aligned}
 7&\to11\to17\to26\to13\to20\to10\to5\to8\to4\to2\to1,\\
 9&\to14\to7,\qquad 6\to3\to5
 \end{aligned}
$$
cover the starts through ten. Conversely the cycle of one
has product $3pq\le3/4<1$. If every start reaches one the
construction above applies even with the equation imposed
everywhere.

## 4. Propagating a polynomial lower bound

Use [[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
with $\epsilon=1/8$, and let $c_0>0$ denote its exponent
$c$. Put
$$
 g=\log_4(4/3),\qquad b=\frac{c_0 g}{2(1+g)}.
$$
Assume condition 2 of the logarithmic criterion. For a
large unit $y$ choose $j=\lfloor\log_4 y\rfloor$,
$h=2j$, and $X=2^h/3^j\asymp y^g$.
The time condition of L13805 is automatic. One of its
intervals has a good integer $N$, since its length is at
least $X^{7/8}$ and the exceptional count is at most its
length times $X^{-c_0}$. Taking dilation exponent zero gives
$$
 (y-1/2)X<N<yX,\qquad
 T^h(N+i)=y\quad(0\le i\le X^{c_0},\ i\in\mathbb Z).
$$
Here $N\asymp y^{1+g}$, so $N^b\ll y^{c_0 g/2}<X^{c_0}$
for sufficiently large $y$, with room for the implied constant.
Choose $x$ in $[N,N+N^b]$ with $k(x)\ge c x^{-m}$.

For each inverse step from $z$ to $z'$ we have
$z'+1\ge(2/3)(z+1)$. Along the path from $x$ to $y$
every site plus one is therefore at least
$$
 (2/3)^{2j}(y+1)\ge y^{1-\log_2(3/2)}.
$$
This tends to infinity, so the inequality applies throughout.
It gives
$$
       k(y)\ge \min(q,3p)^h c x^{-m}\gg y^{-M}
$$
for some fixed $M\ge0$, since $h=O(\ln y)$ and $x$ is
at most a fixed power of $y$.

## 5. Time to a cycle

Choose an integer $Y$ large enough that $k\ge Ak$,
$\theta(y)\le\theta<1$ for $y\ge Y$, and the last lower
bound holds there on units. Section 2 excludes escape,
and (2) excludes cycles contained in $[Y,\infty)$.
Hence every start visits $[1,Y)$.

Take a unit $x\ge Y$ and let $n$ be its first entry time
into $[1,Y)$. Its last site $T^{n-1}x$ before entry belongs
to the finite preimage of that interval. Therefore
$$
     1\gg V(T^{n-1}x)\ge \theta^{-(n-1)}V(x)
                  \gg \theta^{-(n-1)}x^{-M-s}.
$$
This gives $n=O(\ln(2x))$. A nonunit reaches a unit of size
at most $2x$ within $1+\log_2 x$ steps. The finitely many
starts in $[1,Y)$ all eventually cycle, so a uniform constant
covers their remaining times and there are only finitely
many cycles.

Conversely let $t(x)\le C\ln(2x)$ be the time to enter one
of finitely many cycles. As $s$ tends to two from below,
$\lambda\to1$. At two, the product of the weights around
a cycle is the square of its slope product. The affine
composition around a lap has positive offset from at least
one odd step and fixes a positive site. Thus its slope is
less than one. By continuity and finiteness we may choose
$1<s<2$ with all cycle weight products below one and
$$
                  s-C\ln(1/\lambda)>1.                          \tag{5}
$$

Use (3) for this $s$. The affine offsets are nonnegative,
so $W_n(x)\le\lambda^{-n}(T^n x/x)^s$. Through first entry
we get
$$
 \sum_{n=0}^{t(x)}\frac{W_n(x)}{(T^n x)^s}
   \le x^{-s}\sum_{n=0}^{t(x)}\lambda^{-n}
   \ll x^{-s+C\ln(1/\lambda)} .
$$
After entry, geometric summation on each cycle costs a
bounded multiple of the entry term, uniformly over the
finitely many possible entry sites. By (5) and the sum
for $D_x$, now $\sum_{x\ {\rm unit}} B_x<\infty$.
We may therefore use $k=\sum_{x\ {\rm unit}}(H_x+D_x)$.
It solves the equality, has summable quotient, and is at
least one on the units. This proves condition 3. It implies
condition 2 because the units have bounded gaps and a
summable quotient gives (M).
