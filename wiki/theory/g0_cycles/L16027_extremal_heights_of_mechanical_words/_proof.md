---
name: theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/_proof
desc: |
  Pair each phase in a block of q terms with a grid cell.
  The variation on enlarged cells bounds every block error.
  Sum over nested segments from the heavier end, then use
  two rational approximations and a rotation of the odd gaps.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/_proof

***

We prove [[theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/_index|L16027]]
directly. The variation estimate includes shifts in both directions.
The cycle argument works on all traversals, including repetitions.

## 1. Normalizing the sums

Let $\alpha>1$, $\beta>0$, $K\ge1$ and $A$ be as in the
statement, with $K,A$ integers. Write
$\theta=A/K$, $\lambda=\log_\alpha\beta$, $\delta=A-K\lambda\ne0$,
$D=\alpha^A-\beta^K$, and $X_0=1/|\alpha^\theta-\beta|$.
For $0\le j<K$ put $w_j=\alpha^{j\delta/K}$, and define
$$
 g^-(x)=\alpha^{-\{x\}},\qquad g^+(x)=\alpha^{\{-x\}},
 \qquad W=\sum_{j=0}^{K-1}w_j .
$$
Since $\theta-\lambda=\delta/K$, the $j$th terms of $N_L,N_U$
are $\beta^{K-1}w_jg^-(j\theta)$ and
$\beta^{K-1}w_jg^+(j\theta)$ respectively. This uses
$\lceil x\rceil=x+\{-x\}$ also at integral $x$.
The ratio of the weights is $\alpha^\theta/\beta\ne1$. Thus
$$
 \beta^{K-1}W=\frac{\alpha^A-\beta^K}{\alpha^\theta-\beta}
             =|D|X_0 ,
$$
where the two differences have the same sign. Division gives (a).
The ranges of $g^-$ and $g^+$ are $(1/\alpha,1]$ and $[1,\alpha)$.
Both equal one precisely at integers. For either weighted mean
to equal one, all $j\theta$ must be integers by positivity.
For $K>1$ take $j=1$, and for $K=1$ divisibility is automatic.
Conversely $K\mid A$ makes all the phases integral.

## 2. Means and variations

Fix a sign, and write $g=g^\pm$. On $(0,1)$ the two functions
are $\alpha^{-x}$ and $\alpha^{1-x}$, and both take value one
at the endpoints. Integration gives
$$
 \mu^-=\frac{1-\alpha^{-1}}{\ln\alpha},\qquad
 \mu^+=\frac{\alpha-1}{\ln\alpha}.
$$
Write $\operatorname{Var}_I(g)$ for the supremum over partitions
of a closed interval $I$ of the sum of absolute changes along
the partition. It is additive on adjacent intervals. Indeed
inserting the shared endpoint cannot lower a partition sum,
and partitions on the two parts can be joined.

Over $[0,1]$ each function decreases in the interior and jumps
at one end. Its variation is twice its range width, as seen by
taking interior points arbitrarily close to the jump. Thus
$$
 V^-=2(1-\alpha^{-1}),\qquad V^+=2(\alpha-1).
$$
These variations hold on every $[x,x+1]$. Reduce $x$ modulo one,
split at one, and translate the second part back by one.
Since each mean lies in the closure of the range,
$|g(x)-\mu|\le V/2$ for the chosen sign.

## 3. A block with arbitrary starting phase

Let $p/q$ be reduced, $q\ge1$. Put $\varepsilon=\theta-p/q$,
$c=q^2|\varepsilon|$, and $n_c=\max(1,\lceil c\rceil)$.
For every real $x$ we show
$$
 \left|\sum_{i=0}^{q-1}g(x+i\theta)-q\mu\right|\le n_c V .
 \tag{1}
$$
For $0\le i<q$, let $m(i)$ be the representative of $ip\bmod q$
in $\{0,\ldots,q-1\}$. These representatives occur once each.
By periodicity $g(x+i\theta)=g(z_i)$, where
$z_i=x+m(i)/q+i\varepsilon$ and $|i\varepsilon|<n_c/q$.

Write $u_m=x+m/q$ for every integer $m$. When
$\varepsilon\ge0$, set $I_m=[u_m,u_{m+1}]$ and
$J_m=[u_m,u_{m+n_c}]$. When $\varepsilon<0$, set
$I_m=[u_{m-1},u_m]$ and $J_m=[u_{m-n_c},u_m]$.
In either case $I_m\subseteq J_m$ and $z_i\in J_m$ for
$m=m(i)$. In particular, for negative displacement we only
use $u_m-n_c/q<z_i\le u_m$. The reference cell $I_m$ need
not contain $z_i$.

The $q$ reference cells with $0\le m<q$ cover one period with
overlap only at endpoints. Each $q\int_{I_m}g$ is a cell mean,
so
$$
 \left|g(z_i)-q\int_{I_{m(i)}}g\right|
 \le\operatorname{Var}_{J_{m(i)}}(g).
$$
Each $J_m$ consists of $n_c$ consecutive reference cells.
In the sum over $m=0,\ldots,q-1$, each cell modulo a period
contributes exactly $n_c$ times, counting multiplicities even
if $n_c>q$. Additivity gives (1).

## 4. Weighting contiguous segments

Any contiguous segment of $r$ terms can be divided into
$\lfloor r/q\rfloor$ blocks of length $q$ and fewer than $q$
remaining terms. By (1) and Section 2 the sum of $g(j\theta)-\mu$
on this segment has absolute value at most
$$
 V\left(\frac{r n_c}{q}+\frac q2\right).
$$
Order the weights from largest to smallest as $v_1,\ldots,v_K$,
and put $v_{K+1}=0$. The weights are monotone in $j$, so the
first $r$ terms in this order are a contiguous segment of the
original list. Write $S_r$ for their centered sum. Expanding
each weight into successive differences gives
$$
 W(Q^\pm-\mu^\pm)=\sum_{r=1}^K(v_r-v_{r+1})S_r.
$$
The differences are nonnegative, have sum $v_1$, and have
$r$-weighted sum $W$. Hence
$$
 |Q^\pm-\mu^\pm|
 \le V^\pm\left(\frac{n_c}q+\frac{q\max_j w_j}{2W}\right)
 \le V^\pm\left(\frac{n_c}q+\frac{q\alpha^{|\delta|}}{2K}\right).
 \tag{2}
$$
The last step uses $W\ge K\min_j w_j$ and the ratio
$\max_j w_j/\min_j w_j=\alpha^{|\delta|(K-1)/K}$.
Finally
$$
 c\le q^2|\lambda-p/q|+q^2|\delta|/K,
 \tag{3}
$$
so $|\lambda-p/q|\le1/q^2$ and $K\ge q^2|\delta|$ give $n_c\le2$.

## 5. Uniform limits and a rational obstruction

For irrational $\lambda$ and an integer $N\ge1$, two of the
$N+1$ fractional parts $\{i\lambda\}$, $0\le i\le N$, fall in
the same one of $N$ equal half-open cells. Their difference gives
integers $p',q'$ with $1\le q'\le N$ and $|q'\lambda-p'|<1/N$.
After reduction the fraction $p/q=p'/q'$ thus satisfies
$|\lambda-p/q|<1/(Nq')\le1/q^2$. The denominators so obtained
are unbounded, since the approximants tend to an irrational
number and a bounded interval contains only finitely many
fractions with bounded denominators.

Fix $C>0$ and one such $p/q$. For every $K\ge Cq^2$ and all
admissible $A$ with $0<|\delta|\le C$, (2) and (3) give
$$
 |Q^\pm-\mu^\pm|\le V^\pm\left(\frac2q+\frac{q\alpha^C}{2K}\right).
$$
Taking the upper limit of the supremum as $K\to\infty$
gives at most $2V^\pm/q$. Let $q$ tend to infinity through
these approximants. This proves (c) for both signs.

For comparison take $\alpha=4$, $\beta=2$, $K$ odd, and
$A=(K+1)/2$. Then $\lambda=\delta=1/2$ and
$j\theta=j/2+j/(2K)$. The products $w_jg^-(j\theta)$ are
one for even $j$ and $1/2$ for odd $j$, while
$W=1/(2^{1/K}-1)$. Thus
$$
 Q^-=\frac{3K+1}{4}(2^{1/K}-1)
 \longrightarrow\frac34\ln2 < \frac{3}{8\ln2}=\mu^-.
$$
The strict inequality follows from $\ln2<7/10$, also certified
below.

## 6. Two effective estimates

For $\alpha=2$ and $\beta=3$, $\lambda=\log_2 3$ is irrational
by parity of the powers, $V^-=1$, and
$\mu^-=1/(2\ln2)$, $\mu^+=1/\ln2$. For $x=2,3$, put
$t=(x-1)/(x+1)$ and $L(x)=2\sum_{i=0}^{31}t^{2i+1}/(2i+1)$.
Integrating the geometric series for $2/(1-t^2)$ and bounding
the omitted denominators below by $65$ gives
$$
 0<\ln x-L(x)\le \frac{2t^{65}}{65(1-t^2)} .
$$
Substitution, dividing opposite endpoints for the ratio, gives
$$
 1.584962500721156<\lambda<1.584962500721157,\qquad
 0.6931471805<\ln2<0.7,\qquad \mu^-<0.721347521 .
$$

Assume $0<|\delta|<\lambda$. For $K\ge K_0$, (3) gives
$c\le q|q\lambda-p|+q^2\lambda/K_0$. The table bounds
this expression by $b$ and
$0.721347521+1/q+3q/(2K_0)$ by $B$, both strictly.
Both fractions $p/q$ are reduced. All entries follow by
rational arithmetic from the displayed intervals.

| $K_0$ | $p$ | $q$ | $b$ | $B$ |
| ---: | ---: | ---: | ---: | ---: |
| $10^6$ | 1054 | 665 | 0.743 | 0.72385 |
| $10^{10}$ | 50508 | 31867 | 0.495 | 0.72139 |

In either row $n_c=1$ and $2^{|\delta|}<3$. Thus (2) gives
$Q^-<B$ throughout the indicated range.

## 7. Rational cycles and sharpness

Take $1\le K\le A$. Use $\sigma=\operatorname{sgn}(2^A-3^K)$
and the map $x\mapsto x/2$ for even numerator,
$x\mapsto(3x+\sigma)/2$ for odd numerator, on rationals with
odd denominator. Read a positive cycle from an odd site $x$
over $A$ steps with $K$ odd sites, counting repetitions.
Write $0=E_0<E_1<\dots<E_{K-1}<E_K=A$ for the odd dates
including the return. Composition gives
$$
 2^A x=3^Kx+\sigma\sum_{j=0}^{K-1}3^{K-1-j}2^{E_j},
 \qquad x=\frac{\sum_{j=0}^{K-1}3^{K-1-j}2^{E_j}}{|D|}.
 \tag{4}
$$
Extend $E_{j+K}=E_j+A$, so $H_j=KE_j-Aj$ is periodic.
At a maximum $H_m$, the odd dates relative to $E_m$ satisfy
$K(E_{m+j}-E_m)\le Aj$, so each is at most
$\lfloor j\theta\rfloor$. All coefficients in (4) are positive.
The site there is at most $N_L/|D|$. At a minimum of $H$ the
same calculation gives dates at least $\lceil j\theta\rceil$
and a site at least $N_U/|D|$. No even site minimizes the
whole cycle, since its successor is smaller.

These bounds are attained together by the dates
$E_j=\lfloor j\theta\rfloor$, whose gaps are positive.
Indeed their rotated dates are
$\lfloor j\theta+\{m\theta\}\rfloor$, always between the
floor and ceiling. To see directly that the word is realized,
for each rotation of its binary word take the sum in (4) over
the one positions of that rotation, divided by $|D|$.
The denominator is odd and the numerator has parity equal
to the initial bit. Moving an initial zero to the end halves
this value. Moving an initial one to the end removes
$3^{K-1}$ from the sum, multiplies the rest by $3/2$,
and adds $2^{A-1}$. The new value is therefore
$(3x+\sigma)/2$, since $\sigma|D|=2^A-3^K$.
This gives an actual closed positive traversal.

On $3^K<2^A<3^{K+1}$ with $K\ge10^6$ we have $\sigma=1$,
$0<\delta<\lambda$, and $X_0=1/(2^{A/K}-3)$.
By Section 6, every such traversal has minimum
at most $N_L/D<0.72385\,X_0$, and under the same cell condition
with $K\ge10^{10}$ the bound is $0.72139\,X_0$.
For $A=\lceil K\lambda\rceil$ we have $0<\delta<1<\lambda$
for every $K$. On the mechanical traversals just constructed,
the minimum divided by $X_0$ tends to $1/(2\ln2)$ by (c).
Thus no smaller constant works for all sufficiently large
$K$ in this cell.

On $3^{K-1}<2^A<3^K$ we have $\sigma=-1$ and
$-\lambda<\delta<0$. Sections 6 and 7 give the same two
bounds under their respective size conditions for this map,
now with $X_0=1/(3-2^{A/K})$.
