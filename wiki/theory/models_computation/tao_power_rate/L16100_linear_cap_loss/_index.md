---
name: theory/models_computation/tao_power_rate/L16100_linear_cap_loss
desc: |
  A linear cap on odd inverse flow has a first-order cost
  determined by the stationary clipping constant and the
  average reward on a visitor ray. The optimum at fixed
  cap slope remains between two explicit bounds.
tags: []
sources: []
id: L16100
statement: |
  For positive odd x set Ux to the odd part of 3x+1. Use
  the odd tree of first visits to one, deleting its loop.
  At depth i write D_i for the sites and define
  Kf(y)=sum_(Ux=y,x>1) (y/x) f(x). Let F be the visitor
  cylinder masses of L16106, H(y)=yF(y), M=F(1)>0, c the
  positive clipping constant of L16106. Take a nonnegative
  reward q<=L H for fixed finite L. On a ray Y_i with
  law F/M suppose the averages of q(Y_i)/H(Y_i) tend in
  first mean to a constant beta. For n steps require finite
  h,g>=0 with Kh>=h, h+Kg<=q+g and finite sums at depths
  i<n. Impose h<=Cn at 1<=i<=n for fixed C>0, g=0 at
  depth n and g(1)=o(n). Let U_C be the supremum over
  such sequences of limsup h(1)/M. If beta=0 then U_C=0.
  Otherwise put x=c beta/C. Then
  (1-exp(-x))/x <= U_C/beta <= min(1/x,(6+x)/(6+4x)).
  In particular U_C=beta-c beta^2/(2C)+O_beta(C^(-2))
  as C tends to infinity. The lower bound is a limit for
  the capped recursion with constant terminal rate
  beta(exp(x)-1)/x, also keeping only inverse gaps <=10n.
  For q=(1-a) 1_(3 does not divide y)+a K1, 0<=a<=1,
  beta=(2+a)/3 and the reward may use that truncation in
  the construction. The result also applies to the rewards
  of L16023 (1). [map: positive odd return U]
status: proved
tier: 0
depends_on: [L16023, L16106]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16100_linear_cap_loss

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/_proof|_proof]]: Transfer a terminal reward through a capped odd tree.
Bound the initial credit by a maximal sum along rays
and stop competitors using the same response curve.

[[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence/_index|evidence/]]: Exhaust stopped deficits on finite odd trees and test
the budget inequalities with exact rational charges.

***

**With reward $K1$, the relative loss under a cap $Cn$
is $c/(2C)+O(C^{-2})$. The factor $c$ is the same one
that governs maximum flow without a running budget.**

## Statement

For positive odd $x$ let $Ux$ be the odd part of $3x+1$.
Take the tree of first visits to one, deleting the root loop.
Let $D_i$ be depth $i$, with edges from $y$ to $x>1$ when
$Ux=y$. Put
$$
 Kf(y)=\sum_{Ux=y,\ x>1}(y/x)f(x),\qquad
 F(y)=\lim_{j\to\infty}K^j1(y)/y,\qquad H(y)=yF(y),\quad M=F(1).
$$
These cylinder masses $F$ define a measure $\nu$ of mass
$M>0$ on rays with sites $Y_i$. In the notation of
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106]], $c=K_0\theta>0$ is the product
of the stationary tail constant and the expectation of the
positive part of one minus the supremum of the positive-time
gap products.

Let $0\le q\le L H$ for some finite $L$. Assume under
$\nu/M$ that
$$
 \frac1n\sum_{i<n}\frac{q(Y_i)}{H(Y_i)}\longrightarrow\beta
                       \quad\text{in first mean}.               \tag{1}
$$
Fix $C>0$. For each horizon $n$ use finite $h,g\ge0$ on
$D_0$ through $D_n$ with finite indicated sums and
$$
 Kh\ge h,\qquad h+Kg\le q+g
                        \qquad\text{at depths }i<n.
$$
Require $h\le Cn$ at depths $1$ through $n$, $g=0$ at depth
$n$, and initial credit $g(1)=o(n)$. The functions may depend
on $n$. Let $U_C$ be the supremum over these sequences of
$\limsup_n h(1)/M$.

If $\beta=0$ then $U_C=0$. Otherwise put $x=c\beta/C$.
Then
$$
 \frac{1-e^{-x}}x\le\frac{U_C}{\beta}
     \le\min\left\{\frac1x,\frac{6+x}{6+4x}\right\},\qquad
 U_C=\beta-\frac{c\beta^2}{2C}+O_\beta(C^{-2})
                   \quad(C\to\infty).                           \tag{2}
$$
For all sufficiently large $n$ the following construction
attains the lower bound as a limit. Start with
$h=\beta(e^x-1)/x$, $g=0$ on $D_n$. Proceed upwards by
$$
             h=\min(Cn,Kh),\qquad g=(h+Kg-q)_+.                 \tag{3}
$$
This works also keeping only edges $3z+1=2^r y$ of gap
$r\le10n$ in both sums and extending by zero off the retained
tree.

For $q=(1-a)\mathbf1_{3\nmid y}+aK1$, $0\le a\le1$,
(1) holds with $\beta=(2+a)/3$. The truncated construction
may truncate $K1$ in this reward too. The transferred rewards
of [[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 (1)]] also satisfy the hypotheses,
with $\beta$ the limiting average of their table means.

## What it says

For the upper bound, stop a competing certificate at the
first active cap of a separate flow with a tunable terminal
reward. Its stopped capacity and its surviving visitor mass
enter the running budget with different weights. Varying
the terminal reward gives the second upper bound in (2).

## What it does not give

The bounds leave $U_C$ undetermined at a fixed positive
slope for $\beta>0$. The asymptotic in $C$ follows after
taking the horizon limit in the definition of $U_C$.
The argument does not determine $M$.

## What was on file and what is new

L16106 gives the capped flow limit without charging each
step. L16023 prices a running reward without the linear
cap. L16131 gives two-sided orders for losses under moving
caps and bounds on credit. Here the linear case has an
explicit leading coefficient and the same calculation
allows rewards depending on a distant ancestor. This is
a comparison with these records only.

## Standing

Proved at tier 0. The GPT-6 card author read the working
argument on clipped inverse trees and the finite-horizon
reward estimates. The terminal reward and stopped comparison
come from the working argument. The author derived the
proof here using a short final block, the mean condition
(1), and optimization over the comparison parameter.
The stated inputs and indicated proof passages are taken
as premises. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106 and proof Sections 1, 4, and 5]]
supplies the stationary tails, moving level approximations,
root response, and interior level limit.
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 (1) and proof Section 1]]
supplies the adaptive averages, the first-trit reward
estimate, and the comparison on moving levels. Both inputs
are tier 0.

## How to verify

In the [proof](_proof.md) check the terminal replacement on
low and high sites, the average of the increasing charges,
and the distinction between stopping before and through
a given level. The
[[theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence/_index|finite checks]]
compare recursive credit with stopped budgets on odd trees.

## Roadmap

The coefficient in the large-slope limit is determined.
The two constructions leave a gap at finite slope.
