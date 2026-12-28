---
name: theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_proof
desc: |
  Pair neighboring blocks at a fixed count grid. Average
  the oscillation of the resulting density, and force ones
  after the cut to translate the source class. Keeping the
  forcing cost inside the sum permits all precisions at once.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_proof

***

For [[theory/models_computation/tao_power_rate/L15476_uniform_rows_below_half_entropy/_index|L15476]]. Use the
[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_index|two tests of L15477]]
with the stated Subspace Theorem hypothesis throughout.

## 1. Grouping the bits

The function $h(p)/p$ decreases from infinity to zero, with
derivative $\ln(1-p)/p^2$. Its value at $1/3$ is
$3\ln3-2\ln2<2\ln3$. In particular $p_2<1/3$.

First consider the supremum norm. Group adjacent blocks of
$B$ bits in pairs to form words of length $L=2B$. The label
$D$ of each word reveals its two counts $r_1,r_2$. Conditional
on the labels, all blocks are independent and uniform at their
counts. Write $N_j=\binom B{r_j}$ and $r=r_1+r_2$.

Take one group for each block. For group $j$ let its block vary
and freeze the other at a fixed word of the required count.
Write $C(w)=\sum_i3^{i-1}2^{L-s_i}$ using the one positions
within a word. Counts fix the multiplier of the second block.
Thus $C(w)$ is the sum of the two group numerators less the
all-frozen numerator. All three words have the same count $r$.

Writing $H$ for entropy in nats, each group satisfies

$$
 \mathbb E\ln N_j=B h(p)-H(r_j)\ge B h(p)-\ln(B+1)
                 >2Bp\ln3=\mathbb E r\ln3
$$

for sufficiently large $B$, uniformly on $I$. The identity
follows from the chain rule for the bits and their count.
For the full word,

$$
 \mathbb E\frac{3^r}{N_1N_2}
  =\left(\sum_{i=0}^B(3p)^i q^{B-i}\right)^2
  \le (B+1)^2\max(3p,q)^{2B}<1
$$

for large $B$, again uniformly. By continuity over the compact
family of label laws the strict test persists at a power $v>1$.

At $p=1/4$ both tests hold for $B\ge258$. In the full word test
$(B+1)(3/4)^B$ decreases there and is less than one already at
$B=16$. For the two groups add an independent uniform variable
on $(-1/2,1/2)$ to the binomial count. The resulting differential
entropy equals $H(r_j)$ since the intervals have length one and
disjoint interiors. Nonnegative relative entropy against the
normal density of the same mean and variance bounds it by

$$
 \tfrac12\ln(2\pi e(3B/16+1/12)).
$$

The required comparison is with $B\ln(256/243)/4$ since
$h(1/4)-(\ln3)/2=\ln(256/243)/4$. At $B=258$ use

$$
 (256/243)^{129}>
  2\cdot(22/7)\cdot(68/25)\cdot(3\cdot258/16+1/12).
$$

Here $22/7-\pi=\int_0^1 x^4(1-x)^4/(1+x^2)\,dx>0$ by division,
and the exponential series through degree five with the remainder
at most $7/(6\cdot6!)$ gives $e<68/25$. The derivative of the
entropy bound is at most $1/(2B)$, whereas
$\ln(256/243)/4>13/1024$. This proves the claim.

## 2. The smaller bias range

For the Wiener bound take $B$ adjacent blocks of length $B$
as one word of length $L=B^2$, revealing all $B$ counts in
the label. Assign successive blocks to whichever of two groups
has smaller product of choice counts so far, breaking ties in
favor of the first group. Let $N_u$ now denote the final product
for group $u$, and $r$ the total count. At each stage the log
products differ by at most $B\ln2$ by induction. For either group,

$$
 \begin{aligned}
 \mathbb E(3^r/N_u)
 &\le 2^{B/2}\left(\sum_{j=0}^B
             \sqrt{\binom Bj}(3p)^j q^{B-j}\right)^B\\
 &\le \big[2(B+1)(q^2+9p^2)^B\big]^{B/2}.
 \end{aligned}
$$

The second line uses Cauchy–Schwarz. Since $q^2+9p^2<1$ on
$(0,1/5)$, this bound is less than one for all sufficiently
large $B$, uniformly on the compact interval in that range.
Freezing all blocks of the opposite group again gives the
numerator decomposition in §1.

## 3. Conditional regularity

Given the infinite label sequence let $f$ be the density of
the offset $Y$. By L15477(b) it exists and is continuous almost
surely. In §1 we have
$\sup_{p\in I}\mathbb E_p\|f\|_\infty^v<\infty$ for a fixed $v>1$.
This holds also in §2 by the full word test there, since
$3^r/(N_1N_2)\le3^r/N_1$.

Let $W_d(f)$ sum the absolute Fourier coefficients at character
orders greater than $3^d$. Let $\omega_d(f)$ denote the largest
oscillation within any one coset modulo $3^d$. By L15477(a) and
Cauchy–Schwarz,

$$
 \sup_{p\in I}\mathbb E_p W_d(f)^\alpha\ll_A(1+d)^{-A}                \tag{3}
$$

for some $0<\alpha<1$ in §1 and for $\alpha=1$ in §2. Indeed
each group satisfies the strict power test, by differentiation
at zero in §1 and directly in §2. Its law on label sequences
has a fixed finite alphabet at each date. The probabilities
are positive and vary in a compact set. The absolute tail of
the convolution is bounded by the geometric mean of the two
squared Fourier tails. Raise to $\alpha$ and apply Cauchy–Schwarz
also to the label expectation.

In §1 use $\omega_d(f)\le2\min(W_d(f),\|f\|_\infty)$ and
interpolate by Hölder with weights $(v-1)/(v-\alpha)$ and
$(1-\alpha)/(v-\alpha)$. Since $A$ is arbitrary, this gives
the same rapid estimate for $\mathbb E_p\omega_d(f)$.

Now let $a=m\bmod L$ with $0\le a<L$. Reveal the first $a$
bits separately and use these labels of whole words from then
on. Keep $f$ for the density conditional on this enlarged
record. The prefix contributes a translation and a scaling
$3^s2^{-a}$ where $s$ is its count. Thus the supremum norm
grows by a factor $3^s$. At depths $d\ge s$ the oscillation
is at most $3^s$ times the old oscillation at depth $d-s$.
The absolute tail transforms by the same factor and shift
since every character has $3^s$ preimages under multiplication
by $3^s$. For $d<s$ use the full norms, adding the constant
character in (3). Since $s<L$ the rapid estimates persist.

Let $J$ be the count through date $m$. It is known from the
record, as is the full history $V$ since $B$ divides $L$. Write
$U_d(f)=\omega_d(f)$ in §1 and $U_d(f)=W_d(f)$ in §2. Then

$$
 \sup_{p\in I}\mathbb E_p U_J(f)\ll_A(1+m)^{-A}.                     \tag{4}
$$

Indeed put $d=\lfloor cm\rfloor$ with $c>0$ small. Use
monotonicity for $J\ge d$. On $J<d$ use Hölder with the
$v$-moment in §1. In §2 the extra coefficients through depth $d$
cost at most $3^d$ since this is a probability law. The bound

$$
 3^d\Pr_p(J<d)\le6^d\mathbb E_p 2^{-J}=6^d(1-p/2)^m
$$

is exponentially small for sufficiently small $c$ in terms
of $I$. No independence of $f$ and $J$ is needed.

## 4. Translating the leaf

Let $E_d f$ denote the average of $f$ on the coset through
the argument modulo $3^d$. It keeps just the Fourier characters
of order at most $3^d$. For a specified history $v$ of total
$i$ and a precision $b$, condition on $V=v$ and on the event
$G$ that the next $L\lceil b/L\rceil$ bits after $m$ are ones.
This event is known from the full record and is independent of
the first $m$ bits. It forces the restarted offset to be
$-1\bmod3^b$ by summing the geometric series. Hence

$$
 \begin{aligned}
 D_v(b,u)(y)&=\mathbb E_p[
   E_{i+b} f(y-3^i2^{-m}(u+1))\mid V=v,G],\\
 D_v(y)&=\mathbb E_p[E_i f(y)\mid V=v,G].
 \end{aligned}
$$

The functions before averaging differ within a depth-$i$ coset,
so their difference has supremum norm at most $\omega_i(f)$.
In Wiener norm the translation leaves frequencies through depth
$i$ unchanged, so the cost is at most $W_i(f)$. Thus

$$
 p^b\Pr_p(V=v)\|D_v(b,u)-D_v\|
 \le (\min I)^{-L}\mathbb E_p[\mathbf1_{V=v} U_J(f)]
$$

because $p^b/\Pr_p(G)\le p^{-L}$ and we may discard the
indicator of $G$ in the upper bound. The right side is common
to all $b,u$. At fixed $p$ take their supremum and sum over
$v$ using (4).

For the supremum in $p$, take a mesh in $I$ of spacing at most
$1/(m+1)$, with $O(m+1)$ points including the right endpoint.
Compare each $p$ with a mesh point $p'\ge p$ at distance at most
$1/(m+1)$. The only $p$ dependence on the left is proportional
to $p^{i+b}(1-p)^{m-i}$. Its ratio to the value at $p'$ is
at most $\exp(1/(1-\max I))$, even for unbounded $b$. Summing
the bounds over mesh points therefore proves (1). Grouping
the histories by $i$ uses the triangle inequality. In (2)
the missing factor $p^b$ costs at most a fixed power of $m+2$.

## 5. The row and its derivatives

Inverse bits $0,1$ mean $y\mapsto2y$ and $y\mapsto(2y-1)/3$
respectively. Substitution along a word gives the endpoint
$2^m(y-Y_m)/3^J$. Legality is precisely the condition
$y\equiv Y_m\bmod3^J$ since reduction gives all earlier tests.
A legal word at a positive integer root always stays positive.
Writing $\pi_p(v)=\Pr_p(V=v)$ gives

$$
 \begin{aligned}
 H_m=A_p^m1&=\sum_v\pi_p(v)D_v=\mathbb E_p E_J f,\\
 A_p^m g_{b,u}-H_m&=\sum_v\pi_p(v)(D_v(b,u)-D_v),\\
 g_{b,u}&=3^b\mathbf1_{u+3^b\mathbb Z_3}.
 \end{aligned}
$$

In fact each legal word of count $i$ contributes $q^{m-i}(3p)^i$,
which also gives the weighted count on the card.
The mean $F_p=\mathbb E_p f$ is a continuous probability density,
with finite Wiener norm in §2. Its expectation is well defined
by the norm bounds and approximation by finite coset averages.
The mean is independent of the grouping since continuous
representatives are unique. Equation (4) proves rapid convergence
of $H_m$ to $F_p$.

For fixed $b,u$, the second line and (1) give rapid decay even
after a fixed number $k$ of derivatives. Indeed $\pi_p(v)$ is
a constant times $p^i q^{m-i}$, and its $k$th derivative has
absolute value at most $C_{I,k}(m+1)^k\pi_p(v)$. Since

$$
 H_{m+1}-H_m=p A_p^m(g_{1,2}-1),
$$

all differentiated increments decay rapidly. Summing on any
slightly larger compact interval in the relevant range gives
smoothness and the same rates for the tails. Linear combinations
of the $g_{b,u}$ give the result for locally constant tests.
Since the operator is positive and $\|H_m\|_\infty$ is bounded
uniformly on $I$ and in $m$, approximation gives convergence
in supremum norm for continuous tests.

Finally $Y$ is a unit by its first term, and the equation
$A_p F_p=F_p$ follows by taking limits. A zero at any unit
would give zeros at all its doubles by nonnegativity. These
are dense in the units since $4^{3^j}-1$ has ternary valuation
$j+1$ by induction, so two generates the unit groups at every
depth. This would contradict mass one. Joint continuity and
compactness give the uniform positive lower bound.

A continuous density at $p=1/3$ would also satisfy
the same fixed point equation everywhere by splitting off the
first bit. At $y=-1$ its odd term alone equals $F_p(-1)$.
Thus $F_p(-2)=0$, contradicting the same doubling argument.

## 6. The conditional moment threshold

Return to the paired blocks of §1 with no separate prefix.
For $0<v\le1$ the mean bound there suffices. For $v>1$,

$$
 \mathbb E_p\left(\frac{3^r}{N_1N_2}\right)^v
   =\left(\sum_{i=0}^B\binom{B}{i}^{1-v}(3^v p)^i q^{B-i}\right)^2
   \le(B+1)^2\max(3^v p,q)^{2B}.
$$

If $3^v\max I<1$ this is less than one for every sufficiently
large $B$, uniformly on $I$. The two log tests already hold.
Apply L15477(b) for each such $B$ to prove finiteness.

Conversely the event that the first $j$ blocks consist of ones
and the next block has a zero has probability
$p^{Bj}(1-p^B)$. The counts detect it and force $Y$ into
one coset modulo $3^{Bj}$. Thus $M_B\ge3^{Bj}$ there. Summing
over these disjoint events at $p=\max I$ proves divergence if
$3^v\max I\ge1$, even for small $B$.
