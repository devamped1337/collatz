---
name: theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum
desc: |
  Adjacent opposite signs of the neighboring length increments
  detect any exception to visitation. Four lags separate escape
  and extra cycles. All fixed lags recover their densities.
  The limits assume the rational Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16124
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2,
  J_t the number of odd departures before date t,
  R(y)=3y+2^v_2(y), L_i(y)=floor(log R^i(y)),
  b_i=2+L_i-L_(i+1), with binary logs. On integers x
  uniform in [X,2X) put V_i=b_i(x)-b_i(x+1),
  theta=log 3, c=2-theta, N=floor(2 log X/c).
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. Put C0=2/sqrt(pi) times the limiting
  fair mean absolute count gap of neighbors. For every
  fixed integer h>=0 the limit Gamma_h of
  E sum_(0<=i<N-h) V_i V_(i+h) divided by C0 sqrt(N)
  exists. Let p,e be the natural densities of eventual
  extra cycles and escape, respectively. For each extra
  cycle C of basin mass d_C let lambda_C and R_C(h) be
  the cyclic means of b_i and b_i b_(i+h) in the odd
  clock. Write M=sum_C d_C lambda_C. Let mu be the weak
  limit on the octave of the distribution of
  lim_j log(R^j(y)/(3^j y)) restricted to escapes,
  with mass e. For K(t)=max(0,c-dist(t,Z)),
  Gamma_h=sum_C d_C R_C(h)-M^2-2ecM+e K(h theta)
  -integral K(h theta+u-v) dmu(u)dmu(v).
  The full sequence determines p and e. Then
  Gamma_2+Gamma_3-Gamma_0-2 Gamma_1=M^2+2ecM,
  2(Gamma_0+Gamma_1-Gamma_2-Gamma_3)=integral
  abs(u-v) dmu(u)dmu(v), positive exactly for p>0
  and e>0 respectively. The expected count of adjacent
  opposite signs of V in the first N places divided by
  C0 sqrt(N) tends to -Gamma_1, zero iff every positive
  start visits one. [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14316, L15502, L16025]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_proof|_proof]]: Average the late phase law over odd indices. Read the
escape mass at irrational frequencies and recover the
cycle mass at rational ones. Evaluate the first four lags
using the short support of the escape correction.

[[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/evidence/_index|evidence/]]: Compare the four lag formulas with exact phase averages
in six models. Check opposite signs on neighboring starts.

***

**Counting adjacent opposite signs gives a test for universal
visitation. Two combinations of the first four correlations
test for extra cycles and escape separately.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two, and three. Use binary logarithms. Take positive integers
with $T(2u)=u$, $T(2u+1)=3u+2$, and let $J_t$ count odd
departures before shortcut date $t$. With $v_2$ the exponent
of two set
$$
\begin{aligned}
 R(y)&=3y+2^{v_2(y)},& L_i(y)&=\lfloor\log R^i(y)\rfloor,\\
 b_i(y)&=2+L_i(y)-L_{i+1}(y),& V_i&=b_i(x)-b_i(x+1).
\end{aligned}
$$
Take $x$ uniformly among the integers in $[X,2X)$. Put
$\theta=\log 3$, $c=2-\theta$, $N=\lfloor 2\log X/c\rfloor$, and
$$
 C_0=\frac2{\sqrt\pi}\lim_{t\to\infty}
 \mathbb E|J_t(v+1)-J_t(v)|,
$$
where $v$ is uniform from one through $2^t$. The constant is
finite and positive.

Write $p$ for the natural density of starts eventually reaching
a cycle other than $\{1,2\}$ and $e$ for the density of starts
whose paths have no repeat. Call these extra cycles and escape.
For each extra cycle $C$ write $d_C$ for its basin density and
$\lambda_C,R_C(h)$ for the means of $b_i,b_i b_{i+h}$ around
its cyclic word indexed by odd departures. Put
$$
 M=\sum_C d_C\lambda_C,\qquad K(t)=(c-\|t\|)_+,
$$
using distance to the nearest integer. Let $\mu$ be the limiting
distribution on the octave of
$$
 F(y)=\lim_{j\to\infty}\log\frac{R^j(y)}{3^j y}
$$
restricted to escaping starts, without renormalizing. Its
mass is $e$.

For each fixed integer $h\ge0$ the limit exists and satisfies
$$
 \begin{aligned}
 \Gamma_h
 &=\lim_{X\to\infty}\frac{\mathbb E\sum_{0\le i<N-h}V_iV_{i+h}}
                         {C_0\sqrt N}\\
 &=\sum_C d_C R_C(h)-M^2-2ecM+e K(h\theta)\\
 &\quad-\iint K(h\theta+u-v)\,d\mu(u)d\mu(v).
 \end{aligned}                                                     \tag{1}
$$
The sequence $(\Gamma_h)_{h\ge0}$ determines both $p$ and $e$.
In particular
$$
 \begin{aligned}
 \Gamma_2+\Gamma_3-\Gamma_0-2\Gamma_1&=M^2+2ecM,\\
 2(\Gamma_0+\Gamma_1-\Gamma_2-\Gamma_3)
   &=\iint|u-v|\,d\mu(u)d\mu(v).
 \end{aligned}                                                     \tag{2}
$$
The first quantity is positive exactly when an extra cycle
exists, the second exactly when an escaping start exists.
The mean number of adjacent opposite signs of $V$ among
indices $0,\ldots,N-1$, divided by $C_0\sqrt N$, tends to
$-\Gamma_1$. It tends to zero exactly when every positive
start visits one.

## What it says

An adjacent pair with opposite signs requires two nonzero
rows in the two places. A pair of starts with just one row
already on the cycle of one contributes nothing there. The
test still detects any exception by the distribution of
pairs of late rows.

## What it does not give

Neither the signs nor positivity of the spectral masses
forces the scaled count to vanish. The recovery of densities
uses fixed lags first, with no rate uniform in the lag.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
uses five late products at distance two.
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]] gives the law for one such product
at moving indices. Here summing over indices removes the
starting phase, leaving a correlation sequence that separates
the two exceptional types.

**The search behind "new".** The comparison covers the
claim ledger and the results on neighboring lengths,
signed products, and their phases, including
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487 on count-ordered rows]].
There is no outside priority claim.

## Standing

Author-recorded. The working argument supplied the lag
identities and the spectral reconstruction. The card author
(GPT-6) derived the averaging from the moving-count proof,
checked the Fourier inversion and the four correlations,
and took the inputs below at the indicated steps. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]]
supplies the component and clock laws, the early estimates,
and the phase comparison used in (1). It uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem of Evertse and Ferretti (1.1)]]
over the rationals at infinity, two, and three, in fixed
dimensions at least two, with coordinate forms except for
one sum at two and $\epsilon=1/12$. The library checked
the statement. The published proof was not rederived.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 (2)]] gives atomlessness on each
escaping component. [[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]] bounds $F$
on escaping starts for (2). The numerical descent input
behind that bound was not rerun here.

## How to verify

In the [proof](_proof.md), check the factor from the length
of the late interval, the distinction between rational and
irrational frequencies, and the corners of the overlap
function. The [finite checks](evidence/_index.md) compare
the four formulas to direct averages for model words and
marks.

## Roadmap

It remains to bound the expected number of opposite signs
by $o(\sqrt N)$ even along one unbounded sequence of scales.
