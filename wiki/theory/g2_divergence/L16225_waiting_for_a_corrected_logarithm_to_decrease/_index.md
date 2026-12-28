---
name: theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease
desc: |
  Every lower-order correction of log size gives the
  same stopping exponent through 142/95 times the input
  length. Long waits occur up to every coefficient below
  1.77251467..., even for strict survival.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16225
statement: |
  On positive integers let T halve evens and take odd x to
  (3x+1)/2. For V(x)=ln(x+1)+o(ln x) and a>=0 let C_a(X)
  count 1<=x<=X with V(T^i x)>V(x) for 1<=i<=a log_2 X,
  or use >= throughout. Put p=log_3 2, eta=1-H_2(p),
  d=p(1-p)/(p^2+(1-p)^2). Assume the rational Subspace
  Theorem at infinity, 2 and 3. For each fixed 0<=a<1/(1-d)
  the lower exponent of C_a is at least 1-a eta. For
  a<=142/95 this is the limiting exponent. Both statements
  also hold with a log_2 x as deadline. Any rule giving
  V(T^tau(x) x)<V(x) at large x has limsup tau(x)/log_2 x
  at least 1/(1-d). Elementarily that limsup is at least
  log_2 3. [map: shortcut T]
status: proved
tier: 0
depends_on:
- L14501
- L14648
- L16224
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/_proof|_proof]]: Start with a long odd run, move to the last minimum
of the corrected potential on that run, and count the
loss in multiplicity.

[[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence/_index|evidence/]]: Ties, distinct images, and the failure of a
lower estimate on translated intervals.

***

**Even an irregular correction to log size leaves the
stopping exponent unchanged over the matching range.**

## Statement

Let $T$ be the positive shortcut and $V:\mathbb N_{>0}\to\mathbb R$
satisfy $V(x)=\ln(x+1)+o(\ln x)$. For fixed $a\ge0$ let
$C_a(X)$ count starts $x\le X$ with
$$
                  V(T^i x)>V(x),\quad 1\le i\le a\log_2 X.
$$
One may replace $>$ by $\ge$ or use $a\log_2 x$ as deadline,
or do both. Write
$$
 p=\log_3 2,\quad\eta=1-H_2(p),\quad
 d=\frac{p(1-p)}{p^2+(1-p)^2},\quad A=1/(1-d).
$$
On the finite-place rational Subspace Theorem at infinity,
two, and three, for each fixed $0\le a<A$,
$$
              \liminf_{X\to\infty}\frac{\ln C_a(X)}{\ln X}
                         \ge 1-a\eta .
$$
For $a\le142/95$ the limit exists and is $1-a\eta$.

At $a=44/25$ with deadline $a\log_2 X$, for large $X$,
$$
                 X^{0.91192}\le C_a(X)\le X^{0.92183557}.
$$
Thus if a rule selects at each sufficiently large $x$ a
positive time $\tau(x)$ with $V(T^{\tau(x)}x)<V(x)$, then
$$
              \limsup_{x\to\infty}\frac{\tau(x)}{\log_2 x}
                            \ge A=1.77251467\ldots .
$$
An elementary argument gives $\log_2 3$ in place of $A$.
Neither bound needs any regularity of the correction.

## What it does not give

The lower bound is for counts through $X$. It can fail
completely in translated intervals. For example, increase
$\ln(x+1)$ by one on each $[8^j,4\cdot8^j/3)$, $j\ge1$,
leaving it unchanged elsewhere. From any start in one
such interval the first image is outside all of them,
and the increase of the logarithm is at most $\ln(3/2)$.
The corrected value therefore drops immediately.

## What was on file and what is new

Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/proposition_2_1|Proposition 2.1]]
gives the constant one using an initial odd run. Counting
also the time needed to undo the increase gives $\log_2 3$.
We use the same run to transfer the uncorrected counts
of L14501 and L16224 to $V$. The fixed decrease on each
large odd step in
[[theory/g2_divergence/L16142_odd_runs_and_discounted_depth/_index|L16142]]
is a different hypothesis.

## Standing

Proved, tier 0. L14501 supplies the upper count at a
given final parity weight and the shorter lower bound.
[[theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/_index|L16224]] supplies the longer lower bound.
[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/_index|L14648]]
supplies only the upper bound at $44/25$ through its
count of high weights.
An independent mathematical reader (GPT-6) checked the
strict inequalities at a last minimum, the multiplicity
estimate, and both ranges of deadlines.

## How to verify

Check that taking the last minimizing index gives strict
inequalities and that changing this index cannot collapse
too many starts. The [[theory/g2_divergence/L16225_waiting_for_a_corrected_logarithm_to_decrease/evidence/_index|checks]]
include corrections with ties and the translated intervals.

## Roadmap

For longer deadlines the known lower and upper bounds
on the exponent leave a gap even for $V(x)=\ln(x+1)$.
