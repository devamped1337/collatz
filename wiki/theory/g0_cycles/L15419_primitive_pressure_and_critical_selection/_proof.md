---
name: theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof
desc: |
  Backward windows count small denominators over all periods.
  The unrestricted crossing follows from relative cancellation.
  Superposed slot exchanges certify a primitive word by its
  denominator and give the subcritical lower bounds.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof

***

We prove [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]]. Use the card's
notation. Powers are retained unless the primitive restriction
is specified. Fixed positive constants may change between bounds.

## Counting across periods

For $1<x<\theta$ put $Y_x=(3-2^x)^{-1}$. Count negative shortcut
cycles of mean gap at most $x$, each once at its least period
and up to rotation. Among these cycles we have the bounds
$$
 \begin{array}{ll}
 b\mid B,\ (B,6)=1 & (1+Y_x)\exp(S(x)\lceil\log_3 B\rceil),\\
 b\le B            & (1+Y_x)\exp(S(x)\lceil2\log_3 B\rceil)
 \end{array}                                                        \tag{1}
$$
for integers $B\ge1$. No nonzero cycle has only even steps.
The odd-site magnitudes in backward order satisfy
$$
 3y_{i+1}=2^{e_i}y_i+1
$$
with $e_i$ the gap between these sites. Their denominators are
constant and prime to six by the fixed-point formula in
[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_proof|the cancellation proof]].

Let $\ell$ be the ceiling in (1). End a window of $\ell$ gaps
at a site where every preceding $j$ gaps sum to at most $xj$.
Indeed take a minimum of the cumulative sums of $e_i-x$ over
one period, including the endpoint. For earlier times add full
periods to reach this range. Each such addition can only
decrease the cumulative sum. Label the selected site $\ell$,
write $u=(e_0,\ldots,e_{\ell-1})$, and put $W=x\ell-\sum u\ge0$.
The $j$ gaps before site zero sum to at most $xj+W$. Iterating
from the infinite past gives
$$
 y_0\le2^W\sum_{j\ge0}2^{xj}3^{-j-1}=Y_x2^W .
$$
The initial term vanishes by periodicity and $2^x<3$.

In $3^\ell y_\ell$ the coefficient of $y_0$ is a power of two
and the remaining integer depends only on $u$. Thus $u$ fixes
$y_0$ modulo $3^\ell$. Clearing denominators, distinct starts
differ by at least $3^\ell/B$ in the first count and $3^\ell/B^2$
in the second. In each case this is at least one. A start
determines the forward cycle. So at most $(1+Y_x)2^W$ cycles
use $u$. Under independent geometric gaps on the positive
integers of parameter $1/x$, this word has probability
$$
 \exp\{-\ell S(x)+W\log(x/(x-1))\}.
$$
As $x<2$, this is at least $2^W e^{-\ell S(x)}$ for the
windows in question. Sum to get (1), even for windows longer
than a period or of length zero.

## The two scales of the count

Now take $x=K/r$ in a single row. From
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
$\theta r-K\ge \|r\theta\|\gg r^{-133/10}$. Consequently
$Y_x\ll r^{1+133/10}$ and
$$
 \log D=gr+\log(1-2^{K-\theta r})=gr+O(\log(2r)).
$$
A cycle has at most $K$ marks at length $K$, even if repeated.
By (1) with $B=b$, the number of words of denominator exactly
$b$ is at most $r^{O(1)} b^{S(x)/g}$. At $x=1$ this is immediate.
For $a=(\log b)/(gr)$, the total weight at $(K,b)$ is thus
at most a polynomial times the exponential of $r$ times
$$
 (1-a)(-\beta h(x-1))+a(S(x)-\beta h(x-1)+tg).                    \tag{2}
$$
There are $\exp(o(r))$ pairs, since $b\mid D\le3^r$ and
$\tau(n)\ll_\delta n^\delta$ for every $\delta>0$. For this
last bound, $j+1\le2^j\le p^{\delta j}$ outside finitely many
primes and the supremum of $(j+1)p^{-\delta j}$ is finite
at each remaining prime.

A separate argument controls the region near $x=1$ without this
divisor loss. In a nonconstant cycle every magnitude $y$ exceeds
one. A magnitude below one would strictly decrease at every
step along the negative orbit. Equality gives the fixed point.
For $z=y-1\ge1/b$ an odd step multiplies $z$ by $3/2$. An even
step has $z_i=2z_{i+1}+1\le(2+b)z_{i+1}$. Thus for $d=K-r>0$,
$$
 (3/2)^r\le(2+b)^d .                                              \tag{3}
$$
Fix any compact interval of negative $t$, and let $\tau_0$ be the
minimum $|t|$ there. Choose $\eta>0$ small enough that
$2S(1+\eta)/g<\tau_0/2$ and that (3) forces
$b\ge e^{c_1r/d}$ for $1\le d\le\eta r$, with fixed $c_1>0$.
Sum (1) for arbitrary denominators at $x=1+\eta$ over dyadic
shells starting at that bound. In $B\le b<2B$ the weight at
this $d$ is $O(r e^{-\beta h d} B^{-\tau_0/2})$, allowing
$K$ marks. Summing shells and then $d$ gives
$$
 \sum_{1\le K-r\le\eta r}\ \sum_w e^{-\beta h(K-r)}b^t
 \ll \sum_{1\le d\le\eta r}r e^{-\beta h d-c_1\tau_0 r/(2d)}
 \ll e^{-c\sqrt r}.                                               \tag{4}
$$
The last step uses the arithmetic-geometric mean inequality.

## Reduction and crossing

Since $S'(x)=\log(x/(x-1))$ is strictly decreasing from infinity,
$x_*$ is the unique maximizer of $S(x)-\beta h(x-1)$.
In particular $0<\zeta<S(x_*)/g<1$, the last inequality following
from $\theta<8/5$ and $S(8/5)<\log3$.
At $t=t_c$ equality to zero in (2) occurs only at $(x,a)=(1,0)$
and $(x_*,1)$. Outside fixed neighborhoods of those two points
the weight is exponentially small in $r$ by compactness, also for
$t$ sufficiently close to $t_c$. Use a first neighborhood inside
low and $x\le1+\eta$ of (4), and a second inside high and
$|x-x_*|<\xi$. Choose $\xi$ small enough to separate the rows from
the first neighborhood. This proves the low estimate, since the
constant word contributes exactly one and is imprimitive for $r>1$.
It also bounds the middle and the difference between the selected
rows and high by $O(e^{-cr})$ in absolute weight.

On the selected rows $x$ stays above one by a fixed margin and
$0<-t<S(x)/g-\nu$ for some fixed $\nu>0$ near $t_c$.
[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|L15418]] replaces the row average of
$b^t$ by $D^t M_{-t}(D)$ with relative error $O(e^{-cr^\alpha})$,
for either class. Starting at a minimum prefix height gives
a passing rotation, and the binomial mass at its mean is maximal.
Hence
$$
 \frac{e^{r S(x)}}{K(K+1)}\le\frac1K\binom Kr\le N_{r,K}
 \le\binom Kr\le e^{r S(x)}.
$$
There are at most $K e^{r S(x)/2}$ proper powers by summing over
repetition counts. Thus removing them changes the count by an
exponentially small relative amount on these rows. At
$K=\lfloor x_*r\rfloor$ the summand of $F_r(t)$ is at least
$r^{-C}e^{rg(t-t_c)}$, using $D\le3^r$ and $M_{-t}\ge1$.
Shrink the neighborhood of $t_c$ so this pays for the absolute
error between high and the selected rows. This proves the stated
relative estimate for high. At $t_c$, (4) and the middle estimate
give the same precision for $Z_r-1$ and $Z_r^{\rm pr}$, decreasing
$\alpha$ as necessary.

For $z=-t$ separated from $0,v$ in $(0,v)$ the local factor
at $p^k\parallel D$ is
$$
 1+(1-p^{-z})\sum_{i=1}^k p^{i(z-1)} .
$$
Its log and the derivative of its log with respect to $z$ are
nonnegative and $O(p^{v-1})$ by the geometric series and the fixed
margin below $v$. The $O(r)$ distinct primes of $D$ cost $O(r^v)$
in total by comparison with the first $O(r)$ integers. At $t_c$
the row count bound and $\log D=gr+O(\log r)$ therefore give
$\log A_r\le O(r^v)$. Differentiating $\log F_r$ averages the
row derivatives $gr+O(r^v)$ with positive weights. Together with
$A_r\ge r^{-C}$ this gives the unique local root of $F_r=1$ at
distance $O(r^{v-1})$ from $t_c$. The logarithm of high divided
by low differs from $\log F_r$ by $o(1)$ there uniformly, and has
derivative at least $(g-2\epsilon)r$ everywhere. Both sectors are
nonempty. The actual crossing is unique and within $o(1/r)$ of
the root. Integrating the derivative estimate proves the formula
on the card. If $\zeta<1/2$ take $v<1/2$, so
$r^{v-1}|\log A_r|\ll r^{2v-1}=o(1)$.

Outside any fixed neighborhood of $(x_*,1)$, the nonconstant
weight near criticality is $O(e^{-c\sqrt r})+O(e^{-c_2 r})$ by
(4) and (2). The constant $c$ can be fixed before choosing that
neighborhood. High for either class is at least
$r^{-C}\exp(-gc'\sqrt r)$ throughout $|t-t_c|\le c'/\sqrt r$.
Taking $gc'<c$ proves the two concentration assertions. At fixed
$t<t_c$ only $(1,0)$ gives equality in (2), proving the
subcritical upper bound on $\log Z_r^{\rm pr}$ by (4).

## A denominator that certifies the period

Adapt the [[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|slot exchanges of L14456]].
Use $P,A,Q,q_i$ from the card and number $Q$ blocks from zero.
Each has $s$ consecutive two-bit slots followed by $P-s$ ones.
Slot $i$ in block $j$ is $10$ if $q_i\mid j$ and $01$ otherwise.
Every block has length $A$ and weight $P$. Write $X=2^A$,
$Y=3^P$, $F_j=Y^j-X^j$, and $B_i=F_{q_i}/F_1$. Let $C_0$ be
the carry of the block with all slots $01$. The change in its
carry from exchanging slot $i$ is $c_i=-2^{2i-2}3^{P-i}$
independent of the other exchanges, since all slot weights stay
one. Geometric summation gives the magnitude
$$
 \frac{C}{F_Q}=\frac1{F_Q}\sum_{j=0}^{Q-1}X^jY^{Q-1-j}
 \left(C_0+\sum_{q_i\mid j}c_i\right)
 =\frac{C_0}{F_1}+\sum_i\frac{c_iY^{q_i-1}}{F_{q_i}} .
$$
Here $\gcd(F_u,F_v)=F_{\gcd(u,v)}$ by Euclidean reduction on
indices and coprimality of the bases. Thus the $B_i$ are pairwise
coprime. Clearing $F_1\prod B_i$ leaves a unit modulo each $B_i$,
since only term $i$ survives there and its coefficient has no
factors outside two and three. This proves both divisibilities
even when $F_1$ shares a prime with $B_i$. In particular
$\log b\le gP\sum_i q_i$.

A period $K'$ dividing $AQ$ has weight $r'=K'P/A$, and repetition
gives $b\mid 3^{r'}-2^{K'}$. Subtract the nearest multiple of
$(q_i A,q_i P)$ from $(K',r')$. Both relations hold modulo
$B_i$ with unit bases. If the residual pair is nonzero, the
coordinates have the same sign, with absolute values $k,\ell$
satisfying $\ell\le q_i P/2$. Then
$$
 B_i\mid 3^\ell-2^k,\qquad 0<3^\ell-2^k<Y^{q_i/2}<B_i,
$$
since $k/\ell=A/P<\theta$ and
$B_i>Y^{q_i-1}\ge Y^{q_i/2}$. This is impossible. Thus every
$q_i A$ divides $K'$, so $AQ\mid K'$. Take a passing rotation
of the resulting primitive word.

## Pressure and the primitive crossing

The upper pressure bound follows from (2). At $t\ge t_c$ take
$K=\lfloor x_*r\rfloor$. For fixed $0<\delta<g$, the count bound
at exact $b$ removes only an exponentially small fraction of
survivors by excluding $\log b\le(g-\delta)r$. Indeed its exponent
is at most $r(1-\delta/g)S(K/r)$ apart from $o(r)$. Removing
powers costs an exponentially small fraction too. On the remaining
words the $t\log b$ term differs from $tgr$ by at most
$|t|\delta r$. Let $\delta$ decrease to zero to get ordinary
convergence.

At fixed $t<t_c$, two distinct odd prime divisors $q_1,q_2$ of
$r$ with $P=r/(q_1q_2)\ge4$ give
$$
 r^{-1}\log Z_r^{\rm pr}(t)
 \ge -2\beta h/P-|t|g(1/q_1+1/q_2).
$$
For a prescribed tolerance, require each prime and the cofactor
to exceed a large fixed bound. Choose a finite list of eligible
primes with arbitrarily large reciprocal sum. Such lists exist
since the finite Euler product dominates the harmonic sum through
the largest prime when all smaller primes are included. In a full
period of the product of the list, the number of primes dividing
an integer has mean this reciprocal sum and variance at most
the mean by the Chinese remainder theorem. The fraction with
fewer than two hits is arbitrarily small by Chebyshev's inequality.
For the fixed list the error in this fraction on any interval
of length $N$ is $O(1/N)$ with a list-dependent constant. A
bounded cofactor excludes only finitely many horizons for that
list. This proves uniform density convergence. A growing interval
of length $o(r)$ contains a good horizon for any given tolerance.
Keep one for the lower bound, and use the pointwise upper bound
on the entire interval for the matching limit of the sum.

At $t_c-\delta$ formula (2) is strictly negative away from the
low sector, uniformly in those coordinates. Uniform density
convergence therefore forces primitive low to dominate in
uniform density. At $t_c-c'/\sqrt r$ high dominates for all large
$r$ by primitive concentration. The derivative bound for the
log ratio proves the stated existence and location.

Finally take the first $s$ odd primes for $q_i$, put
$L=\sum q_i$, and take $P=\lceil Qs/L\rceil$. Then
$L\ll s^2\log(2s)$ and $\log Q\asymp s\log(2s)$. Indeed the
exponent of each prime in $\binom{2n}n$ is at most
$\lfloor\log_p(2n)\rfloor$ by the factorial formula. Comparing
$(2n)^{\pi(2n)}$ with $4^n/(2n+1)$ gives
$\pi(2n)\gg n/\log(2n)$, hence $i\le q_i\ll i\log(2i)$.
For large $s$, $A=P+s<\theta P$. At $r=PQ$ we have
$$
 \log b\ll PL\ll sQ,\qquad K-r=sQ\asymp\sqrt{rsL}
 \ll\frac{\sqrt r(\log r)^{3/2}}{\log\log r}.
$$
This low word gives the asserted lower bound infinitely often
and ensures a crossing. High still dominates at $t_c-c'/\sqrt r$.
When $\zeta<1/2$ its log weight at $t_c$ is $O(r^v)$ with
$v<1/2$. Lowering the field by $CsQ/r$ subtracts at least
$(g-\epsilon)CsQ$ from that logarithm. The low word has log
weight at least $-C_2sQ$ throughout $|t-t_c|\le1$, with $C_2$
independent of $C$. Choose $C$ sufficiently large to get the
other bound on the primitive crossing.
