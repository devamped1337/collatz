---
name: theory/g2_divergence/L16071_even_steps_in_clusters/_proof
desc: |
  Align the starting dates of the covering intervals.
  Weights with rounded exponents let one cancel a band of
  coefficients on a nonintegral grid. The first nonzero
  coefficient controls the sign. Sum the local counts in
  disjoint windows.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16071_even_steps_in_clusters/_proof

***

We prove [[theory/g2_divergence/L16071_even_steps_in_clusters/_index|L16071]]
directly. We adapt the weighted polynomial construction in the
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof|seed lemma of L13718]]
to wider intervals. We give the construction and all estimates
here. The only numerical facts about $\alpha=\log_2 3$ we need are
$1.58<\alpha<1.585$, by $2^{158}<3^{100}$ and $3^{200}<2^{317}$.
All logs below are binary.

## 1. An identity and a common grid

Write $x=a/q$ in lowest terms with $a,q$ positive and $q$ odd.
Use $Y_i=q(T^i x+1)$, keeping $q$ fixed even if the denominator
reduces. The integer $qT^i x$ has the parity of the reduced
numerator. At an odd departure $Y_{i+1}=3Y_i/2$, and at an
even departure $Y_{i+1}=(Y_i+q)/2$.

For $N$ steps let $p_0<\dots<p_{e-1}$ be the even departure dates,
starting the clock at zero. With $z=2/3$, we have
$$
 a+q+q\sum_{j<e}3^j z^{p_j}
 =2^N 3^{-(N-e)}Y_N \in 2^N\mathbb Z_{(2)} .
 \tag{1}
$$
Here $\mathbb Z_{(2)}$ consists of rationals with odd denominator.
Indeed, multiplying $Y_i$ by $2^i3^{-(i-E_i)}$ gives a quantity
unchanged at odd departures. At date $p_j$ it increases by
$q\,2^{p_j}3^{-(p_j-j)}$.

Let $N\ge2^{100}$ and $H=\max(a,q)$. Suppose the $p_j$ lie in
$\rho$ intervals, each of $\ell$ consecutive dates beginning
at a date $\sigma_u$ between 0 and $N-1$. Assume
$$
 \rho\le\frac{\log N}{8},\qquad
 \max(e,\ell)\le\frac{N}{50000\cdot64^\rho}.
 \tag{2}
$$
We show $\log H>N/7$.

Take the vectors of fractional parts of $(50 i\sigma_u/N)_u$
for the integers $0\le i\le64^\rho$. Split each coordinate
into 64 equal half-open intervals. Two vectors are in the
same box. Their positive index difference $k$ satisfies
$1\le k\le64^\rho$, with every $50k\sigma_u/N$ at distance
less than $1/64$ from an integer. Take $k=1$ if $\rho=0$.
Set
$$
 m=50k,\qquad h=N/m,\qquad R=\lceil h(1/64+1/1000)+1\rceil.
$$
Then $h\ge N^{1/4}/50>2^{19}$ and $e,\ell\le h/1000$.
For each $p_j$ choose a covering interval and use the nearest
integer $l_j$ to its $\sigma_u/h$. It lies between 0 and $m$.
The errors of at most $\ell-1$ dates within the interval,
less than $h/64$ for its start, and less than one for rounding
give
$$
 p_j=\lfloor h l_j\rfloor+d_j,\qquad |d_j|\le R .
$$

## 2. Weighted coefficients

Put $W_i=z^{\lfloor hi\rfloor}$ for $i\ge0$,
$Z=6^R(a+q)$, and
$$
 S(X)=\sum_{i=0}^m s_i W_i X^i,\qquad
 s_i=\sum_{j:\,l_j=i}6^R3^j z^{d_j}.
$$
Each summand is $2^{R+d_j}3^{R+j-d_j}$, a positive integer
at most $3^{2R+j}$. Thus $\sum_i s_i\le 3^{2R+e}$ and
(1) gives $Z+qS(1)\in2^N\mathbb Z_{(2)}$.

The product rule for the weights is
$$
 2 W_i W_j/W_{i+j}\in\{2,3\},
 \tag{3}
$$
since adding two floors differs from flooring the sum by
zero or minus one. Let $J=3^{2R+e+2}$, $K=J^8$. We have
$$
 \frac{\log J}h
 \le\alpha\left(\frac2{64}+\frac3{1000}+\frac6h\right)
 <\frac1{18}.
 \tag{4}
$$
Indeed $R\le h(1/64+1/1000)+2$, and one may use $h>2^{19}$
on the right.

Put $D=\lfloor53m/100\rfloor$. For each vector of integers
$0\le c_i\le K$ for $0\le i\le D$, form
$$
 A(X)=2\sum_{i=0}^D c_i W_i X^i.
$$
By a weighted coefficient of degree $u$ we mean the coefficient
of $X^u$ divided by $W_u$. By (3) every weighted coefficient
of $SA$ is an integer between zero and
$3K\sum_i s_i<JK$. The coefficients in degrees $D+1$ through
$m-1$ therefore take at most $(JK)^{m-D-1}$ joint values.
There are more vectors since
$$
 8(D+1)>8(0.53)m>9(0.47)m>9(m-D-1).
$$
Subtract a colliding pair of vectors. Use $A$ for the resulting
nonzero polynomial with $|c_i|\le K$. Let $B$ be the part
of $SA$ through degree $D$. Then $SA-B$ has no term below
degree $m$, and all weighted coefficients of $B$ are integers
of magnitude at most $JK$.

## 3. One integer with incompatible size bounds

Set $P=ZA+qB$. The identity
$$
 P(1)=(Z+qS(1))A(1)-q(SA-B)(1)
$$
gives $P(1)\in2^N\mathbb Z_{(2)}$. For the second term
this uses (3) and $\lfloor hu\rfloor\ge N$ at $u\ge m$.
The denominator of $P(1)$ divides $3^{\lfloor hD\rfloor}$.

Let $v$ be the least index with $c_v\ne0$. The first nonzero
weighted coefficient of $P$ is at $v$ and equals
$2c_v(Z+q s_0)$, of magnitude at least $2Z$ by positivity.
All weighted coefficients have magnitude at most
$2ZK+qJK\le2ZJK$. For each $i\ge1$,
$W_{v+i}/W_v\le(3/2)2^{-(\alpha-1)hi}$. Consequently
$$
 \sum_{i\ge1}\frac{W_{v+i}}{W_v}
 \le 3\cdot2^{-0.58h},\qquad
 2JK\sum_{i\ge1}\frac{W_{v+i}}{W_v}
 <6\cdot 2^{-0.08h}<1
$$
by (4). The leading term dominates, so $P(1)\ne0$.
Also $\sum_{i\ge0}W_i<2$ and $6^R\le J$. We obtain
$$
 2^N\le3^{\lfloor hD\rfloor}|P(1)|
 \le3^{hD}\,4ZJK\le3^{hD}\,8J^{10}H .
$$
The first inequality holds because the middle expression
with the floor is the absolute value of a nonzero integer
divisible by $2^N$. Taking logarithms gives
$$
 \frac{\log H}N
 \ge 1-1.585\cdot0.53-\frac{10}{18\cdot50}-\frac3{2^{100}}
 >\frac17 .
$$
This proves the cluster alternative, including the empty
set of even dates.

## 4. Counts in one window

Assume now $\log H\le N/7$ with $N\ge2^{100}$. Take a
one-date interval for each even departure. If
$e\le(\log N)/8$, then (2) holds since
$$
 \frac{N}{50000\cdot64^e}\ge\frac{N^{1/4}}{50000}
 >\frac{\log N}{8}>1 .
$$
For the strict comparison, $2^{u/4}/u$ increases for $u\ge100$
by differentiation, and $8\cdot2^{25}>50000\cdot100$.
This contradicts Section 3, proving $E_N(x)>(\log N)/8$.

A gap means a maximal consecutive string of even departures
in the given window. For $0<c\le1/8$, if
$e\le N^{1-6c}/50000$ there must be more than $c\log N$ gaps.
Indeed take one interval per gap with common length the
largest gap length, at most $e$. At most $c\log N$ gaps
would imply (2).

## 5. Summing the windows

Let $U=\max(2^{98},\lceil8\log(a+q)\rceil)$,
$u=\log U$, $l=\log 6$, and $L_t=\log\max(1,t)$.
For integer $s\ge U$ the initial height of the shifted
orbit satisfies
$$
 \log H(T^s x)\le\log Y_s\le\log(a+q)+(\alpha-1)s
 \le(1/8+\alpha-1)s<5s/7.
$$
Here $H$ uses reduced fractions. Before reduction both
numerator and denominator are at most $Y_s$, and the
recurrence in Section 1 gives $Y_{i+1}\le3Y_i/2$.
Also $5s\ge2^{100}$. Section 4 therefore applies to each
window of length $5s$ beginning at date $s$.

For $t\ge U$, write $M=\lfloor(L_t-u)/l\rfloor$ and
$s_j=6^j U$. The $M$ windows from $s_j$ through $6s_j-1$
for $0\le j<M$ are disjoint and finish before $t$. Thus
$$
 \begin{aligned}
 E_t(x)&\ge\frac18\sum_{j<M}\log(5s_j)\\
 &=\frac{(u+lM)^2-u^2}{16l}+
   \frac M8(\log5-l/2)
 \ge\frac{\max(L_t-l,0)^2-u^2}{16l}.
 \end{aligned}
$$
This uses $25>6$ and $u+lM>L_t-l$. For $t<U$ the last
expression is negative. The limit inferior follows by
division, and $16l<42$ since $6^8<2^{21}$.
Under the additional small-count hypothesis on each window,
Section 4 gives more than $c\sum_{j<M}\log(5s_j)$ window
gaps for $M\ge1$. Each of the $M-1$ interior boundaries
can merge at most two adjacent gaps, losing at most one
in the count. Extending the union to the full prefix
cannot merge distinct gaps.

## 6. Waiting times

The count tends to infinity. At the date $\tau_j$ of the
$j$th even departure exactly $j-1$ earlier dates are even.
Inverting the last bound of Section 5 gives the first
waiting-time estimate.

For integer $x=n$, an odd run starting at value $y$ has
length $v_2(y+1)\le\log(y+1)$. Along this run $\log(y+1)$
increases by $\alpha-1$ per step, and the subsequent even
step can only decrease it. Thus its value at the beginning
of the next run is at most $\alpha$ times its initial value.
Allow runs of length zero between successive even departures
or before the first one. The $j$ runs before $\tau_j$ have
total length at most $\log(n+1)\sum_{i=0}^{j-1}\alpha^i$.
Adding the $j-1$ intervening even steps proves the second
estimate.
