---
name: theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_proof
desc: |
  A change of two integer coordinates separates the two
  phase readings. On an escaping tail take arbitrary finite
  quotients before passing to the limit in the modulus.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|the two-clock meeting formulas]].
We use the conditional label law of L15409 and the positive
predecessor bound of L13795.

## 1. Halvings and completed steps

A shortcut step is one halving preceded, for an odd site, by
one ordinary odd step. Thus
$$
                   T^t y=U^{t+J_t(y)}y .
$$
These ordinary dates are zero and all dates immediately after
a halving. If a common ordinary site lies off either grid, it
is even. Advance through its halving to obtain a common site
on both grids. This proves equality of the component relations.

Expanding a least shortcut lap gives an ordinary return in
$P=p+q$ steps, ending in a halving. A shorter least ordinary
lap would repeat an integral number of times to form that word.
It too would end in a halving. Its positive number of halvings
would be smaller than $p$, contradicting minimality on the
shortcut grid. In particular every shortcut cycle site is an
ordinary cycle site. Conversely, on the ordinary lap all
sites just after halvings lie on the shortcut lap by the
expansion just proved. For example $4$ belongs to
the ordinary cycle of one and lies one halving before the
shortcut cycle. If entry into an ordinary cycle occurs at an
inserted site, advancing one halving gives a shortcut cycle
site on the grid.

## 2. Component law and phases

Use [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]] with empty target set. In either sample, given
permanent disagreement, the components and any permitted fixed
finite readings on the two rows have joint law within $o(1)$
in total variation of two independent draws, uniformly in
$1\le k\le X$. A draw chooses $C$ with mass $d_C$ and has
uniform reading in the prescribed quotient for that component.
The $d_C$ are natural densities and sum to one. The survival
estimate there makes the conditioning possible for all large $X$.
This is the input using the finite-place rational Subspace
Theorem at infinity, $2$ and $3$. Equality of the component
labels already gives the common-site formula.

To see $d_C>0$, take any start in $C$, halve to an odd site
$y$, and let $z$ be the odd part of $3y+1$. This $z$ is in
$C$ and prime to three. By [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]] with $e=0$, for all large
$X$ at least $X/(2^{3750000000}z)$ positive integers below $X$
reach $z$ by odd returns. Each belongs to $C$.

Fix one shortcut cycle site in each cyclic component. Let
$(t,j)$ count the shortcut duration and odd departures to
that site. Different visits give the same class modulo
$\mathbb Z(p_C,q_C)$. On this quotient take
$$
 (t,j)\longmapsto
       (t\bmod p_C,\ (t+j)\bmod P_C).
$$
The map kills the lap. It is onto the full product since
$(t,j)\mapsto(t,t+j)$ has an integral inverse. In particular
coprimality of the two periods is unnecessary. These are
travel times to the same site on the two clocks.

On a shared cyclic component, $E_V(a)$ holds exactly when
the second travel time minus the first on clock $V$ equals
$a$ modulo $r_C(V)$. For necessity, advance a meeting to the
chosen reference site. For sufficiency, add laps to the two
visits so the second date exceeds the first by exactly $a$.
Thus $E_V(0)$ costs a factor $1/r_C(V)$ under the product
law. Requiring $E_V(a)$ as well restricts to $r_C(V)\mid a$.
The two phases are independent on each row, giving the joint
weight $1/(p_C P_C)$.

## 3. Nonperiodic tails and the limits

In each nonperiodic component compare a start to a fixed
reference start. Take the difference $(t,j)$ of their two
duration and count vectors to any common shortcut site.
Another such site gives the same vector. Along the common
tail both vectors increase alike and no site repeats. Equality
at a common shortcut date forces equal $t$ coordinates relative
to the reference. For ordinary time it forces equal $t+j$
coordinates, by advancing to the next completed step if needed.

For each fixed integer $M\ge1$ project onto $t$ or $t+j$
modulo $M$ on every nonperiodic component. Each projection is
onto. Under the conditional product law the cost of equality
on a shared nonperiodic component is at most $1/M$ after
summing its weights. The actual probability is at most
$1/M+o(1)$. Send $X$ to infinity first, then $M$ to infinity.
All sums here are justified by the total variation conclusion
of [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]], or by restricting to a finite list of components
before passing to the limit. This proves the formulas for
$S_V$ and $M(a,b)$. Inverting the divisor sum in each coordinate
uses $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$.

## 4. The two ceilings

Every positive shortcut cycle has at least one odd step and
there is no positive fixed point. Thus $p_C\ge2$, $P_C\ge3$.
The sum of the squared densities of cyclic components is at
most one. Equality requires a single component of mass one.
Since each component has positive density, the only possibility
is the component of one alone. Conversely its periods are
$2,3$, proving both equivalences.

Finite $\tau$ gives equal shortcut sites and equal ordinary
dates there, hence both meetings. It follows that
$$
 \Pr(E_V(0)^c)=\Pr(\tau=\infty)\big(1-\Pr_*(E_V(0))\big).
$$
Both factors $1-S_V$ are strictly positive, giving the stated
relative asymptotics.
