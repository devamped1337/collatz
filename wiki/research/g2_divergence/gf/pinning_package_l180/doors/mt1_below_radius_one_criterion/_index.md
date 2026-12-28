---
name: research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion
desc: |
  The interval of one-step ratios for the ordinary map allows
  a nonrational series meromorphic beyond its convergence circle.
  For actual nonrepeating orbits L15478 excludes the proposed
  odd-prime growth and centered meromorphic continuation for
  the states and all fixed nonzero windows.
tags: []
sources: []
status: walled
created: 2026-07-23T22:45:00Z
updated: 2026-12-26T08:27:50Z
---

# research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion

[[research/g2_divergence/gf/pinning_package_l180/doors/_index|..]]

***

**The target.** For a positive integer sequence $(a_n)$ with
$a_{n+1}/a_n\in\{1/2\}\cup(3,4]$ and generating series of complex
radius $0<R<1$, must the series be rational or have a natural
boundary on $|z|=R$? The interval condition alone allows a third
possibility. An exact orbit is a different question.

## A counterexample with bounded corrections

Start at $b_0=3$. For each odd $b_n$ choose the unique $c_n\in\{1,3\}$
with $3b_n+c_n\equiv2\pmod4$ and put
$$
 b_{n+1}=(3b_n+c_n)/2,\qquad a_{2n}=b_n,\qquad a_{2n+1}=2b_{n+1}.
$$
Then $b_n$ is odd and strictly increasing. An even state halves, and
from an odd state the ratio is $3+c_n/b_n\in(3,4]$, tending to 3.

The $c_n$ cannot be eventually periodic. A period of length $h$
starting at $n$ would give a map $(3^h b+d)/2^h$ with $d>0$ integral.
Repeating it $j$ times would force
$$
 2^{hj}\mid (2^h-3^h)b_n-d .
$$
Indeed, subtract the fixed point and multiply by $2^h-3^h$.
The right side is a fixed negative integer.

Put $B(w)=\sum b_n w^n$, $C(w)=\sum c_n w^n$, and
$A(z)=\sum a_n z^n$. Then
$$
 (2-3w)B(w)=2b_0+wC(w),\qquad
 zA(z)=(z+2)B(z^2)-2b_0.
$$
Since $C$ has bounded positive coefficients, $B$ is meromorphic on
$|w|<1$ with a simple pole at $2/3$. Thus $A$ has radius
$\sqrt{2/3}$ and extends meromorphically to $|z|<1$ with just two
poles there. If $A$ were rational, $B(z^2)$ and then $C(z^2)$
would be rational. The coefficients of $C(z^2)$ take only finitely
many values, so a linear recurrence on a tail would force eventual
periodicity by repetition of a finite window. Taking every second
coefficient would make $c_n$ eventually periodic.

Even the finite-prime convergence radii of $A$ are all one. At 2
use $b_n$ odd. If an odd prime divided all late $b_n$, it would
divide all late $c_n$, impossible since 1 recurs. This example
satisfies the interval test, including the parity rule for which
ratio occurs. It fails the exact $3x+1$ recurrence at every step
using $c_n=3$.

## Actual orbits

For the exact recurrence,
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]
identifies rationality with eventual periodicity. The paper's
`thm_natural_boundary` in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`
gives a complex natural boundary for a nonrepeating orbit, also
at radii below one. This dichotomy alone allows the natural-boundary
case. A rationality argument aiming to exclude D2, exponential
growth along a subsequence, would have to rule out that case.

[[theory/g2_divergence/gf/L180_pinning_package/_index|L180]]
gives the convergence radii for states when the prime does not
divide the additive term. It handles integer windows at 2 and the
canonical window at odd primes away from that term. Its family C
shows the weakness of tests involving only the radii. The example
above adds the interval restriction.

**Route (d) on odd-prime valuation growth.** Let $b_n$ be a nonzero
fixed integer window of orbit states and $\lambda>1$ the reciprocal
of the complex convergence radius of the orbit series. L180 gives
rationality in both directions between the window and the states.
The proposed increase $\liminf v_p(b_n)/n>\log_p\lambda$ would
give a strict product of convergence radii above one, the hypothesis
sought for Borel–Dwork. In fact
[[theory/g2_divergence/gf/L15478_centered_meromorphic_radii/_index|L15478(a)]]
gives $\liminf v_p(b_n)/n=0$ at every finite prime for any such
window on a nonrepeating orbit.

**Route (e) on allowing poles.** L15478 also gives centered
meromorphic radius one at each finite prime, for the states and
each such window. Consequently the product of centered meromorphic
radii is $1/\lambda$ for these series. The same obstruction applies
to nonrepeating $5x+1$ orbits. For the series scaled by the powers
of three at even times,
[[theory/g2_divergence/gf/L15484_even_times_at_oscillating_density/_index|L15484]]
also bounds the product by one.

**Scope.** The counterexample is a direct construction on this
page. The orbit results have the standing on the linked cards.
A different faithful transform or a criterion using other analytic
domains would need a separate argument. This leaves the exclusion
of D2 untouched.
