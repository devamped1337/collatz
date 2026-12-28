---
name: theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent
desc: |
  At the half exponent the nonconstant weight and the
  balancing field have a joint limit over random horizons.
  Counting prime divisors along a narrow strip gives a summable
  bound on large offsets. The centering error tends to zero
  even along exceptional horizons.
tags: []
sources:
  - "S. Sharma, A denominator-weighted thermodynamic formalism for the Collatz map, arXiv:2612.19161v1, Theorem 6.1 and Corollary 6.2."
  - "J. D. Lichtman, Primes in arithmetic progressions to large moduli and shifted primes without large prime factors, arXiv:2211.09641v1, Theorem 1.1."
id: L15507
statement: |
  Use natural logs, h=log 2, g=log 3, theta=g/h, S(x)=x log x-(x-1)log(x-1),
  beta h=(S(theta)-g/2)/(theta-1), lambda=S'(theta)-beta h, t_c=-1/2.
  Sum exp(-beta h(K-r)) b^t over all distinct binary words of weight r
  and length K passing theta J_i>i for the count J_i of ones in each
  nonempty prefix. Here b is the reduced denominator of the negative
  shortcut fixed point. Call the sum over all lengths Z_r(t), and
  balance log b/r<eps and log b/r>g-eps at t_r for fixed 0<eps<g/2.
  Set M(D)=E sqrt(gcd(W,D)) for W uniform mod D. For sufficiently
  small fixed xi>0 let A_r sum exp(-beta h(K-r)) M(D)/sqrt(D)
  over those words with K/r>theta-xi, D=3^r-2^K.
  Then gr(t_r-t_c)=-log A_r+O(1/log r) for all large r. At t_c
  conditional on log b/r>g-eps the probability of theta r-K>=C H_r
  is O(exp(-c H_r)) for some C,c>0 and H_r=sqrt(r)/log r.
  For r uniform among integers in (R,2R], R>=2, set D_j=3^r-2^K
  at K=floor(theta r)-j, or D_j=1 if K<r. Uniformly for deterministic
  integers j>=0, Y>=2 and u>=1, the expected sum of p^(-1/2) over
  primes p>=Y dividing D_j is O(1/log(2Y)) and
  Pr(log M(D_j)>u)=O(u^(-30/29)).
  Let p0=1/theta, q0=1-p0, and u(n,k) be the passing probability
  with k ones in n independent Bernoulli(p0) bits. Put
  V(s)=sum u(n,k) over 0<=theta k-n<s including u(0,0)=1.
  Take mutually independent U uniform on (0,1) and R0,K0 uniform
  consistent residues modulo all positive integers. For primes p>3
  set v(p,j)=sup{a>=0: 3^R0=2^(K0-j) mod p^a} with exponents
  reduced modulo unit periods. Set M_j=prod over p>3 of
  (1+p^(-1/2)-p^(-(1+v(p,j))/2)). The sum over j>=0 of
  V(U+j) exp(-lambda(U+j)) M_j / sqrt(1-2^(-U-j)), divided by
  theta^(3/2) sqrt(2 pi p0 q0), defines A finite and positive
  almost surely. As R grows, (r^(3/2)(Z_r(t_c)-1),
  gr(t_r-t_c)-(3/2)log r) tends in law to (A,-log A). The law of
  -log A is absolutely continuous with support (-infinity,c0] for
  finite c0 and all absolute moments. The constant word has mass
  tending to one at t_c on a set of natural density one. At
  t_c+((3/2)log r+v)/(gr), fixed real v, its mass tends in law to
  1/(1+exp(v)A).
  For the following lower bound assume P(gamma) of L15421 for fixed
  0<gamma<=0.2961. For some B and all large X at least X^(1-o(1))
  primes 5<=p<=BX have every prime factor of p-1 at most X^gamma.
  Then for 1<a<1/(2 gamma), Pr(log A>=y)>=exp(-C_a y^(1/a)) for
  large y. In particular E A^alpha is infinite for every alpha>0.
  [map: shortcut T on negative rational cycles]
status: proved
tier: 0
depends_on: [L73, L328, L15418, L15419, L15420, L15421]
created: 2026-12-26T09:40:33Z
updated: 2026-12-26T09:48:57Z
---

# theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/_proof|_proof]]: A lattice area bound controls noncollinear hits. Short
differences control hits on a line. Two prime cutoffs depend
on the deviation, and the moments use both random exponents.
A separate derivative estimate gives deterministic centering.

[[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence/_index|evidence/]]: Check the area and short-difference bounds on exact strips,
with examples where reducing a difference or fixing one
exponent would lose the required property.

***

**The balancing field still has fluctuations of order $1/r$
at the half exponent. The same arithmetic sum centers it on
every sufficiently large horizon.**

## Statement

Use natural logarithms. Set $h=\log2$, $g=\log3$, $\theta=g/h$,
$S(x)=x\log x-(x-1)\log(x-1)$ for $x>1$, and
$$
 \beta h=\frac{S(\theta)-g/2}{\theta-1},\qquad
 \lambda=S'(\theta)-\beta h,\qquad t_c=-1/2 .
$$
This is $\zeta=1/2$ in [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]], with
$\lambda>0$. Count all distinct weight-$r$ binary words of length
$K$ passing $\theta J_i>i$ for the number of ones $J_i$ in every
nonempty prefix of length $i$. Keep powers and distinct passing
rotations. Write $b$ for the reduced denominator of the negative
fixed point of the indicated composition of $y/2$ and $(3y+1)/2$.
Normalize the weights in
$$
 Z_r(t)=\sum_w e^{-\beta h(K-r)} b^t
$$
to probabilities. For fixed $0<\epsilon<g/2$ the field $t_r$
equates the sums on $\log b/r<\epsilon$ and $\log b/r>g-\epsilon$.
Call the latter sector high.

**Every large horizon.** Write $M(D)=\mathbb E\sqrt{\gcd(W,D)}$
for $W$ uniform modulo $D$. With $N_{r,K}$ the number of passing
words and $\xi>0$ sufficiently small and fixed, put
$$
 A_r=\sum_{(\theta-\xi)r<K<\theta r}
  N_{r,K}e^{-\beta h(K-r)}\frac{M(3^r-2^K)}{\sqrt{3^r-2^K}},
 \qquad H_r=\frac{\sqrt r}{\log r}.
$$
For all sufficiently large $r$,
$$
 gr(t_r-t_c)=-\log A_r+O(1/\log r),\qquad
 \Pr_{t_c}(\theta r-K\ge C H_r\mid\text{high})\ll e^{-c H_r}
$$
for some $C,c>0$.

**Random horizons.** Sample an integer $r$ uniformly in $(R,2R]$,
$R\ge2$. For deterministic integers $j\ge0$ take
$K=\lfloor\theta r\rfloor-j$ and $D_j(r)=3^r-2^K$ if $K\ge r$,
or $D_j(r)=1$ otherwise. Uniformly in $j$, $Y\ge2$, and $u\ge1$,
$$
 \mathbb E\sum_{\substack{p\mid D_j(r)\\ p\ge Y}}p^{-1/2}
       \ll\frac1{\log(2Y)},\qquad
 \Pr(\log M(D_j(r))>u)\ll u^{-30/29}.                            \tag{1}
$$
Here and below $p$ runs over primes.

Let $p_0=1/\theta$, $q_0=1-p_0$, and let $u(n,k)$ be the
probability of passing with $k$ ones in $n$ independent bits of
mean $p_0$. Set
$$
 V(s)=\sum_{0\le\theta k-n<s}u(n,k),\qquad u(0,0)=1.
$$
Take a uniform $U$ in $(0,1)$ and two Haar integers $R_0,K_0$,
all independent. Each Haar integer gives uniform residues
modulo every positive integer, consistent under reduction. Use
the same two exponents at every prime and offset. For $p>3$ set
$$
 \begin{aligned}
 v(p,j)&=\sup\{a\ge0:3^{R_0}\equiv2^{K_0-j}\pmod{p^a}\},\\
 M_j&=\prod_{p>3}(1+p^{-1/2}-p^{-(1+v(p,j))/2}),\\
 A&=\frac1{\theta^{3/2}\sqrt{2\pi p_0q_0}}
  \sum_{j\ge0}\frac{V(U+j)e^{-\lambda(U+j)}M_j}
                   {\sqrt{1-2^{-U-j}}}.
 \end{aligned}
$$
Use integer $a$, reduce exponents modulo the periods of the units,
and put $p^{-\infty}=0$. The products and series are finite and
positive almost surely. As $R\to\infty$,
$$
 \left(r^{3/2}(Z_r(t_c)-1),\ gr(t_r-t_c)-\tfrac32\log r\right)
 \ \Longrightarrow\ (A,-\log A).
$$
The law of $-\log A$ is absolutely continuous with support
$(-\infty,c_0]$ for some finite $c_0$. It has all absolute moments.
At $t_c$ the mass of $1^r$ tends to one on a set of natural
density one. At $t_c+(\tfrac32\log r+v)/(gr)$ for fixed real $v$
this mass tends in law to $(1+e^v A)^{-1}$.

**Large values of $A$.** Assume $P(\gamma)$ of
[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_index|L15421]] for some fixed $0<\gamma\le0.2961$.
For some fixed $B$ and all large $X$ there are at least
$X^{1-o(1)}$ primes $5\le p\le BX$ with every prime divisor
of $p-1$ at most $X^\gamma$. Then for every $1<a<1/(2\gamma)$,
$$
 \Pr(\log A\ge y)\ge e^{-C_a y^{1/a}}\qquad(y\text{ large}).
$$
In particular $\mathbb E A^\alpha=\infty$ for every $\alpha>0$.

## What it says

Typically the balance lies above $t_c$ by about
$3\log r/(2gr)$. Under the same prime hypothesis L15421 already
gives at least $R^{1-o(1)}$ horizons in every large $(R,2R]$ with
$\log Z_r(t_c)\ge(\log R)^a$ and $gr(t_r-t_c)\le-(\log R)^a$
for this $a$. Its concentration point there is $(\theta,g)$ in
$(K/r,\log b/r)$. The centering estimate here applies also at
those horizons.

## What it does not give

There is no assertion that every critical mixture occurs at
this endpoint. The moment conclusions concern the limit only.
The prime estimates fix the offset before sampling. They give
no such estimate at an offset chosen after seeing $r$. The
result gives no convergence theorem for positive integer orbits.

## What was on file and what is new

[Sharma's Theorem 6.1 and Corollary 6.2](https://arxiv.org/abs/2612.19161v1)
give the balance and transition around it.
[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]] locates the balance in law when
$\lambda>0$ and $\zeta<1/2$. Its prime bound loses decay at
equality. Here (1) supplies that decay and the sum over offsets.
The deterministic centering uses a separate estimate on the
derivative of the arithmetic sum.

[[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]] gives short relations in the divisor
lattice. [[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79]] controls hits on rays in a cone
for positive cycles. Here the region is a translated strip of
width one in the height coordinate. We count both collinear
and noncollinear hits over all primes in a size interval.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for balancing fields, critical
pressure, denominator weights, phase selection, Sharma, gcd
moments, $M_z(D)$, $D_j(r)$, $3^r-2^{\lfloor\theta r\rfloor}$,
Beatty rows, and divisor lattices. The comparison includes the
cited pressure results. No wider literature search or priority
claim is intended.

## Standing

Proved at tier 0 with $P(\gamma)$ explicit for the lower bound
on $\Pr(\log A\ge y)$ and the infinite moments. An Astra writer
gave the endpoint argument. Three Astra readers separate from
the writer and card author examined the lattice estimate, the
truncation and centering, and the limiting law and moments.
They had prior exposure to related arguments. The Astra card
author read and derived the full endpoint argument, using
prime cutoffs chosen from the threshold $u$ in (1). These
readings confer no independent verification tier.

**Dependency roles.** [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]] identifies the
lattice index. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives the irrationality
measure for the rotation and the raw denominator bound. It rests
on [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition]],
with claims checked and proof unverified in the library.
[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|L15418]] supplies the relative comparison
on individual rows. [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|L15419]] supplies the
sector estimates and crossing. [[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]]
supplies the ballot estimates, which depend only on the walk.
[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_index|L15421]] supplies the prime hypothesis and
its finite-horizon consequences. The card author read the
proofs of these pressure results. The cited passages of Sharma
serve only for comparison.

[[../library/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|Lichtman's Theorem 1.1]]
with shift one supplies $P(\gamma)$ for $\gamma>15/(32\sqrt e)$
in the stated range. The library has claims checked and proof
unverified. The card author read the result pages for Rhin
and Lichtman and did not derive either input.

## How to verify

In the [[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/_proof|proof]] check the two types of lattice hits,
the order of truncation, and the averaging over both exponents.
The [[theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence/_index|finite checks]] test the area bound
and the short differences by exact integer arithmetic.

## Roadmap

The endpoint law is closed at author standing. The construction
of all mixtures in L15421 uses a separate estimate with a strict
margin below $1/2$.
