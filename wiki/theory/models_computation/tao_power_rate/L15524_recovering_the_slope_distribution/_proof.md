---
name: theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_proof
desc: |
  Uniform bounds after grouping by count allow passage to
  fixed orbits. A triangular matrix gives exact recovery.
  A Gaussian approximation gives the continuous tests.
tags: []
sources: []
created: 2026-12-26T11:22:53Z
updated: 2026-12-26T11:22:53Z
---

# theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15524_recovering_the_slope_distribution/_index|the slope recovery formulas]].
We use the count tail and grid comparison of L15523, the
invariant mean of L15521, and the tilted minimum law of L13778.

## 1. Signed weights and fixed orbits

For every test $g$ on $[0,2]$ with $|g|\le1$ the contribution
to $\int g\,d\nu_j$ from $|y|>2^b$ is $O_N((1+b)^{-N})$
for each $N>0$, uniformly in $j$. Indeed the integrand on
sources is a test of $J_j(y)$, so
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|L15523, proof (11)]]
applies. The possible distances have numerators $d$ of parity
$j+1$ between zero and $j+1$. Taking the test to be the sign
of each resulting mass proves the uniform variation bound
after grouping. The source weights themselves need not be
absolutely summed. The constant test has mass two by (12)
there. Alternatively, the finite expression for each $v_d$
is $\lambda^{-1}$ times the sum of (5) of L15523 over the
classes $r\bmod 2^j$ with $|2J_j(r)-j+1|=d$.

A positive orbit either repeats or escapes, since a sequence
of distinct positive integers tends to infinity. On a cycle
of period $P$ and odd count $q$, the $q$ odd ratios are at
most two, with equality only at the site one. Their product
times $2^{-(P-q)}$ equals one. Thus $r_C=q/P\ge1/2$,
with equality only for $\{1,2\}$. Each odd ratio is strictly
greater than $3/2$, so $3^q<2^P$ and $r_C<1/\theta$.
Consequently $0<a_C\le1$, and the transformed argument
$A(|2J_j(y)-j+1|/j)$ tends to $a_C$ on the basin of $C$.

On a positive escape the odd ratios are $(3+o(1))/2$.
Multiplying the ratios gives
$$
 0\le\log_2 T^j y=\log_2 y-j+\theta J_j(y)+o(j).
$$
For $y<0$, $1\le |T^j y|\le |y|3^{J_j(y)}2^{-j}$.
Both cases give $\liminf J_j(y)/j\ge1/\theta$. Thus
the lower limit of the argument of $A$ is at least
$2/\theta-1$, and the transformed value tends to zero.

## 2. Identifying the probability

The positive basins and the escape set form a countable
partition by invariant sets. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
their densities are masses of a single probability measure
on positive integers and therefore sum to one. For any
continuous $f$ on $[0,1]$, give the value $f(a_C)$ to starts
in the basin of $C$ and $f(0)$ to all other nonzero integers.
The resulting function is invariant. Its positive mean is
$\int f\,d\mu$, by first taking a finite list of sets and
bounding the remainder by its density times $\|f\|_\infty$.
The negative side adds $f(0)$ with normalization by $X$.

The uniform tail of Section 1 permits the fixed-orbit limit
in $\int f\circ A\,d\nu_j$. By
[[theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/_index|L15521 (3)]]
the limiting signed sum divided by $\lambda$ is the symmetric
mean just computed. Subtract $f(0)$ to get weak convergence
in (1). For products of continuous tests the corresponding
two-variable convergence follows by multiplication. Uniform
approximation by finite sums of products suffices for any
continuous function on the square since $\|\mu_j\|$ is
uniformly bounded. For example, interpolate on a rectangular
mesh with products of the linear hat functions in each variable.
This proves the pair integral assertion.

The law has positive mass at one by
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|the fertile head argument in L15523, Section 4]].
If some positive start misses one, the same argument gives
positive mass to the complement, whose slopes are all strictly
below one. The integral in (1) is then positive. If all starts
reach one the law is $\delta_1$.

## 3. Two observations of the same measure

In [[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_index|L15523 (4)]]
the doubled displacement of the binomial factor is
$-(2J_j(y)-j+1)$. Reflection of the atom about its center
leaves it unchanged. Thus
$$
 b_i D_{j,i}(F)=\lambda \sum_d p_i((i-d)/2)v_d .
$$
The terms with $d>i$ vanish. The first equation at odd $j$
uses $i=0$ and $p_0(0)=1$, and at even $j$ uses $i=1$.
The diagonal is $2^{-i}$ in either parity. This proves (2).

Now fix $l\ge1$. For $i=i_l=j^2/l+O(1)$ and $0\le d\le j+1$
on the parity lattice, Stirling gives, uniformly,
$$
 \frac{p_i((i-d)/2)}{b_i}=\exp(-d^2/(2i))+o_l(1)
                =\exp(-l(d/j)^2/2)+o_l(1).
$$
Indeed $d=O_l(\sqrt i)$, so the logarithmic expansion at the
central index has error $O_l(1/i+d^2/i^2+d^4/i^3)$, also
when the maximal mass is one half-step from the center.
Use the variation bound to obtain (3) for $F$. By
[[theory/models_computation/tao_power_rate/L15523_adjacent_dyadic_grids/_proof|L15523, proof (6)]]
the common integral cancels and replacing $F$ by $G$ changes
$D_{j,i}$ by $O(2^{-i}p_n(n/2)/b_i)=O(2^{-i})$.

The map $x\mapsto e^{-x^2/2}$ is a homeomorphism from $[0,2]$
onto $[e^{-2},1]$. Choose a polynomial $Q(z)=\sum_{l=0}^L q_l z^l$
so that $Q(e^{-x^2/2})$ approximates $f(A(x))$ uniformly to
within $\epsilon/(1+\sup_j\|\nu_j\|)$. Such polynomials exist
by uniform polynomial approximation of a continuous function
on an interval. Taking $c_0=2q_0-f(0)$ and $c_l=q_l/\lambda$
for $l\ge1$ gives (4) by (1) and (3). The polynomial is fixed
before letting $j$ grow. No individual limit for the exponential
tests is required. Products of the resulting expressions recover
the integral in (1) to arbitrary limiting accuracy by the same
mesh approximation as in Section 2.
