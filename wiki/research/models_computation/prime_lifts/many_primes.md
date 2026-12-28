---
name: research/models_computation/prime_lifts/many_primes
desc: |
  Count prime successes for a common quotient, either
  in a short window of heights or with disjoint paths
  up to a logarithmic number of extra steps.
tags: []
sources: []
created: 2026-12-26T08:33:27Z
updated: 2026-12-26T08:33:27Z
---

# research/models_computation/prime_lifts/many_primes

***

This is the argument for
[[research/models_computation/prime_lifts/_index|Report 2 on prime lifts]]. Use the
Subspace Theorem for the
[[research/models_computation/prime_lifts/separated_visits|integer visit probabilities]]
and (P) for the
[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights|weighted prime comparison]].
Keep the notation of the reports. Write $E$ for
$n\in P(v)$ or the whole sample, $\sigma=d(P(v))$
or one respectively, $\tau=d(P(v))d(P(1))$,
$\mu=\sigma\tau$. The density bounds in
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
give $\tau\gg 1/m$.

## 1. Forms and sizes

In the weighted comparison take $d_0=\mu/2$, so
$\beta=c_*d_0^2$, $\delta=\beta/100$, $\xi_0=\delta/10000$.
Use the following two choices of forms $L_k(n)=2^k n+m$.

* In the short window take $\ell=\lfloor(\ln X)^{1/5}\rfloor$
  consecutive heights beginning at $k_0=\lfloor a_0\ln X\rfloor$,
  with $a_0$ a sufficiently small absolute multiple of $\xi_0$.
* For disjoint paths take $\ell=\lfloor B^{1/12}\rfloor$
  counts in $[0.53 K,0.57 K]$ with gaps at least
  $\lceil B^{3/5}\rceil$, $K=\lfloor B^{3/4}\rfloor$.
  This fits since $1/12+3/5<3/4$. Use their first realization
  dates on $m$, possible by the
  [[research/models_computation/prime_lifts/positive_proportion|bound $J_K(m)>0.60K$]].
  The dates have at least the same gaps.

Take $W$ to include all odd primes through $(\ln X)^{3/5}$
and all odd determinant primes, omitting $p_0$ in (P).
Each determinant has odd part that of $m(2^{|k-l|}-1)$.
Thus $\ln W=o(B)$, since the log cost beyond small primes
is $O_m(\ell^3)$ or $O_m(\ell^2 K)$ respectively. Choose
a residue modulo $W$ retaining as many forms coprime to
$W$ as possible. By averaging this retains
$s\ge\ell\varphi(W)/W\gg\ell/\ln B$ forms by the
elementary product estimate used in the weighted comparison.
Thus $\ln s\gg\ln B$. Roots are distinct outside $2Wp_0$.

In the second case all forms and rows after the copied
bits have subpower coefficients. The first case needs the
weighted comparison with coefficients through $X^{\xi_0/10}$,
which covers the prime forms and the rows
$3^{J_k(a)}n+T^k a$ by $T^k a\le 2^k a$ and our choice
of $a_0$. Here are the changes to that argument.

* The weight expansion, binary bounds and independent model
  are unchanged. The prime scale $Y$ now satisfies
  $Y\le X^{1+\xi_0/10}$. The progression modulus is still
  $\le X^{3\xi_0}$ and the extra factor $X^{\xi_0/10}$
  leaves the saving $X^{-\delta/40}$ in (6). The short
  translation estimate (7) still costs $O(\sqrt\delta)$
  since $\ln(gH)\le(\delta+\xi_0/10)\ln X$ for a row
  slope $g$.
* For the finite approximation of
  [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|L15400, Sections 5–7]],
  take $\alpha=1-\beta$, $\eta=\beta/2$. There is no
  even prefix in a row after copying. At positive even
  $t\asymp B$ through $B/2$, the model of Section 5 over a
  run of length $l\le\eta B/8$ follows from the uniformity
  of $n\bmod2^{t+l}$ on the ordinary interval up to
  $O(2^{t+l}/X)$. The slope is odd. The fractional mesh
  $2^{-t}$ costs $2^{-t+o(B)}$ at the cuts. For $t>B/2$
  the scaled slope $g3^{t/2-R}2^{-t}$ with the sublinear
  buffer $R$ is at most $X^{-0.09}$. The interval traversed
  has length at least $X^{3\beta/4-o(1)}$ through the
  terminal time $(1-3\beta/4)B/\gamma+O(1)$. Thus the
  continuous comparison in Section 5 still works.
  The rounding and projection use only this single-run
  comparison. The terminal range through $X^{3\beta/4+\xi_0/10+o(1)}$
  still permits $X^{5\beta/6}$ changes, and the integer
  slope does not increase the Fourier cost of substitution.
  This gives the same approximation used in Section 7 of
  the weighted comparison.

## 2. The visit tests

Let $F_k$ test $E$, a visit to $v$ at offset $m$ and a
visit to one at offset one, at height $k$. By (1) of
the [[research/models_computation/prime_lifts/positive_proportion|first argument]], read
these visits on rows $3^{J_k(a)}n+T^k a$ with odd slopes,
and $n$ itself if needed. Each is a function of the first
entrance record at $v$. Since $J_k(m)>0.60k$ whereas
$J_k(1)=\lceil k/2\rceil$ and $\sqrt B=o(k)$ in both lists,
the integer visit law gives ordinary mean $\mu+o(1)$
uniformly. In particular $F_k$ meets the lower bound $d_0$.

Use the weight law $\nu$ and its restriction $\nu_k$ to
$L_k$ prime from the weighted comparison. For the short
window test $F_{k_0}$ under every $\nu_k$. Its mean is
at least $(\mu+o(1))/2$. To transfer to height $k$, compare
the two rows at offset $m$ after copying the respective
numbers of bits. Their exponent difference is at most
$\ell$. In increasing order of slope the second site is
three to this difference times the first plus an integral
intercept, whose absolute value divided by one plus the
slope ratio has log after adding two of size
$O(k_0+\ell+\ln(m+1))$. This uses $T^t m\le 2^t m$.
Through $M=\lfloor B/3\rfloor$ extra steps, by
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
and the binary class bound under $\nu_k$, the failure of
agreement has probability
$$
              O((1+\ell+\sqrt{k_0+\ell+\ln(m+1)})/\sqrt B).
$$
Choose $a_0$ sufficiently small for this to be below
$\mu/8$ eventually. The comparison of the row at offset
one at $k_0$ to every visitor offset at $k$ costs $o_m(1)$
since their intercepts are bounded and the exponent gaps
are $O_m(1+\ell)$. No compared site visits the targets
that early. In the separated case use $F_k$ itself and only
the visitor comparisons at height $k$. Thus if $A_k$
denotes success, uniformly on retained forms we have
$$
              \mathbb E_{\nu_k} F {\bf1}_{A_k}\ge\mu/3,\qquad
              \mathbb E_\nu F\le
               \begin{cases}
                  3\mu &F=F_{k_0}\quad\text{in the short window},\\
                  2\sigma &F={\bf1}_E\quad\text{for disjoint paths}.
               \end{cases}
$$
The upper bounds use (2) of the weighted comparison,
including its application to $E$ alone.

## 3. Paths in the separated case

Check all retained rows simultaneously under each $\nu_k$.
On the $M$ extra steps the post-copy count through any
date $u\le M$ differs from $u/2$ by at most $B^{11/20}$,
and the offset is at most $2^{B^{11/20}}$, except with
probability $o(1)$. Indeed each post-copy slope is odd,
so uniform low bits give fair parity words. Use the
binomial tail $2\exp(-2 B^{11/10}/u)$ for $u>0$ and
the offset mean $u/4$ by conditioning on successive fair
bits. Both error bounds after Markov and binary domination
beat every inverse power of $B$, permitting the union.

The sites through the copied steps exceed $X$. At relative
date $u$ following them the log in base two of the site is
$$
       B+\theta J_k(m)-\gamma u+O(B^{11/20})
$$
by (1) of the first argument and the offset estimate.
The linear term in the site is at least $2^{B-M}$.
Thus the first entrance into $[1,X^{0.97}]$ occurs at
$$
       k+(0.03B+\theta J_k(m))/\gamma+O(B^{11/20})\le k+M .
$$
Both terms increase with $k$ and the gaps dominate the
errors, giving the claimed date separation.

Expose $n\bmod 2^M$ and write $n=b+2^M u$. At absolute
date $t\le k+M$ the site is affine in $u$ of slope
$2^{M+k-t}3^{J_t(L_k(n))}$. Two distinct slopes permit
equality at at most one input. Across dates, pairs and low
words this removes $O(s^2 B^2 2^M)$ inputs, of total
$\nu_k$-mass $o(1)$ by the maximum atom bound in (1)
of the weighted comparison. Equal slopes require equal
relative dates $t-k$ and equal cumulative counts. At
nonnegative relative dates the latter is impossible by
the count gaps. At negative relative dates equal counts
mean every step of $m$ between the two absolute dates
was even. Hence the two intercepts from that orbit are
distinct, and the terms from $n$ coincide by the slope
equality. This excludes all collisions, including equality
of entrance sites. The visits to $v$ must be later.

## 4. Counting the quotients

Impose the path conditions of Section 3 in the separated
case. Their failure costs $o(1)$ per prime law. Integrating
$F$ times the number of retained prime successes against
$\nu$, restricted to these paths when required, gives
$\gg\mu\xi_0\ln s$ by (1) of the weighted comparison
and Section 2. The available $F$-mass is at most $3\mu$
or $2\sigma$. Hence at least half the integral remains
when requiring a sufficiently small absolute multiple of
$\xi_0\ln s$ or $\tau\xi_0\ln s$ successes respectively.
There are at most $s$ forms, so the remaining mass is
at least $X^{-o(1)}$. The second moment bound on the
weights and Cauchy–Schwarz give $X^{1-o(1)}$ distinct
quotients. Since $\xi_0\gg\mu^2$ and $\ln s\gg\ln B$,
these are the reported bounds. The count uses each
prime restriction separately.
