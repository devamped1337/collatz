---
name: theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_proof
desc: |
  Stabilize the endpoint lists on finitely many transported
  sources. Control fixed-order products by divisor sums.
  Choose depth independently on each compact interval and
  bound a tail using two nearby logarithmic orders.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_proof

***

For [[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_index|L15519]] use
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_proof|the source approximation of L14170]]
and [[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_index|the two finite-order comparisons of L15518]].
Delete endpoint one throughout.

## 1. Two local limits

Let $L_t$ transport along $S$ with factor
$(3x/(3x+1))^{\mathrm i t}$ at $x$. With $g(x)=1/x$ the
vector $d_n=L_t^n(L_t-I)g$ has the same coordinate moduli
as the vector on the card. This follows by multiplying
the factors along each path. Equations (1), (2), and (4)
of L14170's proof, also `mass_source` in
`paper/parts/p04_backward_tree/inverse_mass.tex`, give
$$
 d_n=\beta_{n+1}+\sum_{i=0}^n L_t^{n-i}\sigma_i(t),\qquad
 \|\beta_{n+1}\|_2\ll(2/3)^{n/2},\qquad
 \sum_{i,x}\sup_{|t|\le R}|\sigma_i(t)(x)|<\infty
$$
for every fixed $R$. We may delete site one after transport
since it is fixed under $S$.

Fix a compact interval and keep finitely many source pairs
$(i,x)$, making the omitted sum of suprema arbitrarily
small. This bounds the second norm of their transported
error even after projection. Each retained source eventually
disappears at one, belongs permanently to list two on an
extra cycle, or belongs permanently to list one on escape.
Indeed a fixed extra cycle is recognized when $n$ exceeds
its odd period. Pairs that coincide at the adjusted dates
$n-i$ continue together. Their relative phases then stay
fixed since all subsequent factors agree. After a finite
date all mergers of retained pairs that ever occur have
occurred. The two projected norms of this finite sum are
therefore constant in $n$ thereafter, simultaneously on
the compact interval.

This proves local uniform convergence of each projected
norm, hence of its square since the norms are locally
bounded. The sum is $\mathcal D_2(t)^2$ by L14170. If
$D_j=0$, positivity of all densities in
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|L15516, Section 2]] leaves no components
of that type. The corresponding finite sum eventually
vanishes, hence $f_j$ is identically zero.

## 2. Fixed-order limits

Fix integer $p\ge1$ and one sample. Apply L15518 (4) to
the chosen list or their union at unrestricted input height.
The error in the $2p$ norm of the square root is $o(1)$
as $B\to\infty$ uniformly in $n$. The prime comparison has
height $X_*=B^{1/(10p)}$, with two fixed to one only for
the lattice.

At fixed $B$ expand the prime expectation of the $p$th
power of that square. A tuple consists of $p$ ordered
pairs of terms, with one term on each side per pair.
For a pair $(x,e),(z,f)$ the test requires
$S^{n+e}x=S^{n+f}z>1$ on the chosen lists. Once the paths
meet they remain together. They may subsequently reach
one, but cannot leave it. For a surviving pair the list
is eventually permanent by Section 1 and the difference
$H_{n+e}(x)-H_{n+f}(z)$ stays fixed from meeting onward.
Each tuple eventually contributes zero or passes all
endpoint tests permanently. In the latter case its
matching of prime exponents stabilizes.

There is a summable absolute majorant independent of $n$
and $X_*$. The product of the starts with all powers of
three removed must be the same on the two sides since
these starts are odd. Drop every other restriction, sum
over the two date indices and the powers of three at each
input, and denote the common stripped product by $m$.
The resulting bound is
$$
 3^{2p}\sum_{m\ge1}\frac{d_p(m)^2}{m^2}<\infty,\qquad
 d_p(q^a)=\binom{a+p-1}{p-1}\quad(q\ {\rm prime}).
$$
Indeed $d_p$ counts ordered factorizations into $p$ positive
integers and is multiplicative. For fixed $p$ the local
factor at $q$ equals $1+O_p(q^{-2})$ by polynomial growth
of the displayed binomial coefficient.

Now take $n\to\infty$ at fixed $B$ on both sides of the
comparison. The time norm tends to $\|H\|_{p,B}^{1/2}$
by Section 1. The stabilized tuple sum gives the limit
of the prime moment before its $2p$th root. As $B\to\infty$
this sum converges by the majorant, since $X_*\to\infty$.
The error bound then proves existence of $N_p(H)$ for
each sample. No uniform meeting date has been used.

## 3. Growing orders

We first evaluate the integral of $\rho$. By
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|L15516, Section 5]] the function has
factorial decay, and with value zero at negative arguments
it satisfies $u\rho(u)=\int_{u-1}^u\rho(t)\,dt$ for $u>0$.
Set $A(s)=\int_0^\infty e^{-su}\rho(u)\,du$ for $s\ge0$.
Integration and differentiation give
$$
 -A'(s)=\frac{1-e^{-s}}s A(s)\quad(s>0),\qquad
 sA(s)\longrightarrow1\quad(s\to\infty).
$$
The last limit follows from $\rho=1$ on $[0,1]$. Hence
$$
 \ln A(0)=\lim_{m\to\infty}
 \left(\int_0^m\frac{1-e^{-s}}s\,ds-\ln m\right)=\gamma .
$$
For the second equality replace $e^{-s}$ in the integral
by $(1-s/m)^m$. The new integral is the harmonic sum
$\sum_{i=1}^m1/i$ by the finite geometric series. The
difference tends to zero by dominated convergence. Its
integrand is bounded by one up to $s=1$ using
$(1-s/m)^m\ge1-s$, and by $e^{-s}/s$ thereafter.
Thus $\int_0^\infty\rho=e^\gamma$.

For each $B,p$ choose $n$ separately so large that both
squares differ from their limits by at most $1/p$
uniformly on the compact sample, with $n\ge p$. Then
$n/\ln p\to\infty$. Apply L15518 (2) on each list, which
uses the indicated short interval hypothesis. After setting
$u=t/\ln p$ in the two profile integrals this gives
$$
 \|f_2\|_{p,B}=(c_2+o(1))(\ln p)^2,\qquad
 \|f_1\|_{p,B}=(c_1+o(1))\ln p .
$$
Both integrals are positive since $\rho=1$ through one.
Terms with zero coefficient vanish identically by Section 1.
If both are present, positivity bounds the norm of the sum
below by the larger norm, and the triangle inequality
bounds it above by the sum of the norms. This proves the
joint equivalent for all choices of $H$.

For the fixed-order limits choose $B$ separately for each
$p$ so that the norm is within $1/p$ of its limit and
$p(\ln\ln B)^2/\ln B\le1/p$, with $B\to\infty$. The joint
equivalent gives the same equivalent for $N_p(H)$.

## 4. The tail

Assume $c_a>0$. Fix $0<\delta<1$ with
$(1+\delta)(1-\epsilon)<1$ and take
$$
 p_-=\lfloor e^{(1-\delta)z}\rfloor,\qquad
 p_+=\lceil e^{(1+\delta)z}\rceil,\qquad T_z=c_a z^a .
$$
The restriction on $z$ puts both orders and $2p_+$ in
range. Markov's inequality gives
$$
 \Pr_B(H>T_z)\le(\|H\|_{p_-,B}/T_z)^{p_-}
                  \le e^{-c_\delta p_-}
$$
for some $c_\delta>0$, since the ratio tends to
$(1-\delta)^a<1$. At $q=p_+$ the ratio instead tends to
$(1+\delta)^a>1$. Thus the part of $\mathbb E_B H^q$
below or at the threshold is at most $T_z^q$, a vanishing
fraction of the whole. Cauchy–Schwarz on the remaining
part gives
$$
 \Pr_B(H>T_z)\ge
 \frac14\left(\frac{\|H\|_{q,B}}{\|H\|_{2q,B}}\right)^{2q}
 \ge e^{-C_\delta q}
$$
for large $z$, since the norm ratio tends to one. Take
two logarithms of the reciprocal bounds and let $\delta$
decrease to zero to get (2) of the card. Finally take
$p=\lfloor\ln B/(\ln\ln B)^3\rfloor$ in (1). The maximum
is at least this norm and $\ln p\sim\ln\ln B$, giving
the stated lower limit.
