---
name: theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map
desc: |
  The skew transfer for odd returns has a disk of essential
  spectrum and at most one spectral point outside it. For
  3x+1 the square-root metric gives the sharp rate of convergence
  to a projection. The first moment loses the gap. Integer atoms
  and a Hilbert space of residue distributions give different
  spectra. The gap gives no pointwise descent.
tags: []
sources: []
id: L15381
statement: |
  Use A=3 or 5 and odd integral c. For g>=1 set a_g=A/2^g,
  h_g(x)=(2^g x-c)/A, b_g(y)=(Ay+c)/2^g, B_g=(b_g,b_g)
  acting coordinatewise on Y=Z_A x I with I=[0,infinity)
  if c>0 and I=R otherwise. The metric on Y is A-adic distance
  plus the delta power of the real distance. Take E=C delta_(0,0) plus
  the completion of finite zero-mass point sums in dual
  Lipschitz norm, with sum norm. On complex 1/2-Holder E-valued
  functions on odd 2-adics (distance twice the 2-adic one)
  use the sum of sup norm and seminorm.
  Write M(p)=A^p/(2^(1+p)-1), sigma=Re p. For 1/2<=delta<=1
  and -1/2<=sigma<=1-delta, the transfer
  sum_g 2^(-g) a_g^p (B_g)_* f(h_g x) has essential spectrum
  (modulo compacts) the closed disk centered at 0 of radius
  R=M(sigma+delta). Its spectrum is that disk union {M(p)},
  with M(p) simple if outside. For 0<sigma+delta<1, R<1 for
  A=3 and R>1 for A=5. For A=3, delta=1/2, p=0 the kth power
  has distance between R^k and C(c) R^k from its rank-one
  limit (k>=1), given by mean binary mass times a constant
  invariant vector of mass one. For c>-A and Re t>=0,
  on ell^1 of positive odds, S(n)=b_g(n) at g=v_2(An+c),
  e_n -> (S(n)/n)^t e_(S(n)) has spectrum and essential
  spectrum the closed disk of radius (A/2)^Re(t) about zero.
  For A=3, c=1, Re p>-1, discard the real coordinate. Act
  by the same transfer on the Hilbert tensor of binary tests
  with ternary distributions, or by sum_g a_g^(1+p) times
  pullback by b_g on ternary tests. Squared Haar L2 norms on
  precision differences j>=0 (mod 2^(j+1) or 3^j) have weights
  exp(2j^3) for tests and reciprocal weights for distributions.
  For these two operators U respectively put m=M(p), 3M(p).
  Each has singular values summable to every positive power,
  spectrum {0,m} with m simple, and det(I-zU)=1-zm for all z.
  Neither operator continues meromorphically across any point
  of Re p=-1. [map: odd return for Ax+c]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T10:19:08Z
updated: 2026-12-26T10:19:08Z
---

# theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_proof|_proof]]: Split off the binary mass and construct approximate eigenvectors
from distant real atoms and binary cylinders. On integers use
two paths with the same final image. After removing the real
coordinate, order finite matrices by the two precisions.

[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/_index|evidence/]]: Check the radius inequalities, conjugate phases, paired integer
chains and characteristic polynomials of two residue operators.

***

**Keeping the real coordinate gives a disk of essential spectrum.
For $3x+1$ its radius is the exact exponential rate at the half
moment and reaches one at the first moment.**

## Statement

Fix $A\in\{3,5\}$ and an odd integer $c$. Let $X_2=1+2\mathbb Z_2$
have distance $2|x-x'|_2$ and normalized Haar measure $m_2$. Use
$$
 Y=\mathbb Z_A\times I,\qquad
 I=\begin{cases}
 [0,\infty) & c>0,\\
 \mathbb R & c<0,
 \end{cases}
$$
$$
 o=(0,0),\qquad D((z,y),(z',y'))=|z-z'|_A+|y-y'|^\delta .
$$
For $g\ge1$ define
$$
 a_g=A2^{-g},\quad h_g(x)=(2^gx-c)/A,\quad
 b_g(y)=(Ay+c)2^{-g}.
$$
Write $\psi_g$ for $b_g$ on $\mathbb Z_A$ and
$B_g(z,y)=(\psi_g(z),b_g(y))$. The skew map sends
$(h_g x,z,y)$ to $(x,B_g(z,y))$. The omitted binary point
$-c/A$ has no forward branch.

For complex point sums $\nu$ of total mass zero on $Y$ use
$$
 \|\nu\|_0=\sup_{\phi(o)=0,\ \operatorname{Lip}_D\phi\le1}
                 |\nu(\phi)|
$$
with complex tests and bilinear pairing. Call the completion
$E_0$. Allow arbitrary mass by taking
$E=\mathbb C\delta_o\oplus_1 E_0$. Use the sum of supremum norm
and Hölder seminorm on $\mathcal B=C^{1/2}(X_2,E)$.

**Skew transfer.** For $\sigma=\Re p>-1$ take
$$
 \begin{aligned}
 w_g&=2^{-g}a_g^p,\qquad M_A(p)=\frac{A^p}{2^{1+p}-1},\\
 V_g f(x)&=(B_g)_* f(h_g x),\qquad
 \mathcal A_p=\sum_{g\ge1} w_g V_g .
 \end{aligned}
$$
All powers of positive reals use real logarithms. Let
$\mathbb D_r=\{\lambda\in\mathbb C:|\lambda|\le r\}$ and take
essential spectrum in the quotient by compact operators.
Assume
$$
 \frac12\le\delta\le1,\qquad -\frac12\le\sigma\le1-\delta .
$$
Then for $R=M_A(\sigma+\delta)$,
$$
 \begin{aligned}
 \operatorname{Spec}_{\rm ess}(\mathcal A_p)&=\mathbb D_R,\\
 \operatorname{Spec}(\mathcal A_p)&=\mathbb D_R\cup\{M_A(p)\}.
 \end{aligned}                                                     \tag{1}
$$
An exterior point is algebraically simple. For
$0<\sigma+\delta<1$ we have $R<1$ for $A=3$ and $R>1$
for $A=5$. At $\sigma+\delta=0,1$ the radii are $1,A/3$,
respectively.

For $A=3$, $\delta=1/2$, and $p=0$, there is an invariant
vector $v\in E$ of mass one, constant as a function of $x$.
With $m(x)$ the mass of $f(x)$, set
$\Pi f=v\int m\,dm_2$. For all $k\ge1$,
$$
 R^k\le\|\mathcal A_0^k-\Pi\|\le C_c R^k,\qquad
 R=\frac{\sqrt3}{2\sqrt2-1}.                                      \tag{2}
$$

**Integer atoms.** Require $c>-A$. On the positive odd integers
write $S(n)=b_{g(n)}(n)$ with $g(n)=v_2(An+c)$. On their
complex $\ell^1$ put $U_t e_n=(S(n)/n)^t e_{S(n)}$. For
$\Re t\ge0$,
$$
 \operatorname{Spec}_{\rm ess}(U_t)=\operatorname{Spec}(U_t)
 =\mathbb D_{(A/2)^{\Re t}}.                                      \tag{3}
$$

**Residue tests and distributions.** Take $A=3$, $c=1$,
$\Re p>-1$, and $s=1+p$. Work on $X_2$ or $\mathbb Z_3$ with
Haar probability. Precision $j\ge0$ means reduction modulo
$2^{j+1}$ or $3^j$, respectively. Let $f_j$ be the orthogonal
difference in $L^2$ at precision $j$ from precision $j-1$,
starting with the constant part $f_0$. On each space complete
the locally constant tests in the norm
$$
 \|f\|_+^2=\sum_{j\ge0}e^{2j^3}\|f_j\|_2^2.
$$
The bilinear dual has the reciprocal weights. Denote the two
test spaces by $H_2^+,H_3^+$ and the ternary dual by $H_3^-$.
For pullback $h^*f=f\circ h$ and its transpose $h_*$ take
$$
 \begin{aligned}
 \mathcal C_p&=\sum_{g\ge1}w_g\, h_g^*\otimes(\psi_g)_*
       &&\text{on } H_2^+\widehat{\otimes}_2 H_3^-,\\
 K_s&=\sum_{g\ge1}a_g^s\psi_g^*
       &&\text{on } H_3^+ .
 \end{aligned}
$$
For $U=\mathcal C_p$ use $m=M_3(p)$, and for $U=K_s$ use
$m=3M_3(p)$. Each has singular values summable to every
positive power, and
$$
 \operatorname{Spec}(U)=\{0,m\},\qquad
 \det(I-zU)=1-zm \quad(z\in\mathbb C).                            \tag{4}
$$
Here $m$ is algebraically simple. Neither operator family
continues meromorphically across any point of $\Re p=-1$.

## What it says

The gap $g$ selects the binary inverse and both forward
coordinates together. At $p=0$ the transfer transports densities
in the binary variable. For $A=3,c=1$, on inputs constant in
that variable, the ternary marginal acts on locally constant
tests by transposition of $K_s/3$.
The determinant in (4) belongs to the specified Hilbert spaces.
The operator in (1) is never compact in the stated ranges.

## What it does not give

A single positive integer has no binary Haar density. The
projection in (2) gives no pointwise descent and (3) has no
isolated leading eigenvalue. Fixed ternary precision allows
exponential convergence in (2) for every bounded test at that
precision. A test distinguishing the last digit at precision
$j$ can cost order $3^j$ in Lipschitz norm. Equation (2) alone
gives no uniform rate for unrestricted growing precision.

## What was on file and what is new

At $A=3,c=1,p=0$ the projected transfer on ternary Haar
densities is the geometric transfer of
[[theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_index|L15048]].
That result computes essential norms of powers and radii on
Haar $L^q$ for $1<q<\infty$. The norm here allows nearby
opposite atoms to cancel, and (1) retains the real slope.
[[theory/g0_cycles/L1130_hardy_cycle_transfer_obstruction/_index|L1130]]
proves failure of Fredholmness at one for the shortcut on
counting $\ell^2$.
[[theory/models_computation/tao_power_rate/L14211_singular_values_on_a_single_arrival_set/_index|L14211]]
studies singular values for bounded words of integer operators
compressed to arrival sets. Equation (3) gives a whole disk for
the weighted odd return on counting $\ell^1$. The companion
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_index|L15380]]
uses the $3x+1$ branches in a stopping problem.

**The search behind "new".** On 2026-12-26 the Markdown
search covered the ledger, theory, research, and library for
essential spectrum and norm, Lipschitz-free spaces, the
Calkin algebra, Fredholm determinants, precision shells,
skew transfers, and Schatten classes. No literature survey
or priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. Supplied working
text gives the three settings and their spectral arguments.
An anonymous prior reader reported checking the arguments.
The writer and prior reader models and their independence
from one another and the card author are unestablished.
A separate Astra reader reconstructed the disk for $\delta=1/2$
and $|\sigma|\le1/128$, and for $\delta=1$ and $\sigma=0$,
as well as the atomic and Hilbert space arguments. A second
Astra reader checked the operator bounds used for stopping.
That reading did not require the lower essential inclusion
or the determinants.

The Astra card author rederived all three arguments, extended
the disk to the displayed region by convexity, obtained
the endpoint rate (2) by summing the geometric bounds, and
imposed the positivity hypothesis in (3). No step relies
on a reader report alone. No formal proof or independent
verification record is filed.

**Dependency roles.** The proof uses elementary norm estimates,
complex analysis, and basic Hilbert space facts. All linked
claims above are comparisons.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_proof|proof of the three spectra]].
Run the [[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/main.py
```

## Roadmap

To use the projection at growing precision, one needs control
of the observables after their Lipschitz costs are included.
A pointwise integer argument would also have to control
concentration on a single input. The lower bound in (3) uses
varying starts with arbitrarily long rises. It leaves the
eventual behavior of each fixed integer undecided.
