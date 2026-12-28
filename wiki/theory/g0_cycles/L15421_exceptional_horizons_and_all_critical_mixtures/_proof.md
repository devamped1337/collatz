---
name: theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_proof
desc: |
  Compare two inverse temperatures, force simultaneous prime
  divisibility, and tune one length by a common multiplier.
  The order of each projected group controls the other lengths.
  A short inclusion-exclusion argument supplies the multiplier.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_proof

***

We prove [[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_index|L15421]]. Work with
$A_r=F_r(t_c)$ in [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]].
For a prime power $p^b$ and $0<z<1$, write
$$
 L_z(p^b)=\log\left(1+(1-p^{-z})\sum_{i=1}^b p^{i(z-1)}\right).
$$
This is zero for $b=0$ and comparable to $p^{z-1}$ uniformly
over $b\ge1$ for fixed $z$. Its sum over the prime powers in
$D=3^r-2^K$ is $\log M_z(D)$.

## Necessary form of the limits

Take $\beta_1<\beta_2$ in $I$. Then $x_*=\theta$,
$z_1>z_2$, and $\lambda_1>\lambda_2>0$ where
$\lambda_i=S'(\theta)-\beta_i h$. Suppose
$c_r(\beta_2)\le1-\delta$ along a sequence for some $\delta>0$.
By L15419, $A_r(\beta_2)\gg_\delta1$. Use a common small
$\xi$ to select rows. At least one row with
$K=\lfloor\theta r\rfloor-j$ has summand
$\gg_\delta(1+j)^{-2}$, since the latter weights are summable.
Put $s=\theta r-K$, $U_s=-\log(1-2^{-s})$, and
$W_i=z_i U_s+\log M_{z_i}(D)$. By the
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_proof|ballot estimate and exact row formula]],
the summand at $\beta_i$ is
$u(K,r)\exp(W_i-\lambda_i s)$. Hence
$$
 W_2\ge\tfrac32\log r+\lambda_2 s-C_\delta\log(2+s).
$$
For $j=0$ one has $s<1$, and convexity of the log moment
with value zero at zero gives $W_1\ge (z_1/z_2)W_2$.
The ratio of summands is therefore at least a positive power
of $r$. For $j\ge1$, $U_s$ is bounded and for each fixed $B_0$
we have $W_1\ge B_0 W_2-O_{B_0}(1)$. Indeed the local log ratio
at a hit grows at least as a constant times $p^{z_1-z_2}$,
and every fixed prime costs boundedly. Take
$B_0>2+\lambda_1/\lambda_2$. Then
$W_1-W_2-(\lambda_1-\lambda_2)s$ is at least a positive multiple
of $\log r$ plus a positive multiple of $s$ less
$O_\delta(\log(2+s))$. This absorbs even the factor $(1+j)^2$.
Thus for fixed $\beta_1<\beta_2$ in $I$ and $\delta>0$, some
$\kappa>0$ gives the following for all sufficiently large $r$,
by the reduction at $\beta_1$,
$$
 c_r(\beta_2)\le1-\delta\quad\Longrightarrow\quad
 c_r(\beta_1)\ll_{\delta,\beta_1,\beta_2}r^{-\kappa}.
$$

Pass to a subsequence with convergence on a countable dense
subset of $I$. Take the cut to be the supremum of the left endpoint together
with the dense points whose limits are below one.
For a point strictly to the left, some larger point in the dense
subset has limit below one, forcing limit zero. For a point
strictly to the right, some smaller point in the dense subset
has positive limit, excluding any subsequence bounded away
from one. Extract once more at an interior cut. This proves
necessity. Conditional on a nonconstant word, L15419 gives
concentration at $(\theta,g)$, proving the mixture assertion.

## Forcing exceptional horizons

Assume (1) on the card from here on. Use all the primes counted
there and take $L$ the least common multiple of their predecessors.
Each prime power in $L$ is at most $CX$, so
$$
 \log L\ll X^\gamma\log X .
$$
Whenever $r,K$ are positive multiples of $L$ with $K<\theta r$,
each chosen prime divides $D$. Thus
$$
 \log M_z(D)\gg\sum_{p\ {\rm chosen}}p^{z-1}\ge X^{z-o(1)}.      \tag{2}
$$

We use polynomial discrepancy for the rotation by $\theta$ on
any $N$ consecutive integers. Pigeonholing gives a reduced
$a/q$ with $q\le\lfloor\sqrt N\rfloor$ and
$|q\theta-a|\le1/\lfloor\sqrt N\rfloor$.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
gives $q\gg N^{5/133}$. Each block of $q$ consecutive points,
measured from its actual start, lies within $O(N^{-1/2})$ of
a translated $q$-grid, point by point after permutation.
Including the leftover block gives normalized interval error
$O(q^{-1}+N^{-1/2}+q/N)=O(N^{-\kappa})$ for some $\kappa>0$.

Choose $a/z<b<1/\gamma$ and $X=(\log R)^b$ so $L=R^{o(1)}$.
For $x_*<\theta$ take every multiple $r$ of $L$ in $(R,2R]$ and
$K$ the nearest multiple of $L$ to $x_*r$. The entropy exponent
at the interior maximum loses $O(L^2/r)$ after multiplication
by $r$. For $x_*=\theta$ take $r=Lm$ with
$\{\theta m\}\in[1/(4L),1/(2L)]$. The discrepancy bound gives
$\gg R/L^2$ choices. Then $K=\lfloor\theta r\rfloor$ is a
multiple of $L$ with $1/4\le\theta r-K\le1/2$. The exponent
loses $O(1)$ by bounded first derivative, including the case
$S'(\theta)=\beta h$. In both cases these rows are selected.
The count lower bound of the [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof|pressure proof]]
and $D\le3^r$ give a term at least $r^{-C} M_z(D)$. By (2)
its logarithm exceeds $2(\log R)^a$ for large $R$. L15419
transfers this to the two asserted inequalities and to fluid
concentration. Here the relative error on $\log A_r$ in the
field formula suffices even when $z\ge1/2$.

For $\beta\in I$, require both Haar exponents of
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]] to vanish modulo $L$. This costs
probability $L^{-2}$ and forces (2) for $M_0$. The rest of the
zeroth term in $A$ is bounded below uniformly in $U$. Take
$X=t^b$ with $1/z<b<1/(a\gamma)$. Then (2) dominates $t$,
while $2\log L\ll t^{1/a}$. This proves the tail lower bound
and the infinite positive moments.

## Preparing one large row

For the rest of the proof fix $\beta\in I$ and a target
$T\in(0,\infty)$ for $A_r$. Put $\lambda=S'(\theta)-\beta h$.
For primes $p>3$ let $d_p$ be the order of the subgroup generated
by two and three modulo $p$, and put
$$
 n_p(b)=d_p/\gcd(d_p,b),\qquad
 H(y)=\max_{1\le l\le y}\ \sum_{d_p\mid l}p^{z-1}.
$$
By cyclicity of the units modulo $p$, the subgroup generated
by $2^b,3^b$ has order $n_p(b)$. For fixed $0<w<1/2$,
$$
 \sum_{p>3}\frac{p^{w-1}}{n_p(b)}
 \ll_w \sum_{a\mid b} a^{2w-1}\sum_{n\ge1} n^{2w-2}
 \ll_w \tau(b).                                                   \tag{3}
$$
Indeed at most $O(m)$ primes have $d_p=m$ since they divide
$3^m-1$. Their $i$th smallest member is at least $1+im$ as
$m\mid p-1$, so their total weight is $O_w(m^{2w-1})$.
Write $m=an$ with $a=\gcd(m,b)$, then sum.

By (3) at $w=z$ and the divisor bound, $H(y)=y^{o(1)}$.
Conversely use the preceding $L$ with
$X=(\log y/(\log\log y)^2)^{1/\gamma}$. Then $L\le y$ for
large $y$, so $H(y)\ge(\log y)^{z/\gamma-o(1)}$.
Put $\rho=1/100$. There are arbitrarily large $y$ with
$$
 H(y^{1+\rho})\le H(y)^{1+2\rho}.
$$
Otherwise iteration would make $\log H(y)/\log y$ unbounded
along a sequence. Use these $y$, write $H=H(y)$, and let $l$
attain the maximum. Since $z>\log\theta/g>2/5$ and
$\gamma\le0.2961$, eventually $\log y\le H^{3/4}$. Set
$$
 Z=y^\rho,\qquad B=y^{\log\log y},\qquad R_0=e^{cH}.
$$
Here $c>0$ will be small and fixed. In particular $\log B=o(H)$.

Choose $v$ uniformly among integers in $(R_0,2R_0]$ subject to
$$
 l\mid v,\quad l\mid u=\lfloor\theta v\rfloor,\qquad
 1/B\le s=\theta v-u\le2/B.                                     \tag{4}
$$
The event has probability $(1+o(1))/(Bl^2)$. For every fixed
$C>0$ and all $m\le B^C$, the pair $(v/l,u/l)$ is conditionally
uniform modulo $m$ up to relative error $o(1)$ at every residue
pair. Indeed fix the two classes of $(v,u)$ modulo $lm$.
On the specified progression for $v$, the fractional part of
$\theta v/(lm)$ must belong to one interval of length $1/(Blm)$.
The discrepancy on $\asymp R_0/(lm)$ terms is $o(1/(Blm))$
uniformly. Take $m=1$ for the event probability and divide.

Let $M$ be the sum of local logs $L_z$ at primes $3<p\le Z$
in $3^v-2^u$. For some fixed $c_0>0$, with conditional
probability $1-o(1)$,
$$
 c_0 H\le M\le H^{9/5}.                                         \tag{5}
$$
Every prime with $d_p\mid l$ is forced. The weight of those
above $Z$ is $O(Z^{z-w}\tau(l))=o(1)$ by (3) for $z<w<1/2$.
This proves the lower bound. The probability of a hit at $p\le Z$
is at most $2/n_p(l)$ by the image of the uniform pair under
$(a,b)\mapsto3^{la}2^{-lb}$ and the relative error in (4).
Grouping by $n=n_p(l)$ gives
$$
 \mathbb E M\ll\sum_{n\le Z}\frac{H(y^{1+\rho})}{n}
 \ll H^{1+2\rho}\log y\le H^{1.77},
$$
since $d_p\mid nl\le y^{1+\rho}$. Markov's inequality gives (5),
with the smaller exponent leaving a fixed margin.

## Uniform control of competing lengths

Allow all integers $B\le q\le BH^2$ whose prime factors exceed
$Z$. Put $r=qv$, $K_*=qu$, $S_0=qs=\theta r-K_*$, so
$1\le S_0\le2H^2$. At $p\le Z$ with $p>3$ raising units to $q$
is bijective modulo every $p^a$, since $\gcd(q,p(p-1))=1$.
Thus the small-prime log $M$ at $K_*$ is unchanged.

For a deterministic such $q$, write $D_{q,j}=3^{qv}-2^{qu-j}$
at a valid row $r\le qu-j<\theta r$ and set it to one otherwise.
For integer $j\ne0$ put
$$
 T_j=\sum_{\substack{3<p\le Z\\p\mid D_{q,j}}}p^{z-1}.
$$
For every fixed positive integer $k$, uniformly in $q,j$,
$$
 \mathbb E T_j^k\ll_k |j|^{kz}.                                  \tag{6}
$$
Indeed a hit requires $3^{qv}2^{-qu}=2^{-j}\pmod p$.
With $n=n_p(lq)$, raising to $n$ gives
$p\mid2^{|j|n}-1$. For fixed $n$ these $O(|j|n)$ possible
primes are $1\bmod n$, of total weight
$O_z(|j|^z n^{2z-1})$ by ordering them as for (3).

For an ordered list $p_i$ of $k$ such primes, repeats allowed,
put $n_i=n_{p_i}(lq)$ and $N=\operatorname{lcm}_i n_i$.
Dropping row validity can only enlarge the simultaneous event.
On a uniform pair $(a,b)\bmod N$, the map with components
$3^{lqa}2^{-lqb}\bmod p_i$ is a homomorphism. Its image order
is divisible by every $n_i$ because the projections are onto the
respective subgroups. A prescribed target thus costs at most
$1/N$. Here $N\le Z^k$, so (4) makes the conditional cost at
most $2/N$. This proves (6) since
$$
 \sum_{n_1,\ldots,n_k\ge1}
 \frac{\prod_i n_i^{2z-1}}{\operatorname{lcm}(n_1,\ldots,n_k)}
 <\infty .
$$
In the Euler product, local terms at prime $p$ with maximum
exponent $e\ge1$ sum to at most $(e+1)^k p^{-e(2-2z)}$,
and $2-2z>1$.

Fix $C_3>4/\lambda$ and a small constant $\eta>0$. Except
with conditional probability $O(H^{-10})$ for each fixed $q$,
$$
 T_j\le
 \begin{cases}
 \eta H&-C_3H^{9/5}\le j<0,\\
 \eta(H+j)&j>0 .
 \end{cases}                                                     \tag{7}
$$
For $0<|j|\le C_3H^{9/5}$ the Markov bound per offset is
$O_k(H^{-k(1-9z/5)})$ by (6). Beyond this range sum
$O_k(j^{-k(1-z)})$ over positive $j$. Take $k$ sufficiently
large and fixed, using $9z/5<1$.

## Primes beyond the cutoff

We need an absolute $o(1)$ error in the log at the chosen row,
whose ordinary offset can grow. For each deterministic eligible
$q$, except with probability $O(H^{-10})$, **every** valid row
satisfies
$$
 \sum_{\substack{p>Z\\p\mid D_{q,j}}}p^{z-1}
 \ll (1+S_0+j)H^{-4}.                                           \tag{8}
$$
To see this, first restrict to $Z<p\le B^C$ for a fixed large
$C$. At each deterministic $j$ the probability bound
$2/n_p(lq)$ still follows from (4). Thus the expected weight
is $O(Z^{z-w}\tau(lq))=O(y^{-c_2})$ by (3), with $z<w<1/2$
and some $c_2>0$. Indeed $\tau(l)\le y^{o(1)}$ and $q$ has
at most $\log(BH^2)/\log Z=O(\log\log y)$ prime factors with
multiplicity, so $\tau(q)\le2^{O(\log\log y)}$. Test the weight
against $(1+\max(j,0))H^{-4}$ and sum the Markov bounds for
$-2H^2\le j\le4qR_0$. The loss
$O(H^4(H^2+\log(qR_0)))=y^{o(1)}$ is harmless.

For $p>B^C$ first average over uniform $r\in(qR_0,2qR_0]$.
Requiring $q\mid r$ and (4) on $v=r/q$ costs
$O(qBl^2)\le B^4$. At a fixed ordinary offset
$a=\lfloor\theta r\rfloor-K\ge0$ the conditional expected weight
is therefore $O(B^{4+C(z-1/2)})$ by the
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|fixed-offset estimate of L15420]].
Choose $C$ so the exponent is below $-1$. Test against
$(1+a)H^{-4}$ and sum over $0\le a\le4qR_0$, losing
$O(H^4\log(qR_0))$. Only after these two unions identify the
same row in the two bounds. It has
$a=\lfloor S_0\rfloor+j\le S_0+j$, and
$\max(j,0)\le S_0+j$. This proves (8), in particular a log
error $O(H^{-2})$ at $j=0$.

There are at most $BH^2+1$ multipliers. The expected number
failing (7) or (8) is $O(BH^{-8})$. Thus a proportion $1-o(1)$
of conditioned $v$ satisfy (5) and have at most $BH^{-5}$
bad multipliers. This uses no independence across multipliers.

## Finding an integer in the tuning interval

Every interval of length $X\gg B/H$ contains
$\gg X/\log y$ integers with no prime factor at most $Z$.
Here is a proof uniform in the location of the interval.

For primes $p\le Z$,
$\sum(\log p)/p\le2\log Z$ by taking logs of
$\lfloor Z\rfloor!$ and using $\lfloor Z/p\rfloor\ge Z/(2p)$.
Compare $\prod_{p\le Z}(1-1/p)^{-1}$ with the corresponding
product at exponent $1+1/\log Z$. The difference of logs is
at most $2\sum_{p\le Z}(\log p)/(p\log Z)\le4$ by differentiation.
The latter product is at most $1+\log Z$ by the integral bound
on the series of all positive integers. Hence
$$
 \prod_{p\le Z}(1-1/p)\gg1/\log Z,\qquad
 \sum_{p\le Z}1/p\le\log\log Z+O(1).
$$
Use inclusion-exclusion through an odd integer
$k=20\log\log y+O(1)$ for a lower bound. Replacing multiples
counts by $X/d$ costs at most $O(Z^k)$ in total because the
squarefree products are distinct and at most $Z^k$.
In the main term the omitted elementary symmetric sums are
bounded in absolute value after division by $X$ by
$$
 \sum_{i>k}(\log\log Z+O(1))^i/i!=o(1/\log y),
$$
by $i!\ge(i/e)^i$ and the ratio of consecutive terms. Since
$Z^k=B^{1/5+o(1)}$, this proves the required count.

Fix a conditioned $v$ satisfying both good conclusions. For
good $q$ with $S_0\to\infty$ the log of the summand at $K_*$
is
$$
 M+\log(d_*qs)-\lambda qs-\tfrac32\log(qv)+o(1),\qquad
 d_*=(m\theta^{3/2}\sqrt{2\pi p_0q_0})^{-1},                      \tag{9}
$$
where $m,p_0,q_0$ are from [[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]].
Indeed $S_0\le2H^2<(\log K_*)^3$ eventually,
$K_*/r\to\theta$, and $V(S_0)=S_0/m+O(1)$. Now use the
local ballot and row formulas with (8).

As a function of real $q$ the main part in (9) has derivative
$-\lambda s-1/(2q)$. Choose $c$ in $R_0=e^{cH}$ with
$3c/2<c_0/2$. The constants in the lower bound of (5) depend
only on $z$. Since $\log(qv)=cH+o(H)$ uniformly, the main
part equals $\log T$ at a point $q_*$ with
$$
 c_3H\le q_*s\le (C_3/2)H^{9/5}
$$
for a sufficiently small fixed $c_3>0$. Test the endpoints
using (5) and $\lambda c_3<c_0/4$. This range lies strictly
inside $[B,BH^2]$ in the $q$ coordinate. Over
$[q_*,q_*+4B/H]$ the main part changes by $O(1/H)$, and $qs$
moves through an interval of length between $4/H$ and $8/H$.
It contains a subinterval giving $\{qs\}\ge1/H$ of length
$\gg B/H$ in the $q$ coordinate. The count just proved gives
$\gg B/(H\log y)$ eligible integers, more than $BH^{-5}$.
Choose a good one. Its distinguished term tends to $T$.

Every other selected row has height $h'=S_0+j\ge1/H$ and
$j\ne0$, with $j\ge-\lfloor S_0\rfloor\ge-C_3 H^{9/5}$.
By (7) and (8),
$$
 \log M_z(D_{q,j})\le C_z\eta(H+h')+O_z((1+h')H^{-4}).
$$
Choose $\eta$ in (7) with $C_z\eta<\min(\lambda/4,3c/4)$.
The polynomial ballot bound and $(1-2^{-h'})^{-z}\ll H^z$
give a total contribution from these rows of at most
$$
 O\left(r^{-3/2}H^C e^{C_z\eta H}
 \sum_{j\ge-\lfloor S_0\rfloor}
 (1+S_0+j)^C e^{-\lambda(S_0+j)/2}\right)=o(1).
$$
The shifted sum is bounded independently of the fractional
part. This proves $A_r\to T$ and $c_r(\beta)\to(1+T)^{-1}$.
The relative approximation row by row in the
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof|proof of L15419]] and the total estimate
for $Z_r-1$ show that the distinguished row carries all but
$o(1)$ of the nonconstant probability. It has
$S_0\gg H\gg\log r$.

## Counting and simultaneous realization

All errors tend to zero uniformly in the good choices at a
fixed target. There are $\gg R_0/(Bl^2)$ choices of $v$, and
each output $r$ has at most $BH^2+1$ representations.
The outputs lie between $R_0$ and $2R_0 BH^2$. Since
$\log(BH^2)=o(\log R_0)$, one of the $O(\log(2BH^2))$ dyadic
intervals covering the range has $R^{1-o(1)}$ distinct outputs
in $(R,2R]$. This proves the count at each fixed interior target.

To obtain the same sets of horizons for an entire step, choose
$a_n=\beta_0$ for an interior cut, otherwise take $a_n\in I$
approaching the desired endpoint. Take $p_n=p$ for an interior
mass and otherwise choose $0<p_n<1$ tending to $p$. For an
endpoint cut simply take $p_n=1/2$. At stage $n$ use the fixed
target $T=(1-p_n)/p_n$ at $a_n$. Choose $R_n>2R_{n-1}$ large
enough for at least $R_n^{1-1/n}$ outputs satisfying
$$
 |c_r(a_n)-p_n|\le\min(1/n,p_n/2,(1-p_n)/2).
$$
For the first $n$ points of the chosen dense set unequal to
$a_n$, also take the scale large enough that the ordering
implication forces mass below $1/n$ on the left and above
$1-1/n$ on the right. On the left use the deficit $(1-p_n)/2$
at $a_n$. On the right use the contrapositive with deficit $1/n$
and the lower bound $p_n/2$ at $a_n$. All these requirements
are finite at each stage.

Every selection of one horizon from each set now converges on
the dense points away from the cut and at the cut when interior.
The initial comparison fills the remaining points of $I$.
Since this holds for every selection, the error at any fixed
$\beta$ tends to zero uniformly over the chosen finite sets.
For an interior cut and interior mass the target stays fixed
throughout, so the one-row conclusion above still applies.
