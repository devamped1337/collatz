---
name: theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences
desc: |
  Five signed products at lag two bound the probability
  that exactly one neighbor visits one. Six unsigned
  products recover it to smaller order. A finite graph
  gives sharp cancellation bounds on arbitrary intervals.
tags: []
sources: []
id: L16009
statement: |
  On positive integers take T(2u)=u, T(2u+1)=3u+2,
  J_t the odd count before date t, R(y)=3y+2^v_2(y),
  L_i(y)=floor(log R^i(y)) with binary logs, and
  b_i(y)=2+L_i(y)-L_(i+1)(y). For starts y,z set
  V_i=b_i(y)-b_i(z), P_i=V_i V_(i+2).
  (1) On any finite interval of nonnegative indices
  sum V_i, P_i and abs(P_i) to D,P,U using only terms
  wholly inside. Then abs(D)<=2P+4, U<=3P+4,
  abs(D)+U<=3P+6 with sharp additive constants, and P>=-1.
  (2) Take y=x,z=x+1 with x uniform on integers in [X,2X).
  Let pi_X be the probability exactly one visits one under T.
  Put gamma=1-(log 3)/2, N=floor((log X)/gamma). Take
  deterministic integers j with (j-N/2)/sqrt(N) tending
  to positive infinity as X grows. Sum P_i and abs(P_i)
  for j<=i<=j+4 to S_j,U_j. Let W_j indicate that
  abs(P_i) for j<=i<=j+5 avoids 11 and 00000.
  Then E W_j=pi_X+o(1/sqrt(N)), E S_j>=pi_X-o(1/sqrt(N)),
  E S_j<=E U_j<=3 E S_j+o(1/sqrt(N)), E U_j=O(1/sqrt(N)).
  All three means are o(1/sqrt(N)) if every start visits one.
  (3) Assume the rational Subspace Theorem at infinity,
  two and three. The natural visiting density rho and
  L=lim_t E abs(J_t(v+1)-J_t(v)) for v uniform through
  2^t exist, with 0<L<infinity. Then sqrt(N) E W_j tends
  to 4L rho(1-rho)/sqrt(pi), at most liminf sqrt(N) E S_j.
  Universal visitation is equivalent to each of
  liminf sqrt(N) E S_j<=0, liminf sqrt(N) E U_j=0,
  liminf sqrt(N) E W_j=0. [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L13795, L14417, L15409]
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_proof|_proof]]: Bound the cancellation by a finite graph. At late dates
a shorter enumeration recovers the visiting labels outside
a small exceptional set.

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence/_index|evidence/]]: Check every graph increment and both sharp examples.
Exhaust the live words at lengths seven and eight.
Compare the lift with shortcut iteration.

***

**Five late products of neighboring length increments give a
test for universal visitation. A sixth product recovers the
probability of different visiting outcomes to smaller order.**

## Statement

Use binary logarithms. On positive integers let
$T(2u)=u$, $T(2u+1)=3u+2$ and let $J_t(y)$ count odd
sites among $T^i y$ for $0\le i<t$. A visit means reaching
one under $T$, including date zero. Write $v_2$ for the
exponent of two and set
$$
 R(y)=3y+2^{v_2(y)},\qquad L_i(y)=\lfloor\log R^i(y)\rfloor,
 \qquad b_i(y)=2+L_i(y)-L_{i+1}(y).
$$
For two starts $y,z$ put $V_i=b_i(y)-b_i(z)$ and
$P_i=V_iV_{i+2}$. Thus $V_i$ is the increment of
$L_i(z)-L_i(y)$.

### Arbitrary intervals

On any finite interval of nonnegative indices $[a,b)$ put
$$
 D=\sum_{a\le i<b} V_i,\qquad P=\sum_{a\le i<b-2}P_i,
 \qquad U=\sum_{a\le i<b-2}|P_i|.
$$
Then
$$
 |D|\le2P+4,\qquad U\le3P+4,\qquad |D|+U\le3P+6.       \tag{1}
$$
All three additive constants are sharp at these coefficients.
In particular $P\ge-1$ since $U\ge-P$.

### One late window

Take $y=x,z=x+1$ with $x$ uniform on the integers in
$[X,2X)$. Let $\pi_X$ be the probability that exactly one
visits. Put $\gamma=1-(\log 3)/2$, $N=\lfloor(\log X)/\gamma\rfloor$.
Take any deterministic integers $j$ with
$(j-N/2)/\sqrt N\to+\infty$ as $X\to\infty$. Put
$$
 S_j=\sum_{i=j}^{j+4}P_i,\qquad U_j=\sum_{i=j}^{j+4}|P_i|.
$$
Let $W_j$ indicate that the six bits $|P_j|,\ldots,|P_{j+5}|$
contain neither $11$ nor $00000$. Then
$$
 \begin{aligned}
 \mathbb E W_j&=\pi_X+o(N^{-1/2}),\\
 \mathbb E S_j&\ge\pi_X-o(N^{-1/2}),\\
 \mathbb E S_j&\le\mathbb E U_j\le3\mathbb E S_j+o(N^{-1/2}),\\
 \mathbb E U_j&=O(N^{-1/2}).
 \end{aligned}                                                     \tag{2}
$$
If every start visits, all three means are $o(N^{-1/2})$.

### Coefficient and converse

Assume the finite-place rational Subspace Theorem at infinity,
two and three for this part. The natural density $\rho$ of
starts visiting one exists, as does
$L=\lim_{t\to\infty}\mathbb E|J_t(v+1)-J_t(v)|\in(0,\infty)$
for $v$ uniform on the integers from one through $2^t$. Then
$$
 \lim_{X\to\infty}\sqrt N\,\mathbb E W_j
 =\frac{4L}{\sqrt\pi}\rho(1-\rho)
 \le\liminf_{X\to\infty}\sqrt N\,\mathbb E S_j.                 \tag{3}
$$
Universal visitation is equivalent to each of
$$
 \liminf_X\sqrt N\,\mathbb E S_j\le0,\qquad
 \liminf_X\sqrt N\,\mathbb E U_j=0,\qquad
 \liminf_X\sqrt N\,\mathbb E W_j=0.
$$

## What it says

At $j=N-7$ the signed test uses just the last five
products wholly inside the first $N$ bits. The two rows
need no ordering by odd count. The comparisons in (2)
require no independence assumption on surviving rows.

## What it does not give

The estimates leave open whether the scaled means vanish.
Sharpness in (1) concerns arbitrary starts. There is no
minimality assertion for the number of products in (2).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
orders the two rows by count and studies phase limits of
length increments. [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
already supplies the asymptotic law for visiting labels.
Here the products at distance two recover their mismatch
from a single late window. The interval estimate separately
controls cancellation even before a visit.

**The search behind "new".** The comparison covers the
corpus statements on neighboring binary lengths and
permanent disagreement and a search of the local theory
chapter for length bits, lag two and five products.
It makes no claim of outside priority.

## Standing

Proved, tier 0. The card authors (Codex, GPT-6) adapted working
arguments on lag two and late products. The completing author
reconstructed the graph induction, checked the live words and
reviewed the probability inputs at the cited steps. Separate
focused readings addressed the finite arguments, the deadline
estimate and the mismatch law. No independent verification
record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14417_sharp_deadlines_for_neighboring_visits/_proof|L14417, Sections 1 and 2]]
controls the exceptional mass and the odd counts on finite
visits in (2). For (3),
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
gives the relative asymptotic and conditional label law at
unit shift under its
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem assumption]].
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives a positive lower density of visitors to each required
odd target with no prescribed trits.

## How to verify

In the [proof](_proof.md) check the forced zeros after
$00100$, the six absolute products on two live rows and
the order of limits in Section 4. The
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence/_index|finite checks]]
test the graph certificate, equality cases and both window
rules.

## Roadmap

For a convergence proof via (3) it remains to show the
required small order for any one of the tests.
