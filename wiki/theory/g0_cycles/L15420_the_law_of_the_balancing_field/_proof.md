---
name: theory/g0_cycles/L15420_the_law_of_the_balancing_field/_proof
desc: |
  A differentiated ballot identity gives the boundary factor.
  Spacing controls the primes for fixed offsets. Order counts
  give moments of the limiting logarithm. The conditional series
  has a nonzero derivative almost everywhere despite its jumps.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15420_the_law_of_the_balancing_field/_proof

***

We prove [[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]]. Use the card's notation.
At $\beta h=S'(\theta)$ one has
$S(\theta)-\beta h(\theta-1)=\log\theta$. The maximum in
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]] decreases strictly with $\beta$
because each maximizing length ratio exceeds one. This proves
the stated equivalence of the parameter ranges.

## A local ballot estimate

Take convolution in length and weight, and put
$$
 w(n,k)=\frac1n\binom nk p_0^k q_0^{n-k}
              \mathbf 1_{\theta k>n}\quad(n\ge1),\qquad w(0,0)=0.
$$
Then $u=\exp_* w$. Indeed cut a word at its unique minimum
height, including the starting point among candidates.
Irrationality excludes ties. Reverse the prefix before the cut.
Its nonempty partial sums are strictly negative, and the remaining
suffix has strictly positive partial sums. The pair reconstructs
the word with the minimum at that cut. Thus the full generating
series $(1-t(q_0+p_0v))^{-1}$ in length $t$ and weight $v$
factors into the negative and positive series, each including
the empty word. In their formal logarithms the supports still
have the indicated signs. The positive part of the logarithm
of the full series has coefficients $w(n,k)$, proving the identity.

Let $W_B$ sum $w$ over heights at most $B$. At each $n$ the sum
is at most $\min(1/n,C(1+B)n^{-3/2})$ by the maximum binomial
mass bound. Splitting at $(1+B)^2$ gives
$W_B\le C+2\log(1+B)$. Hence $V(B)\le e^{W_B}$. In a convolution
of $\ell$ terms of total length $n$, mark one of length at least
$n/\ell$. Given the others, that term is determined, with mass at
most $C(\ell/n)^{3/2}$. Consequently for $0<\theta k-n\le B$,
$$
 n^{3/2}w^{*\ell}(n,k)\le C\ell^{5/2} W_B^{\ell-1}.
$$
Sum with weights $1/\ell!$ to obtain the polynomial bound at
$B=\theta k-n$.

Now differentiate the formal series in length. Write
$P(N,j)=\Pr(\operatorname{Bin}(N,p_0)=j)$, zero outside the
binomial range. For $s=\theta k-n>0$,
$$
 n^{3/2}u(n,k)=
 \sum_{\substack{0\le a<n\\0\le\theta b-a<s}}
 u(a,b)\sqrt n\,P(n-a,k-b).                                      \tag{1}
$$
The strict inequality is precisely positivity of the remaining
height. Take $s\le(\log n)^3$, $T=\lfloor n^{1/4}\rfloor$.
For $a\le T$ the count $k-b$ differs from its mean by at most
$s/\theta$. Stirling's formula gives uniformly
$$
 \sqrt n\,P(n-a,k-b)=(2\pi p_0 q_0)^{-1/2}+O(n^{-1/2}).
$$
Indeed the relative errors are $O((1+s^2)/n+a/n)$ in this range.
They cost $o(1)$ after summation since $V(s)$ is at most a power
of $\log n$. For $a>T$ at most $O(1+s)$ values of $b$ occur per
$a$. By the polynomial bound their contribution is at most a
power of $\log n$ times
$$
 \sum_{T<a<n}a^{-3/2}\sqrt{n/(n-a)}\ll T^{-1/2},
$$
splitting at $n/2$. The omitted tail in $V(s)$ has the same
bound by summing $a^{-3/2}$ through infinity. This proves the
uniform local estimate.

Reverse the increments of a passing word. Its endpoint is now
a strict record, and this correspondence is reversible. Thus
$V(s)$ counts in expectation all ascending record heights below
$s$, including height zero. The centered walk reaches every
positive level almost surely. To see this, stop at exit from
$(-B,s)$. The stopping time has finite expectation by considering
disjoint runs of sufficiently many negative steps. The mean
height at exit is zero by independence and summability of the
stopped increments. With upper overshoot bounded by $\theta-1$,
the lower exit probability is at most $(s+\theta-1)/B$. Let
$B$ grow. Restarting after each record, the successive record
increments are independent with the same distribution on
$(0,\theta-1]$ and mean $m>0$. The number of increments needed
to reach $s$ has finite mean $V(s)$. Summing conditional means
up to this time gives $s\le m V(s)\le s+\theta-1$.

## One row and its prime tail

Take $K=\lfloor\theta r\rfloor-j$ in the selected rows of
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|the arithmetic reduction]]. Put
$s=\theta r-K=\{\theta r\}+j$. Its summand in $A_r$ is exactly
$$
 u(K,r)e^{-\lambda s}(1-2^{-s})^{-z}M_z(D_j(r)).                  \tag{2}
$$
Indeed $-\log q_0=S'(\theta)$ and
$-\log p_0-(\theta-1)\log q_0=S(\theta)$. These cancel the
bulk exponent in $p_0^{-r}q_0^{-(K-r)}e^{-\beta h(K-r)}3^{-rz}$.
For $M_z$ the logarithm of a local factor vanishes on a miss
and is between $c_z p^{z-1}$ and $C_zp^{z-1}$ on a hit, by the
first summand and the infinite geometric sum.

Fix $j$ before averaging over $R<r\le2R$. If $p>3$ occurs in
two nontrivial $D_j$ at spacing $a$, division of the congruences
gives $p\mid 3^a-2^b$ with $b=\lfloor\theta a\rfloor$ or
$\lceil\theta a\rceil$. Write $\ell_p$ for the smallest positive
$a$ satisfying either divisibility, allowing infinity. Then
there are at most $1+R/\ell_p$ occurrences. The product of
the absolute values of both nonzero differences for $a\le T$
has log $O(T^2)$. In $P\le p<2P$ at most $O(T^2/\log P)$ primes
have $\ell_p\le T$. Summing $1/\ell_p$ dyadically through $\sqrt P$
and using the trivial count above $\sqrt P$ gives $O(\sqrt P)$.
For $P\le R^2$ the expected number of hits in the shell is thus
$O(P/R+\sqrt P)=O(\sqrt P)$. For $P>R^2$ the same bound follows
pointwise from $\log D_j\ll R$. Summing over dyadic shells
starting at $Y$ proves the card's prime estimate.

Primes below $Y$ cost at most $CY^z$ in $\log M_z$. Take
$Y=c t^{1/z}$ for large $t$ with $c$ sufficiently small and
apply Markov's inequality above the cutoff. This yields
$$
 \Pr(\log M_z(D_j)>t)\ll t^{-1/(2z)}\qquad(t\ge1).
$$
Since $1/(2z)>1$, outside a set of probability
$O(J^{1-1/(2z)})$ one has
$$
 M_z(D_j)\le e^{\lambda j/2}\qquad(j\ge J).                     \tag{3}
$$
Constants are independent of the individual fixed offsets.
This permits the union over them.

## Convergence

For every fixed modulus $m$,
$$
 (\{\theta r\},r\bmod m,\lfloor\theta r\rfloor\bmod m)
 \ \Longrightarrow\ (U,R_0\bmod m,K_0\bmod m).
$$
On a progression $r\bmod m$, $\theta r/m$ modulo one is an
irrational rotation. Each fixed nonconstant Fourier average
tends to zero by geometric summation, giving uniform distribution.
The $m$ equal subintervals specify the integer residue and
rescaling within one gives the fractional part. Thus every fixed
list of prime powers and offsets has the claimed joint limit
using one common multiple of all unit periods. With
$\{\theta r\}\ge\epsilon_0>0$, (1) and (2) now give convergence
of the corresponding truncated $r^{3/2}A_r$ to the same
truncation of $A$, since $K/r\to\theta$ and the discontinuities
of monotone $V$ form a null set. The excluded probability tends
to $\epsilon_0$.

Remove the power cutoff at each fixed prime by geometric
summation. For a fixed offset the expected log error from
primes above $Y$ is $O(Y^{z-1/2})$ in both models. For the limit
first restrict the prime tail to a finite interval, pass to the
limit there, then use monotone convergence. This proves that all
$M_j$ are finite almost surely and the logs are tight. For
finitely many offsets the prime truncation can therefore be
removed in probability. Bound (3) follows in the limit model
by the same cutoff and union argument. On the event in (3) the
remainder from $j\ge J$ in both models is bounded by
$$
 C\sum_{j\ge J}(1+j)^C e^{-\lambda j/2}
$$
using the polynomial bounds, $K\ge r$, and $J\ge1$. This tends
to zero. Letting $\epsilon_0$ decrease to zero proves
$r^{3/2}A_r\Rightarrow A$. The series is almost surely finite,
and the $j=0$ term bounds it away from zero because $V(U)\ge1$.

L15419 gives $Z_r(t_c)-1=(1+o(1))A_r$ and
$gr(t_r-t_c)=-\log A_r+o(1)$. The joint limit follows by
continuity. Thus $Z_r(t_c)\to1$ in probability on the dyadic
intervals, and in density by summing the dyadic bounds. To get
a single set of natural density one, choose increasing dyadic
block thresholds so that past the $k$th threshold the exception
fraction for tolerance $1/k$ is below $1/k$ on every block.
Use this tolerance up to the next threshold and discard the
exceptions. Their union has density zero.

Finally at $t=t_c+(\tfrac32\log r+v)/(gr)$ the derivative estimate
in L15419 with exponent $z<v'<1/2$ gives
$F_r(t)=(1+o(1))r^{3/2}e^v A_r$. Low tends to one and the middle
is exponentially small by (2) of the
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof|pressure proof]]. Since the constant
word has weight one this proves the shifted-field assertion.

## Logarithmic moments

Condition on $K_0$. A hit at $p$ requires $R_0$ in a single
class modulo $m_p=\operatorname{ord}_p(3)$ or is impossible.
For any list of primes, repetitions allowed, the joint hit
probability is at most the reciprocal of the least common
multiple of the orders.

In $P\le p<2P$, the primes of order $m$ divide $3^m-1$ and
are $1\bmod m$. There are $O(\min(m,P/m))=O(\sqrt P)$ of them.
With $B$ the least common multiple from at most $k$ preceding
primes of the shell, appending one prime multiplies the reciprocal
bound by $\gcd(B,m_p)/m_p$. Summing this multiplier gives
$$
 \sum_{P\le p<2P,\ p>3}\frac{\gcd(B,m_p)}{m_p}
 \ll\sqrt P\sum_{m\le2P}\frac{\gcd(B,m)}m
 \ll \sqrt P\log(2P)\tau(B)\ll_{k,\delta}P^{1/2+\delta}.
$$
Use $\gcd(B,m)\le\sum_{d\mid B,\ d\mid m}d$ and $B\le(2P)^k$.
Summing from the last prime backwards bounds the $k$th moment
of the hit count by $O_{k,\delta}(P^{k(1/2+\delta)})$. Multiply
the $L^k$ norm by $O(P^{z-1})$ and sum by the triangle inequality
over shells with $0<\delta<1/2-z$. This bounds every integer
moment of $\log M_j$ uniformly in $j$.

A union bound at thresholds $t+\lambda j/2$ gives a tail
$O_k(t^{1-k})$ for $T=\sup_j(\log M_j-\lambda j/2)_+$ and
$t\ge1$, using any integer $k>1$. Hence $T$ has all moments.
The series satisfies $0<c_1\le A\le C_1 U^{-z} e^T$. Since
$-\log U$ has all moments, so does $|\log A|$.

## Absolute continuity and support

Fix a pair of exponents with $T<\infty$. Write $f(u)$ for $A$
at $U=u$ and $w_0(s)=e^{-\lambda s}(1-2^{-s})^{-z}$. On compact
subintervals of $(0,1)$ the series converges uniformly with
summable total variations. Indeed $V$ is increasing with
polynomial growth and both $w_0$ and $|w_0'|$ are
$O_{\epsilon_0}(e^{-\lambda s})$ for $s\ge\epsilon_0>0$.
The derivative measure of $V$ on the positive axis is purely
atomic by its defining sum. Thus the derivative measure of $f$
has only nonnegative atoms in its singular part. Its absolutely
continuous part comes from differentiating $w_0$. Since
$w_0'\le-\lambda w_0$, the ordinary derivative exists almost
everywhere and satisfies $f'(u)\le-\lambda f(u)<0$ there.

At each point of finite nonzero derivative there are integers
$a,b>0$ with $|f(u)-f(v)|\ge |u-v|/a$ for all $|u-v|<1/b$.
Group points by $a,b$ and restrict to intervals of length
less than $1/b$. On each of these countably many pieces the
inverse on the image is Lipschitz. Thus preimages of null sets
are null. This proves absolute continuity for the conditional
law without requiring global monotonicity.

The function is left continuous with right limits, has no
downward jumps, and diverges at zero by the first term. For
any level above $\inf f$, take the infimum of the points
below the level, starting near zero. Left continuity and the
absence of downward jumps force equality there. Left continuity
also gives positive mass in every neighborhood of the level.
So the conditional support is $[\inf f,\infty)$. Averaging the
conditional laws preserves absolute continuity and gives a
half-line starting at the essential infimum of the conditional
endpoints. These endpoints are measurable by left continuity
and bounded below by the same $c_1>0$. Taking the negative
logarithm gives exactly the support and regularity on the card.
