---
name: theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_proof
desc: |
  A two-pole integral gives an explicit lower bound for
  the linear form in the logarithms of two and three. The asymptotic
  growth of the clearing factor improves the exponent and yields a
  lower bound for the reduced odd period.
tags: []
sources: []
created: 2026-12-27T11:48:32Z
updated: 2026-12-27T11:48:32Z
---

# theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_proof

***

For
[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_index|L16194]]
we use an integral whose rational part becomes an integer after clearing
denominators. Its sign excludes zero. The
[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence/_index|finite checks]]
certify the initial least common multiples, two cubic bounds, and the rational
comparisons. The limiting argument for the stronger exponent is separate.

Write $\lg=\log_2$ and $\theta=\lg 3$. The ceiling condition on positive
integral $p$ is $S=\lceil p\theta\rceil$. In that case let $d=(p,S)$, $P=p/d$,
and $U=S/d$.

For integers $p\ge1$ and $S\in\mathbb Z$,
$$
 |S\ln2-p\ln3|>2^{-160}p^{-89/20},\qquad
 |S\ln2-p\ln3|\gg p^{-\kappa}\quad\text{for some }\kappa<33/8. \tag{7}
$$
The first bound is effective here. For the second we give an elementary
integral certificate and prove the needed asymptotic for the clearing factor,
without extracting a starting index. Every ceiling word satisfies
$$
 P>(2^{-160}p)^{20/109},\qquad
 P\gg p^{1/(1+\kappa)},\qquad P>p^{8/41}\quad(p\text{ large}). \tag{8}
$$

For comparison,
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]]
gives a stronger explicit lower bound, and
[[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|L15739]]
gives the stronger effective exponent $409/100$ for the binary logarithm
form. The proof here derives both estimates in (7) independently.

## 6. A simultaneous rational integral for the two logarithms

Let $\mathcal L(n)=\operatorname{lcm}(1,\ldots,n)$ with $\mathcal L(0)=1$. We
prove
$$
 \mathcal L(n)\le 2^{391n/250},\qquad
 \ln\mathcal L(n)\sim n. \tag{29}
$$
For the first, take $m=1806,\ \mathcal D=\{2,3,7,43,m\}$ with reciprocal sum
one, and $w=\prod_{a\in\mathcal D}a^{m/a}$. For
$V=n!/\prod_a\lfloor n/a\rfloor!$, each prime power contributes
$z-\sum_a\lfloor z/a\rfloor$ to the corresponding valuation by counting
multiples, $z$ being the quotient of $n$ by that power rounded down. It is
nonnegative and positive when $1\le z<m$ by the fractional part for $m$. Thus
$\mathcal L(n)\mid V\mathcal L(\lfloor n/m\rfloor)$. The unused count
$n-\sum_a\lfloor n/a\rfloor$ is at most four. The multinomial term for those
floors in the corresponding power of $\sum_a 1/a$ is at most one, giving
$V\le n^4 w^{n/m}$ for $n\ge1$. The verifier checks the lcm bound through
$100000$ by updating the lcm, and
$$
 w^{1000}2^{1564}<2^{1563m},\qquad 100000^4<2^{100}.
$$
Since $(\lg n)/n$ decreases there and thereafter, $n^4<2^{n/1000}$ in this
range. The induction adds at most $1/1000+(\lg w)/m+1564/(1000m)$ per unit of
$n$ in the binary logarithm. The first comparison puts this sum below
$391/250$. Section 7 proves the second.

Write $\lambda=S\ln2-p\ln3$. It never vanishes by unique factorization.
Outside $3p/2<S<2p$, its magnitude is at least
$p\min(\tfrac12\ln(9/8),\ln(4/3))>p/18$ by integrating $1/x$. Inside, use
$$
 \lambda=(2S-3p)\ln(4/3)+(S-2p)\ln(9/8)
$$
with opposite signs and sum of absolute coefficients at most $p$.

Take $t_0=(x-35)^2,\ Z=x(70-x)=1225-t_0$, and
$$
 f=\frac{t_0(t_0-25)(t_0-49)}{Z^2},\qquad
 A=58800,\quad F_*=\frac{397448}{10^8}.
$$
For a positive odd integer $l$ let $j=1$ for $\lambda>0$ and $j=0$ for
$\lambda<0$. Integrate $f^l Z^{j-1}\,dx$ on $[35,40]$ and $[40,42]$ to give
$J_1,J_2$. The first is positive and the second negative. Thus
$I=(2S-3p)J_1+(S-2p)J_2>0$.

**Clearing.** The simple identity
$$
 2f=\frac{2(1225-Z)(1200-Z)(1176-Z)}{Z^2}
       \in\mathbb Z[Z,A/Z]
$$
holds since the numerator's constant is $A^2$ and its linear coefficient is
divisible by $A$. Consequently $A2^l f^l Z^{j-1}$ is an integer sum of powers
$Z^i$, $0\le i\le l$, and $(A/Z)^i,\ 1\le i\le 2l+1$. At the pole 0 the
coefficient of $x^{-b}$ in $(A/Z)^i$, $1\le b\le i$, is
$$
 \binom{2i-b-1}{i-b}\frac{A^i}{70^{2i-b}}
 =\binom{2i-b-1}{i-b}840^b 12^{i-b}.
$$
At the other pole the same formula holds in $70-x$, by symmetry. Removing the
principal parts leaves zero for these proper rational functions. The
polynomial part from nonnegative powers has degree at most $2l$ and integral
coefficients. All endpoint distances to either pole divide 840. Integration
therefore gives, with $a_1$ the unscaled coefficient of $x^{-1}$,
$$
 Q=A2^l\mathcal L(2l+1),\qquad Qa_1,\quad
 Q(J_1-a_1\ln(4/3)),\quad Q(J_2-a_1\ln(9/8))\ \in\mathbb Z . \tag{30}
$$
Indeed the paired simple poles integrate to $\ln(x/(70-x))$. Higher pole
powers have only the extra divisors $b-1$, and polynomial powers require at
most $2l+1$.

**Size and sign.** The rational enclosure $|f|<F_*$ on $0\le t_0\le49$ can be
reproduced as follows. On $[0,25]$ take $\sigma=1$, and on $[25,49]$ take
$\sigma=-1$. Bisect each interval until, on every leaf $[a,b]$, the cubic
$$
 G(t)=F_*(1225-t)^2-\sigma t(t-25)(t-49)
$$
has $G(a),G(b),3G(a)+(b-a)G'(a),3G(b)-(b-a)G'(b)$ all positive. These are the
coefficients in the basis $(1-u)^3,u^3,u(1-u)^2,u^2(1-u)$ for $u=(t-a)/(b-a)$,
by matching endpoint values and derivatives. The bisection terminates with 11
and 4 leaves at maximum depths 10 and 3. As $Z\ge1176$ on both intervals and
neither interval has length above five, $I<5pF_*^l$.

Substitute $x/(70-x)=-v$ formally. Then
$$
 t_0=1225(1+v)^2/(1-v)^2,\quad Z=-4900v/(1-v)^2,\quad
 dx/Z=dv/(70v).
$$
The residue $a_1$ is the constant term of $Z^j f^l/70$ in $v$. Indeed
$dx/x=dv/v$ plus regular terms and every other monomial differential is a
derivative with zero residue. The three numerators
$1225(1+v)^2-b(1-v)^2,\ b=0,25,49$, have positive coefficients. After removing
a signed monomial the remaining denominator is a positive constant times
$(1-v)^{2l+2j}$. The index $2l-j$ is nonnegative, so $a_1$ has sign $(-1)^j$,
opposite to $\lambda$. At $v=2648/10000$ direct rational evaluation gives
$1225<t_0<3700,\ 0<f<8102,\ |Z|/70<64$. Bounding the single coefficient by the
absolute Laurent series there gives $|a_1|<64\cdot8102^l$.

By (30), $Q(I-a_1\lambda)$ is a positive integer. The first part of (29) gives
$Q<2^{18}x_0^l$ with $x_0=2^{516/125}$. Use the smallest positive odd $l$ with
$(F_*x_0)^{-l}\ge 2^{22}p$. We have $QI<5/16<1/2$, whence
$$
 |\lambda|>2^{-25}(8102x_0)^{-l}.
$$
The tests $F_*x_0<1,\ 8102x_0<2^{18}$ and
$(8102x_0)^{20}(F_*x_0)^{89}<1$ are integer comparisons after raising to power
125 and clearing denominators. Minimality gives
$l<2+\ln(2^{22}p)/\ln(1/(F_*x_0))$. Since $25+36+22(89/20)<160$, this proves
the effective half of (7).

For the asymptotic estimate put $e_0=271829/100000>\exp(1)$, by summing $1/i!$
through 12 and bounding the rest by $1/(12\cdot12!)$. The second part of (29)
gives $Q<2^{18}x_1^l$ eventually with $x_1=2e_0^2$. Now
$$
 F_*x_1<1,\qquad (8102x_1)^8(F_*x_1)^{33}<1 .
$$
Use the same minimal odd choice with $x_1$ for large $p$. This proves (7) with
$$
 \kappa=\frac{\ln(8102x_1)}{\ln(1/(F_*x_1))}<33/8.
$$
In particular this is an exponent on the linear form itself. The odd index
tends to infinity with $p$. Finitely many smaller $p$ can be included by
reducing the implicit constant, since the nearest integer to $p\theta$ gives a
nonzero distance. The reduced-period exponent includes the additional one from
multiplying $d$ by $P$.

## 7. Proof of the clearing asymptotic

For completeness we give a short contour argument with its limiting step. Put
$\psi(x)=\sum_{q^a\le x}\ln q$, summing over primes and positive exponents. By
factorization $\psi(x)=\ln\mathcal L(\lfloor x\rfloor)=O(x)$ from Section 6.

We recall the integration facts used in this argument. Complex functions given
by locally convergent power series have zero integral around the boundary of a
region on which they are regular, for the piecewise smooth regions used here.
One can subdivide the compact region by a fine rectangular mesh into pieces
each in a power-series disk, integrate the series there by its primitive and
cancel internal edges. Such a mesh exists by taking a finite subcover by disks
of half the convergence radii. A simple pole contributes $2\pi i$ times its
residue by excising a small circle, integrating $1/z$ by parametrization and
using the same argument on the remainder. Sums and products of power series
and reciprocals off zeros follow from absolute convergence and geometric
expansion. For the integrals below, expanding exponentials in $s-s_0$ is
justified on a small disk by the integrable majorant obtained by reducing the
decay exponent by the radius. This gives local series and permits
differentiation. These arguments suffice for the contour uses that follow.

For $\Re s>1$, absolute convergence and unique factorization give
$$
 \zeta(s)=\sum_{n\ge1}n^{-s}=\prod_q(1-q^{-s})^{-1},\quad
 \ln|\zeta(s)|=\Re\sum_{q\ {\rm prime}}\sum_{a\ge1}q^{-as}/a,\quad
 -\zeta'(s)/\zeta(s)=\sum_{q\ {\rm prime}}\sum_{a\ge1}(\ln q)q^{-as}.
$$
Here $q$ always denotes a prime. Absolute convergence of the expanded log also
shows nonvanishing. Integrating the counting function first yields
$$
 \zeta(s)=s/(s-1)-s\int_1^\infty (x-\lfloor x\rfloor)x^{-s-1}\,dx .
$$
This continues the function to $\Re s>0$ except for the simple pole of residue
one at 1. For real $t\ne0$ and $\sigma>1$, apply
$3+4\cos u+\cos(2u)=2(1+\cos u)^2\ge0$ in the log sum to obtain
$$
 |\zeta(\sigma)|^3|\zeta(\sigma+it)|^4|\zeta(\sigma+2it)|\ge1 .
$$
A zero at $1+it$ would make the left side $O(\sigma-1)$, impossible. Thus
$-\zeta'/\zeta(s)-1/(s-1)$ is regular in a neighborhood of each point on this
line, including 1 by factoring the pole.

We give the limiting lemma needed for this local information. Suppose a
bounded piecewise continuous function $f:[0,\infty)\to\mathbb C$,
$|f|\le B_1$, has Laplace integral $G(z)$ on $\Re z>0$ regular across every
point of the imaginary axis. Then $G_T(0)\to G(0)$, where $G_T$ cuts the
integral off at time $T$. Fix $R>0$ and multiply by
$$
 K_T(z)=e^{Tz}(1+z^2/R^2)/z.
$$
Integrate $G_T K_T$ around the circle of radius $R$, and $G K_T$ around the
right semicircle closed on the left by a path just beyond the imaginary
segment. A sufficiently narrow rectangle with vertical edge at $-\varepsilon$
and horizontal links to $\pm iR$ suffices by compactness and regularity. Both
contours are positive. Subtracting the integrals divided by $2\pi i$ gives
$G_T(0)-G(0)$. On the common right arc the exponential times the tail is
bounded by $B_1/\Re z$. On the left semicircle $|e^{Tz}G_T(z)|\le B_1/|\Re z|$
by direct integration. On the circle $|1+z^2/R^2|=2|\Re z|/R$, so the two arcs
together cost at most $2B_1/R$ after normalization. The remaining fixed path
integral tends to zero, since its exponential decays uniformly away from
arbitrarily short end pieces and the other factors are bounded there. Taking
the upper limit then letting $R\to\infty$ proves the lemma.

Use $f(t)=e^{-t}\psi(e^t)-1$, bounded by the first part of (29). Its Laplace
transform on the right is
$$
 -\frac{\zeta'(1+z)}{(1+z)\zeta(1+z)}-\frac1z
$$
by summing the step functions. The singularity at zero cancels, and the
preceding paragraph on zeros gives the required continuation. Thus
$\int_1^\infty(\psi(x)-x)x^{-2}\,dx$ converges. If $\psi(x)\ge(1+\epsilon)x$
along an unbounded sequence for $0<\epsilon<1$, monotonicity gives an integral
bounded positively away from zero on $[x,(1+\epsilon/2)x]$. If
$\psi(x)\le(1-\epsilon)x$ use $[(1-\epsilon/2)x,x]$ for a negative bound. Both
contradict convergence. Hence $\psi(x)\sim x$.

Terms of exponent at least two contribute $O(\sqrt x(\ln x)^2)$ by counting
possible bases and exponents. Thus $\sum_{q\le x}\ln q\sim x$. Primes below
$x/(\ln x)^2$ are $o(x/\ln x)$ in number and contribute $o(x)$ in log weight,
while the others have log asymptotic uniformly to $\ln x$. Hence
$\pi(x)\sim x/\ln x$. Finally summing the step function gives
$\sum_{q\le x}q=x\pi(x)-\int_2^x\pi(u)\,du\sim x^2/(2\ln x)$, since
differentiation gives the asymptotic primitive $x^2/(2\ln x)$ for $x/\ln x$.
Subtracting $\pi(x)$ does not affect this estimate.

## Reduced period

On the ceiling, irrationality of $\theta$ and the definition of $S$ give
$$
 0<U\ln 2-P\ln 3<(\ln 2)/d<1/d=P/p.
$$
Use (7) at $(P,U)$ to obtain $P^{109/20}>2^{-160}p$ and $P^{1+\kappa}\gg p$.
This proves (8), since $1/(1+\kappa)>8/41$. The second conclusion gives no
explicit starting point. The integral itself needs only integer $S$ and
positive integer $p$ and makes no assertion about realizability as a cycle.
