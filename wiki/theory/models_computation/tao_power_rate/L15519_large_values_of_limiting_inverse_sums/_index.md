---
name: theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums
desc: |
  Above endpoint one the limiting inverse square has a
  double logarithmic tail under the short interval input.
  Separate endpoint lists retain the escape tail even in
  the presence of extra cycles.
tags: []
sources:
  - "Matomäki and Radziwiłł, Multiplicative functions in short intervals, Annals of Mathematics 183 (2016), Theorem 1"
id: L15519
statement: |
  Use the two squared inverse differences F_j(t) of L15518
  at odd depth n with unrestricted positive odd inputs and
  endpoint one deleted. Write f_j(t)=lim_(n->infinity) F_j(t),
  f=f_1+f_2. The limits exist locally uniformly. For j=2
  put D_2=sum d_C^2/k_C over extra cycles of odd period k_C.
  For j=1 put D_1=sum d_C^2 over escaping components. Each
  d_C is the natural density among all positive starts of
  a component under meetings at arbitrary dates. For H equal
  to f_j or f let a be the largest index represented in H
  with D_a>0. If there is none H vanishes identically. Take
  normalized length on [B,2B] or uniform t=2 pi m/ln 2 at
  integers B<=m<2B. For every fixed integer p>=1 the limit
  of ||H||_(p,B) exists separately on each sample.
  Assume Matomaki and Radziwill's Theorem 1 in Multiplicative
  functions in short intervals for the following conclusions
  when a exists. Put c_2=D_2 exp(2 gamma)/4 with Euler's
  constant gamma and c_1=(ln(4/3)/4) D_1 integral_0^infinity
  rho(u)^2 du with the Dickman function of L15516. Then
  ||H||_(p,B)~c_a (ln p)^a for integers p tending to infinity
  with B and p=o(ln B/(ln ln B)^2). The fixed-order limits
  have the same equivalent as p tends to infinity. For fixed
  0<epsilon<1 and z tending to infinity with z<=(1-epsilon)
  ln ln B, ln ln(1/Pr(H>c_a z^a))~z in either sample. Also
  liminf_(B->infinity) max H/(ln ln B)^a>=c_a in each sample.
  [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L14170, L15516, L15518]
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/_proof|_proof]]: Stabilize the endpoint lists on finitely many transported
sources. Control fixed-order products by divisor sums.
Choose depth independently on each compact interval and
bound a tail using two nearby logarithmic orders.

[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/evidence/_index|evidence/]]: Check duration differences until disappearance at one.
Compare matched products at three small orders with
the divisor majorant for fixed moments.

***

**A positive cycle term forces quadratic growth in the
logarithm of the moment order. The escaping part has linear
growth on that scale whenever it is present.**

## Statement

Let $Sx$ be the odd part of $3x+1$ for positive odd $x$,
with $H_m(x)$ the duration to $S^m x$ in shortcut steps of
$T(2x)=x$, $T(2x+1)=3x+2$. At depth $n$ put odd $y>1$
on list two if $S^i y=y$ for some $1\le i\le n$, and on
list one otherwise. Always delete endpoint one here. For all
positive odd inputs, without a height or prime cutoff, use
[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_index|the two squares of L15518]]
$$
 F_{n,j}(t)=
 \sum_{y\in\mathcal Y_j(n)}
 \left|\sum_{e=0}^1(-1)^e\sum_{S^{n+e}x=y}
       \frac{(3^ex\,2^{-H_{n+e}(x)})^{\mathrm i t}}x\right|^2 .
$$
There are locally uniform limits
$$
 f_j(t)=\lim_{n\to\infty}F_{n,j}(t),\qquad
 f(t)=f_1(t)+f_2(t)=\mathcal D_2(t)^2
$$
with $\mathcal D_2$ as in [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]].

Let $C$ range over components under meetings at arbitrary
dates and $d_C$ be the natural density among all positive
starts. Define
$$
 D_2=\sum_{C\ {\rm with\ extra\ cycle}}d_C^2/k_C,\qquad
 D_1=\sum_{C\ {\rm escaping}}d_C^2
$$
where $k_C$ is the least period under $S$. For the continuous
Dickman function $\rho$ of [[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]] and
Euler's constant $\gamma$, put
$$
 c_2=\tfrac14 e^{2\gamma}D_2,\qquad
 c_1=\tfrac14\ln(4/3)D_1\int_0^\infty\rho(u)^2\,du .
$$

Choose $H=f_1$, $f_2$, or $f$. Let $a$ be the largest
index represented in this choice with $D_a>0$. If there
is none, $H$ vanishes identically. Use either normalized
length on $[B,2B]$ or uniform sampling at
$t=2\pi m/\ln2$ for integers $B\le m<2B$. For every fixed
integer $p\ge1$ the limit
$$
 N_p(H)=\lim_{B\to\infty}\|H\|_{p,B}
$$
exists separately for each sample.

Assume Theorem 1 of Matomäki and Radziwiłł as in L15516
for the rest of the statement. Whenever $a$ exists, $c_a>0$
and in both experiments
$$
 \begin{aligned}
 \|H\|_{p,B}&\sim c_a(\ln p)^a
 &&\left(p,B\to\infty,\quad p=o\left(\frac{\ln B}{(\ln\ln B)^2}\right)\right),\\
 N_p(H)&\sim c_a(\ln p)^a &&(p\to\infty).
 \end{aligned}                                                \tag{1}
$$
The orders are integers. For each fixed $0<\epsilon<1$,
$$
 \ln\ln\frac1{\Pr_B\{H>c_a z^a\}}\sim z
 \qquad(z\to\infty,\quad z\le(1-\epsilon)\ln\ln B).            \tag{2}
$$
In particular on each sample
$$
 \liminf_{B\to\infty}\frac{\max H}{(\ln\ln B)^a}\ge c_a .
$$

## What it says

Under the same short interval hypothesis, a bound for $f$
on a right half-line would imply that every positive integer
reaches one. The bound $N_p(f)=o((\ln p)^2)$ would exclude
all additional cycles. If both kinds of miss exist, the
larger term in (1) for $f$ comes from extra cycles. The
separate function $f_1$ still detects escape through (1)–(2).

## What it does not give

There is no upper bound here forcing convergence or
excluding cycles. The maximum has only a lower bound on
the indicated scale. Equality of the fixed-order limits
between the two samples is not asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]] gives local uniform convergence
of the full norm. [[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171]] recovers
individual mean frequencies, with bounded frequency support
exactly in the absence of another cycle. This concerns
locations of nonzero coefficients. The present estimates
concern the amplitudes of the limiting square and of its
two parts. [[theory/models_computation/tao_power_rate/L15303_interval_bounds_and_the_escape_trace/_index|L15303]] also reads the sum of
squared escaping densities from a trace at zero frequency.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for inverse sums,
inverse mass, L14170, L14171, $D_2(t)$, high moments, and
Dickman. The results above were the close comparisons.
No outside literature search was made.

## Standing

Recorded at tier 0. An Astra working text supplied the
combined-square moment and tail argument. Two Astra readers
read the text independently of the writer and the card
author. One reader also pointed out the separate-list
consequence. The card author read the whole argument,
derived the two local limits, checked stabilization for
fixed tuples on each list, and derived (1)–(2) for the
separate and combined squares. The source estimates and
finite-depth moment comparison are inputs. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]] supplies
the full norm limit and its proof's compact approximation
by summable transported sources. [[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]]
supplies the profile definitions, integrability, and
positive densities. [[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_index|L15518]] supplies the
joint moment estimate (2) and fixed-order comparison (4).
[[../library/matomaki_2016_multiplicative_functions_short_intervals/theorem_1|Matomäki and Radziwiłł, Theorem 1]]
enters only through the joint estimate of L15518 at
$\ell=(1\pm\epsilon)\ln p$ in its proof. The library records
claims checked and the theorem is assumed at that scope.

## How to verify

Read the [proof](_proof.md) for the order of limits in
$n$, $B$, and $p$. Check that only the inputs away from
three are matched in the absolute majorant. The
[[theory/models_computation/tao_power_rate/L15519_large_values_of_limiting_inverse_sums/evidence/_index|finite check]] tests stabilization
and the product majorant, without assuming that any positive
start misses one.

## Roadmap

A uniform amplitude bound, or a subquadratic estimate in
$\ln p$ for the full limiting norms, would decide the
corresponding question in the first paragraph after the
statement. The asymptotic formulas leave both estimates
undetermined.
