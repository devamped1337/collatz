---
name: theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_proof
desc: |
  Remove a reference duration on each label. Multiplication
  by three acts on the resulting vectors by a weighted
  shift outside a set of density zero. The shift also
  determines the sharp character bound.
tags: []
sources: []
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_proof

***

For [[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|L15517]] use
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|the two-date comparison and label profiles]]
and [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|the balanced meeting estimate]].
Suppress the component in writing labels $r$. Write
$\mathbf e_r$ for a label basis vector, restricted to the
chosen family and set to zero for an excluded component.

## 1. Relative durations

Let $U_q=U(q)$. For each occupied label $r$ choose an odd
site $z_r$ on it. Each such label has an occupied successor.
Set
$$
 \begin{aligned}
 u(x)&=U(x)U_2^{-(H_N(x)-H_N(z_{r(x)}))}\mathbf e_{r(x)},\\
 Q\mathbf e_r&=
   U_2^{-(H_{N+1}(z_r)-H_N(z_{r+1}))}\mathbf e_{r+1}.
 \end{aligned}                                                \tag{1}
$$
Use the eventual value in each exponent. The two paths
involved have the same sites from some equal odd date on,
with the indicated one-date adjustment in $Q$. Thus their
duration increments agree thereafter. Use $u(x)=0$ on
excluded components and arbitrary unit multipliers for
unoccupied labels. The shift $Q$ is unitary, since the
underlying shift is a permutation on each full label set.

Let $W$ sum $u(x)/x$ over the smooth odd inputs through
$Z=e^{2\kappa b}$, and $W_0$ over just those prime to three.
Use $A,A_0$ for the same vectors at the trivial character.
In particular $A$ is the positive label vector of L15516.
Put $R=U_3 Q$. The label vector for both dates is
$$
 (I-R)W .                                                      \tag{2}
$$
Indeed at the second date the relative exponent uses
$H_{N+1}(x)-H_N(z_{r+1})$. Split it at $H_{N+1}(z_r)$
and use (1).

The norm in (2) differs from $\sqrt{G_j(U)}$ by
$o(h^{j/2})$ uniformly in $U$. On the retained terms of
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|L15516, Section 4]] all paths in a group
have met by their observations at $n+e$. Continuing to
$N+e$ adds the same duration to all of them. Thus removing
the reference duration changes only a common unit factor
per group, even if the reference site was never retained.
The bounds on the deleted positive norms apply equally to
both choices of phases.

The positive evaluation with the first date alone now
follows directly from L15516 with $w(x,0)=1,w(x,1)=0$.

## 2. Multiples of three

For almost all odd $x$, in the sense of a natural density
zero exception, the shortcut paths of $3x$ and $3x+1$
meet at the same date with the same odd count. This follows
from [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] with $d=0,I=1$ as in
L15516, Section 5. Restricting a density zero set to the
progression $3x$ still leaves density zero in $x$.

Since $T(3x+1)=T(x)$ for odd $x$, the path of $x$ has used
one more odd departure at that meeting. Continuing from
the shared site to the odd sites gives
$$
 S^N(3x)=S^{N+1}x,\qquad H_N(3x)=H_{N+1}(x)
$$
for all sufficiently large $N$ depending on $x$. In
particular $r(3x)=r(x)+1$ in the same component, and
$u(3x)=Ru(x)$ simultaneously for all $U$.

The exceptional reciprocal mass on smooth starts through
$Z$ is $o(h)$. If $\ell\ge2\kappa b$ use partial summation
of the density zero bound through $Z$. Otherwise use it
through $e^{A'\ell}$ and then apply (7) of L15516, letting
$A'$ increase. The interval $Z/3<x\le Z$ costs $O(1)$.
For large $h$ the prime three is allowed. Writing each
multiple uniquely as $3x$ therefore gives
$$
 W=W_0+\tfrac13 RW+E,\qquad \|E\|_2=o(h^{j/2}).                \tag{3}
$$
For list one the first-norm bound $o(h)$ suffices because
both parts of the error have bounded coordinates. For the
$u(3x)$ sum this follows by injectivity and the factor
three in reciprocal weights, and for $Ru(x)$ by the
permutation of labels.

At the trivial character $R=P$, so (3) and the shift
estimate of L15516 give
$$
 \|A_0-\tfrac23 A\|_2=o(h^{j/2}),\qquad
 \|(P-I)A_0\|_2=o(h^{j/2}).                                   \tag{4}
$$
In particular this factor uses no short average estimate
when the label cutoff makes smoothness automatic.

## 3. The sharp bound

For a unitary $R$, $I-R/3$ has a bounded inverse by its
geometric series. Moreover
$$
 \tfrac94\|(I-R/3)v\|_2^2-\|(I-R)v\|_2^2
       =\tfrac14\|(I+R)v\|_2^2\ge0 .
$$
Apply this to (3). Since $|W_0|\le A_0$ coordinatewise,
$$
 \|(I-R)W\|_2\le\tfrac32\|A_0\|_2+o(h^{j/2})
                =\|A\|_2+o(h^{j/2}).
$$
At $\chi$ we have $Q=P$, $R=-P$, and $W_0=A_0$. The identity
$$
 (I+P)(I+P/3)^{-1}-\tfrac32 I
       =\tfrac12(P-I)(I+P/3)^{-1}
$$
and (4) show that $(I+P)W$ differs from $A$ by $o(h^{j/2})$
in second norm. This proves the character claims after
squaring, since $\|A\|_2=O(h^{j/2})$.

## 4. Frequencies, finite evaluations, and height

At fixed finite height only finitely many prime phases
occur. On the line any nonconstant monomial in them has
mean zero in the limit over long intervals. Its angular
frequency is a nonzero integer combination of prime
logarithms by unique factorization. On $2\pi\mathbb Z/\ln2$
the phase at two is one. For the odd primes the same argument
gives a frequency that is never an integer multiple of
$\ln2$, hence cancellation by the geometric sum. Therefore
in each case the phases approach the values of $\chi$
arbitrarily closely. Indeed averages of trigonometric
polynomials converge to their uniform torus integrals.
This extends to continuous functions by uniform approximation
with products of Fejér kernels, which have integral one and
mass tending to zero outside every neighborhood of zero.
Apply this to a nonnegative continuous function supported
near the desired phases and positive there. Continuity of
the finite sum gives the two lower bounds for the suprema.

For arbitrary height the tail beyond $2^{20(n+1)}$ has
exponentially small second norm uniformly in phases by
[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|L15516, Section 3]]. The retained first
norm is $O(n+1)$, so even the absolute error in each
square and its supremum is exponentially small. This
proves the unrestricted assertions as well. The two
rational evaluations follow because
$(-1)^e\chi(3^e x\,2^{-H_{n+e}(x)})=\chi(x)$.

Finally at $\ell=\infty$ the leading coefficient multiplies
$\kappa^2 b^j$. The choice $X=(4/3)^n$ gives $b=n$.
For a positive coefficient, equality of leading terms
requires $b/n\to1$, exactly the stated lower restriction
on $\ln X$.
