---
name: research/models_computation/tao_power_rate/arc_energy
title: Energy of the miss indicator on an arc
desc: |
  If any orbit misses one, the generating function of misses
  has a sharp lower bound in mean square on every open arc
  away from one. A finite test uses five times the binary
  logarithm of the endpoint in shortcut steps.
tags: []
sources: []
created: 2026-12-24T09:11:32Z
updated: 2026-12-27T05:30:29Z
---

# Energy of the miss indicator on an arc

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write
$h_t(n)$ for the indicator of missing one through time $t$,
including time zero, and $h=h_\infty$. Put
$$
 H(z)=\sum_{n\ge1}h(n)z^n,\qquad
 H_X(z)=\sum_{1\le n\le X}h_{\lceil5\log_2 X\rceil}(n)z^n .
$$
Let $A$ be a nonempty open arc of the unit circle with
$1\notin\overline A$, and $m$ normalized arc length. Write
$\rho$ for the density of starts visiting one and $V=\rho(1-\rho)$.

The pair estimates used below assume the rational Subspace
Theorem at infinity, two and three, as in
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_proof|the proof of L14401]].

**Arc test.** If any orbit misses one then $V>0$ and
$$
 \int_A |H(rz)|^2\,dm(z)\asymp_A
       \frac{V R}{\sqrt{\log_2 R}},\qquad R=(1-r)^{-1}\to\infty,   \tag{1}
$$
$$
 \int_A |H_X(z)|^2\,dm(z)\asymp_A
       \frac{V X}{\sqrt{\log_2 X}}\qquad(X\to\infty).             \tag{2}
$$
Thus a zero lower limit after multiplying the integral by
$\sqrt{\log_2 R}/R$ or $\sqrt{\log_2 X}/X$ on one such arc
is equivalent to every orbit visiting one. Proving either
zero lower limit remains open.

## Detecting changes on an arc

For a binary sequence $a$ on $\mathbb Z$ and a real weight
$w\in\ell^2(\mathbb Z)$ put
$$
 F(z)=\sum_n w_n a_n z^n,\qquad
 D_k=\sum_n w_n^2|a_{n+k}-a_n|^2,\qquad
 E=\sum_n |w_{n+1}-w_n|^2 .
$$
The series is taken in $L^2(m)$. There is an integer $P\ge1$
depending only on $A$ such that
$$
 D_P\ll_A \int_A |F|^2\,dm+E,\qquad
 \int_A |F|^2\,dm\ll_A D_1+E.                                   \tag{3}
$$
For the second inequality apply Parseval to $(1-z)F$.
The absolute value of $1-z$ is bounded below on $A$, and
$w_{n+1}a_{n+1}-w_na_n=w_n(a_{n+1}-a_n)+(w_{n+1}-w_n)a_{n+1}$.

For the first inequality adapt the finite prediction argument of
[[theory/g2_divergence/L14367_arc_energy_of_finite_misses/_proof|L14367, Section 1]]
to varying weights. Use smooth tests $\phi$ supported inside $A$.
Write
$$
 \widehat\phi(j)=\int z^{-j}\phi(z)\,dm(z),\qquad
 B_a(\phi)=\sum_j a_j\widehat\phi(-j).
$$
The tests have rapidly decreasing coefficients by integration
by parts. Each pairing is continuous in the product topology
on binary sequences. The sequences for which all these pairings
vanish form a compact set $K$, invariant under shifts since
multiplying a test by a power of $z$ preserves its support.

Two sequences in $K$ agreeing at every negative index coincide.
Indeed let $b$ be their difference. Pair $b$ with
$(1-u/z)^{-1}$ for $|u|\ne1$. Expanding in powers of $u$ inside
and of $1/u$ outside gives $\sum_{j\ge0}b_j u^j$ inside and
zero outside. These functions continue across a common subarc.
To see this choose a smooth $\chi$ supported inside $A$ and
equal to one near a point of $A$. Multiplying the kernel by
$1-\chi(z)$ leaves the pairing unchanged and gives a holomorphic
pairing in $u$ near that point. Indeed the modified kernel
vanishes near the possible pole and its first two angular
derivatives are locally uniformly bounded, so the coefficient
sum converges locally uniformly. The identity theorem gives
$b=0$.

Some finite past of length $l\ge1$ therefore determines the
next bit throughout $K$. Otherwise pairs agreeing on longer and
longer pasts and differing at zero have a convergent subsequence
contradicting uniqueness. The blocks of length $l$ in $K$ have
a deterministic successor. Every block on a bilateral path lies
on a cycle, since some block repeats in its past. Taking
$P=(2^l)!$ gives a common period.

The compact set $\{a:a_0\ne a_P\}$ misses $K$. By continuity
and a finite subcover there are tests $\phi_1,\ldots,\phi_s$
and $\delta>0$ such that on this set
$\max_i |B_a(\phi_i)|\ge\delta$. Apply this to each translate
$a^{(n)}_j=a_{n+j}$. Then
$$
 \delta^2 D_P\le\sum_i\sum_n |w_n B_{a^{(n)}}(\phi_i)|^2 .
$$
For each test $\phi$, the difference between
$w_n B_{a^{(n)}}(\phi)$ and $\widehat{F\phi}(n)$ is
$$
 \sum_j(w_n-w_{n+j})a_{n+j}\widehat\phi(-j).
$$
Its $\ell^2$ norm in $n$ is at most
$\sqrt E\sum_j |j\widehat\phi(-j)|$ by telescoping the weights
and using the triangle inequality. Parseval bounds the sum
of squares of $\widehat{F\phi}(n)$ by
$\|\phi\|_\infty^2\int_A|F|^2\,dm$. This proves (3).

## Applying the pair law

By the [[research/models_computation/tao_power_rate/minimum_pairs|law of orbit minima at a fixed shift (2)]],
for each fixed $k\ge1$ and $t=\lceil5\log_2 X\rceil$ or $\infty$,
$$
 \sum_{1\le n\le X}|h_t(n+k)-h_t(n)|^2
   =(4L_{0,k}\sqrt{\gamma/\pi}\,V+o(1))
      \frac{X}{\sqrt{\log_2 X}},\qquad
 \gamma=1-\tfrac12\log_2 3.                                    \tag{4}
$$
Indeed sum the two parts of the off-diagonal law with exactly
one minimum equal to one. The shift constants are positive,
and the finite test on that page gives $0<\rho<1$ if any
orbit misses one. Assume this case for the estimates.

Extend the indicators by zero to nonpositive indices.
For (2) take the finite horizon in (4) and
$w_n=[1\le n\le X]$. Then $E=2$ and (4) gives $D_k$ directly
for $k=1,P$. If every orbit visits one, the upper bound in
(3) and (4) still give the asserted zero normalized limit.

For (1) use $a=h$ and $w_n=r^{|n|}$, so $E=2(1-r)/(1+r)$.
The nonpositive indices contribute at most $k$ to $D_k$.
Through $\lfloor R\rfloor$ the positive weights stay bounded
below as $R\to\infty$. On $2^j R<n\le2^{j+1}R$ for $j\ge0$
their squares are at most $\exp(-2\cdot2^j)$. Applying (4)
through each upper endpoint and summing gives
$D_k\asymp_k V R/\sqrt{\log_2 R}$ for $k=1,P$. Now (3)
gives (1). If every orbit visits one then $H=0$.

## What a fixed frequency weight can detect

In fact there is one probability measure $\nu$ on the circle with
full support such that for every bounded real mark $f$ with
finitely many defects, putting $F_X(z)=\sum_{1\le n\le X}f(n)z^n$,
$$
 \frac{\sqrt{\log_2 X}}X |(1-z)F_X(z)|^2\,dm(z)
       \ \longrightarrow\ C_1\operatorname{Var}(f)\,\nu
            \quad\text{weakly},                                \tag{5}
$$
where $C_k=4L_{0,k}\sqrt{\gamma/\pi}$ for $k\ge1$ and $C_0=0$.
Variance refers to the limiting distribution on initial intervals.
The same conclusion holds for $H_X$ with variance $V$.

Indeed take the squared norm of $(1-z^k)F_X$. By Parseval the
boundary terms cost $O_f(k)$, so after the same normalization
the limit is $C_k\operatorname{Var}(f)$ by `pair_mark_increment`
and `neighbours_constants` in `paper/parts/p02_two_starts/pair_law.tex`.
For $H_X$ use (4). Thus testing the measure on the left in (5)
against $|1+z+\cdots+z^{k-1}|^2$ gives those limits. Taking
second differences in $k$ recovers all cosine moments and the
sine moments vanish by symmetry. Explicitly
$$
         \int z^k\,d\nu=\frac{C_{k+1}-2C_k+C_{k-1}}{2C_1}
                      \qquad(k\ge1).
$$
For existence take the indicator of visiting five, whose variance
is positive as below, and divide by its limiting mass in (5).
The measures have bounded mass, so weak subsequential limits exist
on the compact circle. The moments determine the limit since
trigonometric polynomials approximate continuous functions uniformly.
The same argument gives (5) for all the stated tests.

Every open arc contains a smaller closed arc of positive length
away from one. Apply (3) to its interior with $a_n$ indicating
an eventual visit to five and $w_n=[1\le n\le X]$. The normalized
masses of that closed arc are bounded below by a positive constant since
$C_P>0$. Thus its limiting measure is positive by the closed set
inequality for weak convergence. Also $\nu(\{1\})=0$ since
$k^2\nu(\{1\})\le C_k/C_1$ and $C_k\ll\sqrt{\ln(2+k)}$ by
the bound for $L_{d,I}$ in the same pair law.

Consequently, for every continuous frequency weight, the
normalized integral in (5) for the first difference has the
same limit per unit variance for the two indicators whenever
both variances are positive. A proof by a fixed weight must
explain why exact invariance forces the variance to vanish.

## The exact equation and the defect at five

With $\omega=\exp(2\pi i/3)$, exact invariance gives
$$
 H(z^3)=H(z^6)+\frac1{3z}\sum_{j=0}^2\omega^j H(\omega^jz^2)
 \qquad(0<|z|<1).                                               \tag{6}
$$
The sum selects indices $3u+2$, giving the terms
$h(3u+2)z^{3(2u+1)}$ after division. The even terms come
from $H(z^6)$. Thus coefficient comparison also recovers
invariance from (6).

Let $f$ indicate passage through five. Its mean $d$ lies
strictly between zero and one by `mark_five_mean` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
The only defect is $f(5)-f(T5)=1$. Its series therefore
satisfies (6) with an extra $z^{15}$ on the right.
By `pair_mark_increment` and `neighbours_constants` in
`paper/parts/p02_two_starts/pair_law.tex`, (4) holds for
$f$ in place of $h_\infty$ with $V=d(1-d)$. Hence its series
has the full growth (1) on every such arc. An argument allowing
this polynomial error in (6) cannot force a zero normalized
lower limit for all binary solutions.
