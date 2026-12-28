---
name: theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples
desc: |
  High moments of odd inverse sums have two Dickman
  profiles on intervals and at integer multiples of
  2 pi over log 2. The input height and return depth
  may vary independently. The calculation assumes a
  short interval theorem for real multiplicative functions.
tags: []
sources:
  - "Matomäki and Radziwiłł, Multiplicative functions in short intervals, Annals of Mathematics 183 (2016), Theorem 1"
id: L15518
statement: |
  Take M_n, V_n, G_j, F_j, D_j, kappa and either convention
  on endpoint one from L15517, with all positive odd inputs
  x<=X, 1<=X<=infinity, no smoothness restriction. Thus
  F_j(t) is the squared second norm on odd list j of
  sum_(e=0,1) (-1)^e sum_(S^(n+e)x=y)
  (3^e x 2^(-H_(n+e)(x)))^(it)/x for odd return S and
  shortcut duration H. List 2 tests return within n odd
  steps and list 1 its absence. Put b=min(n,ln X/(2 kappa)).
  Assume Matomaki and Radziwill's Theorem 1 in Multiplicative
  functions in short intervals for the growing-order profiles.
  With independent uniform prime phases, either randomizing
  two or fixing it to one, ||G_j||_p=(D_j+o(1))R_j(b,ln p)
  of L15516 as b and integral p tend to infinity. For uniform
  t in [B,2B] or t=2 pi a/ln 2 at uniform integers B<=a<2B,
  ||F_j||_(p,B)=(D_j+o(1))R_j(b,ln p) as b,p,B tend to
  infinity with p=o(ln B/(ln ln B)^2), p integral. If
  ln ln B>=(2 kappa-o(1))b then the maximum in either
  sample is (D_j+o(1)) kappa^2 b^j as b,B tend to infinity.
  Without the short interval theorem, for integer p>=1 in
  the same range including fixed p as B tends to infinity,
  the 2p norm of sqrt(F_j) differs from the 2p norm of
  sqrt(G_j) at height min(X,B^(1/(10p))) by O(1) uniformly
  in n>=1 and X, and by o(1) for X<=B^10 or X=infinity.
  Randomize two on the interval, fix it to one on the lattice.
  This comparison holds also for the sum over both lists.
  [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L14170, L14171, L15516, L15517]
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_proof|_proof]]: Bound large prime factors by matching products. Center
prime phases at the sign character after subtracting
durations within each endpoint. Transfer to time averages
with a separate moment order for each size interval.

[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/evidence/_index|evidence/]]: Compute a fourth moment by matching inverse frequencies
and by balancing products. An example separates real
frequencies from the lattice.

***

**Two laws govern high moments of the squared difference of
inverse sums, according to whether the endpoint returns within
the observed depth.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$, its odd return $S$, and the
shortcut duration $H_m(x)$ to $S^m x$. At odd depth $n\ge1$
use [[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|L15517's two endpoint lists]] and
either convention on endpoint one. List two tests whether
$S^i y=y$ at some $1\le i\le n$, and list one contains the
remaining allowed odd endpoints. For $1\le X\le\infty$ sum
over all positive odd $x\le X$. For multiplicative unit
phases $U$ on the positive rationals set
$$
 \begin{aligned}
 V_n(U;y)&=\sum_{e=0}^1(-1)^e\sum_{S^{n+e}x=y}
              \frac{U(3^ex\,2^{-H_{n+e}(x)})}{x},\\
 G_j(U)&=\sum_{y\in\mathcal Y_j(n)}|V_n(U;y)|^2,\qquad
 F_j(t)=G_j(v\mapsto v^{\mathrm i t}).
 \end{aligned}
$$
Write $d_C$ for the natural density among all starts of a
component under meetings at possibly unequal dates. Use
$$
 \begin{aligned}
 D_2&=\sum_{C\ {\rm cyclic}}d_C^2/k_C,\qquad
 D_1=\sum_{C\ {\rm escaping}}d_C^2,\\
 \kappa&=\tfrac12\ln(4/3),\qquad b=\min(n,\ln X/(2\kappa)),
 \end{aligned}
$$
where $k_C$ counts odd sites on the cycle. Include the
component of one in $D_2$ exactly when keeping endpoint one.
For the Dickman function $\rho$ of
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]] put
$$
 R_2(b,\ell)=\frac14\left(\int_0^{2\kappa b}\rho(u/\ell)\,du\right)^2,
 \qquad
 R_1(b,\ell)=\frac\kappa2\int_0^{2\kappa b}\rho(u/\ell)^2\,du .
$$

### Growing orders

Assume Theorem 1 of Matomäki and Radziwiłł as in L15516.
Take $p$ a positive integer. Give the primes independent
uniform unit phases and extend by complete multiplicativity.
One may alternatively fix $U(2)=1$ and randomize the odd
primes only. In either case
$$
 \|G_j\|_p=(D_j+o(1))R_j(b,\ln p)
 \qquad (b,p\to\infty).                                       \tag{1}
$$
Use one of the following two probability measures for the
time norm $\|\cdot\|_{p,B}$.

- Take $t$ uniformly on $[B,2B]$.
- Take $t=2\pi a/\ln2$ for a uniform integer $B\le a<2B$.

Then
$$
 \|F_j\|_{p,B}=(D_j+o(1))R_j(b,\ln p)
 \qquad
 \left(b,p,B\to\infty,\quad p=o\left(\frac{\ln B}{(\ln\ln B)^2}\right)\right).
                                                                    \tag{2}
$$
No other relation among $n,X,p,B$ is required. In particular
both formulas include zero coefficients. If
$\ln\ln B\ge(2\kappa-o(1))b$ as $b,B\to\infty$, the maximum
on either sample is
$$
 \max F_j=(D_j+o(1))\kappa^2 b^j .                              \tag{3}
$$

### Comparison at finite orders

Without the short interval hypothesis, suppose $B\to\infty$
and $p\ge1$ is integral in the range of (2), including fixed
orders. Let $G_j^*$ use the smaller height
$\min(X,B^{1/(10p)})$ at the same depth. Randomize two on
the interval and fix it to one on the lattice. Uniformly
in $n\ge1$ and $X$,
$$
 \left|\|\sqrt{F_j}\|_{2p,B}-\|\sqrt{G_j^*}\|_{2p}\right|
 =
 \begin{cases}
 o(1)& X\le B^{10}\text{ or }X=\infty,\\
 O(1)& \text{otherwise}.
 \end{cases}                                                   \tag{4}
$$
The same comparison holds with the sum of the two squares
on each side under the root.

## What it says

When $\ln p\ge2\kappa b$ the factors equal $\kappa^2 b^j$.
When $b/\ln p$ grows without bound, the two profiles have
orders $\ln p$ and $(\ln p)^2$. Thus the moment order can
limit the size detected even after the starting height and
depth cease to do so. The cutoff $X=(4/3)^n$ already gives
the full leading terms in (2).

## What it does not give

The estimate for arbitrarily large finite $X$ in (4)
allows a bounded error. It need not identify a fixed-order
limit along such cutoffs. There is no assertion for all
orders beyond the range of (2), or a bound forcing either
exceptional density to vanish.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171]] computes mean Fourier coefficients
over continuous time uniformly in depth.
[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_index|L15104]] cuts the source of the signed
difference. Here the starting inputs of both dates have a
common height cutoff. [[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]] studies
quadratic means on a lattice for adjacent ternary densities.
Here high powers of the squared endpoint norm are compared
with independent prime phases. The order used to estimate
one octave can be much smaller than the final moment order.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for inverse sums,
inverse frequencies, L14170, L14171, $D_2(t)$, Dickman,
smooth integers, and high moments. The search found the
mean and cutoff comparisons above. No outside literature
search was made.

## Standing

Recorded at tier 0. An Astra working text supplied the prime
model, frequency comparison, and height argument. Two other
Astra readers read it independently of the writer and the
card author. The card author read the entire text and
derived the model bounds, the transfer for both measures,
and the arbitrary height estimates. The source estimates
and label comparison are inputs. The short interval theorem
is assumed through the smooth profile. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]] supplies
the common terms, relative duration bounds, and smooth
tails. [[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|L15517]] bounds the smooth character
sums and gives the matching value at $\chi$.
[[../library/matomaki_2016_multiplicative_functions_short_intervals/theorem_1|Matomäki and Radziwiłł, Theorem 1]]
enters (1)–(3) through those profiles with
$\ell=(1\pm\epsilon)\ln p$. Its library read status is
claims checked. [[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171]] supplies the
retained inputs and continuous spacing argument in its
proof. [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]] supplies the all-site
source and crossing estimates in its proof, used to include
one and to handle the sharp input boundary.

## How to verify

Check the [proof](_proof.md) at the subtraction of a common
duration before phase averaging, the comparison of unequal
integers near a resonance, and the choice of a different
order on each octave. The [[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/evidence/_index|finite check]]
computes fourth powers both by ratios at common endpoints
and by products in the prime model.

## Roadmap

The unrestricted comparison with vanishing error gives
[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_index|limiting moments and a tail law]].
It does not bound the largest sampled value from above
when depth greatly exceeds the sampling scale.
