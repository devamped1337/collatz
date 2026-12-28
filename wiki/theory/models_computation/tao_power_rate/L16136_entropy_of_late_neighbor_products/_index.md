---
name: theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products
desc: |
  On scales from rational approximations to log base
  two of three, the entropy of a selected word of lag-two
  products separates escape from other cycles. The law
  assumes the finite-place rational Subspace Theorem.
tags: []
sources: []
id: L16136
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. On positive integers take T(2x)=x,
  T(2x+1)=3x+2. Use binary logs and entropy in bits.
  Let theta=log 3, g=1-theta/2. For any sequence of reduced
  p/q with q tending to infinity and abs(theta-p/q)<1/q^2,
  take N=q^2, B=g(N+1/2), X=2^B and x uniform on integers
  in [X,2X). Put R(y)=3y+2^v_2(y), L_i(y)=floor(log R^i(y)),
  b_i(y)=2+L_i(y)-L_(i+1)(y), V_i=b_i(x)-b_i(x+1).
  Take W=(V_i V_(i+2)) from i=floor(3N/4) through N-3.
  Set Y=W if the first nine symbols contain consecutive
  0,1,0, and a separate symbol otherwise. Write d and e for
  the natural densities hitting one and escaping, respectively.
  Let C0 be 2/sqrt(pi) times the limiting fair mean absolute
  odd-count difference of neighbors in L15409. For integer
  1<=h<=B/10 with log h/log N tending to alpha put
  D_h=floor(2^h(x/X-1)). Then sqrt(N) H(Y|D_h)/log N
  tends to C0 d [1-d+(1-alpha)e]. With no conditioning
  the limit is the same at alpha=0. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14135, L15106, L15409, L16020]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/_proof|_proof]]: Isolate mixed pairs by nine products. Count the possible
arrival dates in a leading cell, then bound every shorter
list by stopping a fair walk. On an escaping orbit a
repeated product block forces a rational approximation.

[[theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence/_index|evidence/]]: Exhaust all allowed eleven-bit windows and inspect
the detector. Compare lifted iterates with counted
shortcut steps, and test the rational separation
bound using only integer powers.

***

**The loss of entropy from giving a fixed small fraction
of the leading digits has a limiting coefficient proportional
to the density of escaping starts.**

## Statement

Assume the finite-place rational Subspace Theorem at
infinity, two, and three. Use $T(2x)=x$, $T(2x+1)=3x+2$
on positive integers, binary logs, and entropy in bits.
Let $\theta=\log 3$, $g=1-\theta/2$. Take any sequence
of reduced fractions $p/q$ with $q\to\infty$ and
$|\theta-p/q|<1/q^2$. Put
$$
         N=q^2,\qquad B=g(N+1/2),\qquad X=2^B .
$$
Choose $x$ uniformly among the integers in $[X,2X)$.
With $v_2$ denoting the exponent of two set
$$
 \begin{aligned}
 R(y)&=3y+2^{v_2(y)},\qquad L_i(y)=\lfloor\log R^i(y)\rfloor,\\
 b_i(y)&=2+L_i(y)-L_{i+1}(y),\qquad V_i=b_i(x)-b_i(x+1),\\
 W&=(V_i V_{i+2})_{\lfloor3N/4\rfloor\le i\le N-3}.
 \end{aligned}
$$
Keep $Y=W$ when the first nine products contain three
successive symbols $0,1,0$. Otherwise set $Y=\bot$, a
separate symbol.

Write $d,e$ for the natural densities of starts hitting
one and escaping, respectively. Escape means no repeated
site. Let $J_t(y)$ count odd departures before shortcut
date $t$, and set
$$
 C_0=\frac2{\sqrt\pi}\lim_{t\to\infty}
       \mathbb E|J_t(z+1)-J_t(z)|,
$$
using $z$ uniform from one through $2^t$.
For integers $1\le h\le B/10$ with $\log h/\log N\to\alpha$
let $D_h=\lfloor2^h(x/X-1)\rfloor$. Then
$$
 \frac{\sqrt N}{\log N}H(Y\mid D_h)
              \longrightarrow C_0d\big(1-d+(1-\alpha)e\big).
                                                                    \tag{1}
$$
Without conditioning the limit is $C_0d(1-d+e)$.

## What it says

Selecting a rare disagreement costs $C_0d(1-d)$ in this
normalization. When the other path escapes, its arrival
count contributes the additional term. A periodic tail
needs only a phase. No orbit label enters the definition
of $Y$. The sequences of fractions exist by the elementary
rational approximation theorem since $\log_2 3$ is irrational.

## What it does not give

The limit is along the specified scales. It does not
estimate the sign of a sum of products or establish that
escape has zero or positive density.

## Comparison

[[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]]
distinguishes cycle and escape by testing a meeting lag.
Here the data are length increments alone, compared at
neighboring starts. The retained statistic is a whole word
with a local selection rule. This comparison concerns
the stated results only.

## Standing

Proved, tier 0. A working text supplied the entropy law,
the leading-digit comparison, and the use of rational
approximations. Another working argument supplied the
nine-product test. The GPT-6 card author read the arguments
and derived the proof here using logarithmic discrepancy
on distinct sites and a stopped walk for posterior lists.
The cited estimates are inputs. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes an odd progression at a fixed delay.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the mass of a surviving low prefix.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
bounds the number of occupied leading cells.
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
supplies the neighboring component law and the constant.
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
gives the signed strict rows and the power tail over heads.
All are tier 0. The component law uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem, printed page 741]]
in fixed dimensions at least two at infinity, two, and
three. It is assumed through that input. The library
records a statement check.

## How to verify

In the [proof](_proof.md) check the weight of the retained
symbol, the unconditional averaging over leading cells at
the stopped walk, and the cost of the discarded tails on
the full word alphabet. The
[[theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence/_index|finite checks]]
test the local selection, the lifted clock, and the
repetition calculation.

## Roadmap

The conditional entropy law is proved on the prescribed
sequence. Other scales would need a replacement for the
short-period exclusion.
