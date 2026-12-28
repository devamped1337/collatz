---
name: theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/sums
desc: |
  Bound the fourth power integral of a single head transform.
  Sum the interpolated estimates for pairs and use separated
  samples for the discrepancy bound.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/sums

***

Continue the [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof|proof]] of [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|L15460]].
We use the elementary head count and single-label estimates
in the [[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|proof of L15452]], including its (25).

## Keeping both head masses

Every transformed law in the convolution and discrepancy
statements is dominated by a sum with at most two copies per
$z\in\mathcal H$. Each copy takes the actual mark to $z$ on
$\Lambda=z$, dilates it within $[D_*,1/D_*]$, restricts the
result to $[D_*,1]$, and applies the chosen change of coordinate.
Indeed a visit at or after the minimum appends the fixed first
visit from $z$ to the target. For an earlier visit the minimum
lies at $z=\Lambda(y)$ and its fixed final segment is divided
out. For escape use the single forward factor $D_\infty(z)$.
This is the domination in L15452, valid for measures by
nonnegative continuous tests and truncation of the landing
tail. Write $\chi_z$ for one such transformed copy.

Translate its range into a fixed bounded interval for the
following estimate, which involves a derivative. Translation
leaves the Fourier moduli unchanged. For each $R>0$, $K\ge2$,
$$
 \int_{-K}^K (|\widehat\chi_z|^2+|\widehat\chi_z'|^2)\,dt
       \ll_R \frac{\sqrt{\ln(2K)}}{z}+(\ln(2K))^{-R}.           \tag{6}
$$
Indeed L15452 (25) gives the sum of squares of cell masses at
mesh $1/K$ bounded by the right side divided by $K$. Use
$b=\lceil\log_2 K\rceil$, taking the inverse-log exponent
large enough. The cells pull back to intervals of comparable
lengths by the derivative bounds. Majorize the frequency
cutoff by twice $(1-|t|/(2K))_+$. Its Fourier transform is
$O(K(1+K|s|)^{-2})$ by direct integration. Sum the resulting
double integral over pairs of cells by their index difference
$j$. Use Cauchy–Schwarz on their masses at each $j$, then sum
$(1+|j|)^{-2}$. The same argument with the bounded weight
$-2\pi i s$ yields the derivative term.

For small $v>0$, the set $|\widehat\chi_z|>v$ requires
$z\ll1/v$. For any fixed $0<\delta<1$, by (5) it is inside
$[-K,K]$ with
$$
           \ln K=C_\delta((vz)^{-2}+v^{-2\delta}).
$$
Choose $R$ in (5) so $2\delta(R+1/2)>1$. In (6) take $R$
large enough to absorb the final term into $1/z$. Chebyshev
now bounds the length of this set by
$$
      O_\delta(z^{-2}v^{-3}+z^{-1}v^{-2-\delta}).
$$
Larger $v$ involve only bounded $z$ and are absorbed by
changing the constant. Integrating against $4v^3\,dv$ up to
$O(1/z)$ gives $\|\widehat\chi_z\|_4^4\ll_\delta z^{-3+\delta}$.
Thus by Hölder and Plancherel two copies have convolution
density of second norm $O_\delta((zz')^{-(3-\delta)/4})$.
Its first norm is $O((zz')^{-1})$. Interpolation to $L^p$
costs $O_\delta((zz')^{-q})$ with
$$
                 q=1-\frac{1+\delta}{2}(1-1/p).
$$
For $1<p<1/(1-2\eta)$ take $\delta$ small so $q>1-\eta$.
There are $O(2^{(1-\eta)j})$ heads in octave $j$ by L15452.
Sum the bounds in $L^p$ over both lists. The finite mass
sum identifies the resulting measure. Positivity and
domination prove the uniform claim for the original pair.
The range includes $21/20$. Indeed $3^{200}<2^{317}$ gives
$\beta=15/(16\theta)>0.591$ and $\ln2<0.694$ follows by
summing the first six terms of $\exp(0.694)$. Integrating
$-H_2''(x)\ge4/\ln2$ twice from $1/2$ gives
$\eta\ge2(\beta-1/2)^2/\ln2>1/42$.

## Sampling a fixed integer sequence

For any set of frequencies with pairwise distances at least
one, the sum of squared Fourier moduli of $\chi_z$ in $[-K,K]$
is $O(\sqrt{\ln(2K)})$. Apply (6) at $K+1$ on the disjoint
intervals of radius $1/3$ around those frequencies. The value
at the center is bounded in square by a constant times the
integral of the squares of the function and its derivative
there, by the fundamental theorem of calculus and Cauchy–Schwarz.
By (5) the values exceeding $v\in(0,1)$ in modulus lie within
$\exp(C/v^2)$ in absolute frequency. Thus there are $O(v^{-3})$
such values. Summing in decreasing order, any $N$ of the moduli
sum to $O(N^{2/3})$.

For each integer $h\ge1$ and each block of $N$ distinct
positive integers $b_i$ we obtain
$$
     \int \left|\sum_i e(hb_i s)\right|^2d\chi_z(s)\ll N^{5/3}.
$$
Expand and apply the preceding bound to $h(b_i-b_j)$ for
each fixed $i$. This uses only Fourier moduli, so the range
translation before (6) has no effect. Through index $2^j$,
the maximum of the absolute sums over prefixes has $L^2(\chi_z)$
norm $O(2^{5j/6})$. A prefix splits into at most one aligned
block per dyadic size $2^l$. Bound the maximum at that size
by the square root of the sum of squares over the $2^{j-l}$
blocks. The resulting norm bounds $O(2^{j/2+l/3})$ sum to
the asserted value.

We include an elementary discrepancy bound. Convolve the
indicator of the $J^{-1/2}$ enlargement of an arc with the
nonnegative Fejér kernel $J^{-1}|\sum_{m=0}^{J-1}e(mt)|^2$.
Its mass outside distance $J^{-1/2}$ of zero is $O(J^{-1/2})$
by the geometric series. Adding that error majorizes the
original indicator. The constant coefficient differs from
the arc length by $O(J^{-1/2})$ and the other coefficients
are $O(1/|h|)$ for $0<|h|<J$ and zero beyond. Use the
complement for the reverse inequality. Consequently
$$
 nD_n(s)\ll n/\sqrt J+\sum_{1\le h<J}
                 \left|\sum_{i=1}^n e(hb_i s)\right|/h.
$$
Taking $J=2^j$ gives a second norm bound
$O((1+j)2^{5j/6})$ for the maximum of $nD_n$ through $2^j$.
Chebyshev with the additional factor $(1+j)^{1/2+\epsilon}$
and Borel–Cantelli give the stated rate between successive
powers of two. Intersect over positive rational $\epsilon$
and use the countable domination above. The normality
assertion follows by taking all integer power sequences
and testing digit intervals.
