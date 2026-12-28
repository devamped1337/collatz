---
name: theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/ordinary_frequencies
desc: |
  Recover a symmetric measure on the punctured circle from the
  metric on translations. Compare the resulting independent-bit
  mixture and the Walsh measure after a low hit.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/ordinary_frequencies

***

For this part of [[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_index|L15457]] write $L(h)=L(0,|h|)$ for
$h\in\mathbb Z$. We use the translation law from [[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]],
the typical-shift estimate of [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]], and the
[prescription estimate](prescribed_bits.md).

## 1. A representation on the punctured circle

Take the indicator of visiting five from Section 2 of
[the main proof](_proof.md). Define $\sigma_N$ on
$\mathbb T=\mathbb R/\mathbb Z$ by the squared ordinary
Fourier coefficients at the nonzero $j/2^N$ divided by
$V_N$, with the coefficients normalized by uniform averages
on the cyclic group of size $2^N$. This is a symmetric
probability since the mark is real and nonconstant. Parseval
gives
$$
 \int(1-\cos(2\pi h\xi))\,d\sigma_N
   =\frac{\mathbb E(f(x)-f(x+h\bmod 2^N))^2}{2V_N}
   =c_N L(h)+o(c_N)
$$
for each fixed positive integer $h$. Indeed the translation
law applies on the initial segment. Zero, the last endpoint,
and wraparound cost $O((1+h)2^{-N})$.

The finite measures
$\nu_N=c_N^{-1}(1-\cos(2\pi\xi))\sigma_N$ have masses
tending to $L(1)$. Every weak subsequential limit integrates
the continuous functions
$$
 K_h(\xi)=\left|\sum_{j=0}^{h-1}e^{2\pi i j\xi}\right|^2
     =\frac{1-\cos(2\pi h\xi)}{1-\cos(2\pi\xi)}
$$
to $L(h)$, taking $K_h(0)=h^2$. These functions span the
even trigonometric polynomials by second differences, with
$K_0=0$. Their integrals determine a symmetric finite measure
uniquely by uniform approximation. Compactness therefore gives
one limit $\nu$. It has no atom at zero since
$L(h)=O(\sqrt{\ln(2+h)})$ by the affine distance bound.
Consequently
$$
 d\mathcal M(\xi)=\frac{d\nu(\xi)}{1-\cos(2\pi\xi)}
 \quad(\xi\ne0)
$$
is symmetric, positive, locally finite, and has the required
translation integrals. Multiplying another solution by the
denominator and applying the same uniqueness proves equality.
Its total mass is infinite since $L(h)$ is unbounded by
part (b) of L14560.

Write $m_j(\xi)=j\xi\bmod1$. At the translation by $2h$
the fair next maps are translation by $h$ and by $3h$.
The one-step relation of [[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]] gives
$L(2h)=(L(h)+L(3h))/2$. Therefore
$$
 (m_2)_*\mathcal M=\tfrac12(\mathcal M+(m_3)_*\mathcal M)
$$
on the punctured circle. Indeed discard all mass sent to
zero. The two positive symmetric measures have finite
integrals of $1-\cos(2\pi\xi)$, respectively $L(2)$ and
$(L(1)+L(3))/2$, and agree against $1-\cos(2\pi h\xi)$
at every integer $h$. Apply the same uniqueness argument.

## 2. Projected digit laws

For each $\xi\ne0$ include digit $i$ independently with
probability $\sin^2(\pi2^i\xi)$. The probability of missing
all positions below $u$ is
$$
 Z_u(\xi)=\prod_{i<u}\cos^2(\pi2^i\xi)
       =\left|2^{-u}\sum_{v=0}^{2^u-1}e^{2\pi i v\xi}\right|^2 .
$$
The geometric sum gives $Z_u(\xi)\to0$. Thus the mixture
against $\mathcal M$ is a measure $\Lambda_{\rm ord}$ on
nonempty subsets. For independent uniform $u$-bit words
$v,w$ its low-hit mass is
$$
 C'_u=\int(1-Z_u)\,d\mathcal M
     =\mathbb E L(v-w)\sim\sqrt{u/(\pi\gamma)}\sim C_u .
$$
Indeed the absolute difference at each positive $h$ has
probability at most $2/2^u$, and zero has probability $2^{-u}$.
Part (b) of L14560 gives mean-square convergence of
$L(h)/\sqrt u$ to $1/\sqrt{\pi\gamma}$ for uniform
$1\le h\le2^u$. The domination just given transfers it.

For any finite set $S$ the odd-intersection probability at
$\xi$ equals
$$
 \frac{1-\prod_{i\in S}\cos(2\pi2^i\xi)}{2}
     =\tfrac12\mathbb E_{\varepsilon}
               (1-\cos(2\pi H\xi)).
$$
Here $H$ is the absolute signed sum on the card, set to zero
for $S=\varnothing$. Thus the odd mass is $M_S/2$. By (2)
of [the main proof](_proof.md) and the fixed flip identity,
the odd mass for $\Lambda$ is half
$\mathbb E_v D_u(v,v\oplus S)$ whenever $S\subset[0,u)$.
Equation (3) of [the prescription estimate](prescribed_bits.md)
bounds the absolute difference by
$O(k\sqrt{1+M_S}+k^2)$ for $k=|S|$.

Fix $k$ positions among the first $u$. Restrict both measures
to a hit below $u$, project onto these positions and divide
both by $C_u$. All odd masses for sublists are changed by
at most $O((k+k^2)u^{-1/4})$ between the two normalized
measures, since $L(h)\ll\sqrt u$ for $0\le h\le2^u$.
If the total masses differ add their difference to the
smaller at the empty pattern. This leaves every odd mass
unchanged. Now the difference of each Walsh transform is
minus twice the corresponding odd-mass difference. By
orthogonality and Cauchy–Schwarz the sum of the absolute
pattern differences is at most
$$
 O(2^{k/2}(k+k^2)u^{-1/4}).
$$
For $k\le(1/2-\eta')\log_2 u$, fixed $0<\eta'<1/2$,
this tends to zero. Removing the added mass and restoring
the two separate normalizations costs $O(|C'_u/C_u-1|)=o(1)$
only after the inversion. This gives the projected total
variation assertion for the two infinite measures.
