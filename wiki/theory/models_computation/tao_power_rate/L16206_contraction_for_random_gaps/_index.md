---
name: theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps
desc: |
  The fair geometric gap gives a finite channel between successive
  ternary precisions. Its sharp total variation, relative entropy,
  and chi-squared contraction coefficients all increase to one.
tags: []
sources: []
id: L16206
statement: |
  For the shortcut odd return 2^g y=3x+1 use a fresh gap of
  probability 2^(-g) at g>=1 given x mod m, m=3^(k-1), k>=1.
  Write L=2m. Modulo 3^k index (3x+1)/2 by 2^(-u) and y by
  2^(-t), with u odd and u,t taken modulo L. The kernel is
  K(u,t)=2^(-1-[t-u]_L)/(1-2^(-L)), using least residues.
  For a=floor(m/2), b=m-a and V=(4^a-1)(4^b-1), the supremum
  of output divided by input divergence over input laws of
  positive finite divergence (zero by convention at m=1) is
  V/(4^m-1) for total variation and V/(2^m+1)^2 for both KL
  and Pearson chi-squared. All increase strictly to one.
  The coefficients persist for any fixed odd adder prime to 3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:51:01Z
updated: 2026-12-27T11:55:10Z
---

# theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/_proof|_proof]]: Reduce contraction to pairs of rows by fixing a score and its mean.
Two constant likelihood ratios on the circle give the exact maximum.

[[theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence/_index|evidence/]]: Check the geometric rows, their extremal shifts and the two
contraction coefficients at small ternary precisions.

***

**At modulus nine, a fresh geometric gap contracts relative
entropy by a sharp factor of $5/9$. No factor below one
works at all ternary precisions.**

## Statement

Let $T(x)=x/2$ on even integers and $(3x+1)/2$ on odd ones.
The next odd site satisfies $2^g y=3x+1$ with $g\ge1$.
Fix an integer $k\ge1$ and put $m=3^{k-1}$ and $L=2m$.
Given $x\bmod m$, sample a fresh gap of law $2^{-g}$
on the positive integers. This is the law from uniform odd
binary residues independent of the ternary input.

Modulo $3^k$, index $(3x+1)/2$ by $2^{-u}$ and the output
$y$ by $2^{-t}$. The $m$ inputs correspond bijectively to odd
$u\bmod L$, and the output positions run over all $t\bmod L$.
With least nonnegative residues the kernel is
$$
 K(u,t)=\frac{2^{-1-[t-u]_L}}{1-2^{-L}}.
$$

For each divergence $\Delta$ write
$\eta_\Delta=\sup_{P,Q}\Delta(PK,QK)/\Delta(P,Q)$,
using all input laws of positive finite divergence and taking
zero for $m=1$. Use half the $\ell^1$ distance for total
variation, $\sum P\log_2(P/Q)$ for relative entropy (KL),
and $\sum (P-Q)^2/Q$ for Pearson chi-squared, dropping
common zeros. For $a=\lfloor m/2\rfloor$, $b=m-a$ and
$V=(4^a-1)(4^b-1)$,
$$
 \eta_{\rm TV}=\frac{V}{4^m-1},\qquad
 \eta_{\rm KL}=\eta_{\chi^2}=\frac{V}{(2^m+1)^2}.
$$
All three increase strictly to one with $k$. Replacing the
adder $1$ by any fixed odd integer prime to three preserves
these coefficients up to relabelling the channel.

## What it says

The worst pair of rows splits the circle as evenly as the
entry positions allow. The [proof](_proof.md) reduces the
quadratic optimization to two rows by holding the mean of
an output score fixed. Integrating the quadratic estimate
along a line segment gives the KL bound. Small perturbations
recover the same supremum.

## What it does not give

The true orbit through $1$ takes gap two at every return.
The sampled kernel gives other gaps positive mass. The
contraction neither controls an arbitrary deterministic
record nor detects all changes in the adder.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_index|L15046]]
measures how much a ternary observation reveals about the
first gap in an independent sum. Here a single gap acts
on arbitrary input distributions and the sharp constants
depend on the ternary precision.

## Standing

Proved, tier 0. The source is a working argument on geometric
gaps and contraction. The card author derived the phase kernel,
two-row ratios, and KL comparison. A GPT-6.3 Astra reader
independent of the source and card writers examined the source
argument. The finite examples supply checks only.

**Dependency roles.** None. The first-gap result is a comparison.

## How to verify

Check the order of $2$ modulo $3^k$, group the columns of
two rows by likelihood ratio, and optimize the input odds.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover $1\le k\le7$
in the full run.

## Roadmap

[[theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/_index|L16207]]
keeps the full gap lengths and fits the destination histogram.
That problem also distinguishes complete turns around the circle.
