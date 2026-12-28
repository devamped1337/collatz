---
name: theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/_proof
desc: |
  Remove the first bit to route each source. Allocate the
  common budget along prefixes. An alternative proof extends
  lower bounds on leaf masses one level at a time.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/_index|source and budget conventions of L15752]].
We use only finite linear programming duality and elementary
properties of the two word orders.

## 1. Feasible functions

Given a target $y$ modulo $2^{r-1}$, its even and odd
parents modulo $2^r$ are $2y$ and $3^{-1}(2y-1)$. These
have the prescribed parities and are unique. Induction gives
the word bijection and the two arguments of $A$.

Write $D_v$ for the full words beginning with $v$. Then
$A1_{D_{jv}}=m(j)1_{D_v}$ and $A1=2$. From (3) and (4)
take $g=\sum_v q_v1_{D_v}$. The row difference $Ag+b-g$
is exactly $\sum_v d_v1_{D_v}$, so all bounds hold.

Conversely let $g$ witness feasibility. Starting at zero,
iterate $g_{n+1}=(Ag_n+b-e)_+$. Positivity gives $g_n\le g$.
Represent $g_n$ by nonnegative coefficients $q_{n,v}$ on
the cylinders $D_v$, starting with all coefficients zero.
The coefficients of $Ag_n+b$ are
$$
 h_v=b(v)+\sum_{j:\,jv\in S}m(j)q_{n,jv}
                 +2[v=\varnothing]q_{n,\varnothing}.
$$
At node $v$ spend
$$
 d_{n,v}=\min\left(h_v,\left(e-\sum_{u\prec v}h_u\right)_+\right)
$$
using proper prefixes in $S$. Set $q_{n+1,v}=h_v-d_{n,v}$.
On each full word this spends at most $e$, leaving precisely
$g_{n+1}$. Also
$$
 q_{n+1,v}=\min\left(h_v,\left(\sum_{u\preceq v}h_u-e\right)_+\right)
$$
is increasing in the old vector. Iteration from zero thus
increases each coefficient, bounded by $\max g$ because
$D_v$ is nonempty. Take limits, including in the formulas
for $d_{n,v}$. The inequalities (4) hold even with the cap.
Only the root equation differs from (3). It reads
$d_\varnothing=q_\varnothing+\sum_{j\in S,\ |j|=1}m(j)q_j$.
Subtract $q_\varnothing$ from both root variables. This
gives (3) and preserves (4).

## 2. Pricing the mass

Multiply (3) by $m(v)$. The identity $m(jv)=m(j)m(v)$
means that the mass $m(w)b(w)$ can travel up the chain of
suffixes of $w$. At $v$ it can stop, contributing to
$m(v)d_v$, or continue, contributing to $m(v)q_v$. All
mass stops by the root. Conversely any such allocation gives
the balances by addition. One can split incoming mass in
any proportions at a shared node.

Omit the cap. For $e=1$ the vectors $d$ in (4) alone are
the convex hull of prefix antichain indicators. To see this,
give $v$ a half-open interval of length $d_v$ in $[0,1)$
starting at $\sum_{u\prec v}d_u$. Comparable nodes receive
disjoint intervals. A uniform point selects an antichain
with marginals $d_v$. Conversely each antichain meets each
prefix chain at most once.

The set of feasible source masses at budget $e$ is a compact
convex polytope. Indeed one can specify nonnegative amounts
for each source and each stopping suffix, with totals bounded
by $e m(v)$ at each $v$. For nonnegative prices its maximum
priced mass is $eC(\lambda)$. The interval argument gives
the upper bound by scaling. For equality, at every node
of a maximizing antichain assign the whole $e m(v)$ to
a highest priced source ending there. For $e=0$ only zero
mass is possible.

The set is closed under coordinatewise decreases down to
zero, since mass can be discarded. In any separating linear
functional for a nonnegative input, replacing negative prices
by zero therefore preserves the maximum over the set while
weakly increasing the price of the input. Thus feasibility
is equivalent to all the inequalities
$$
 \sum_{w\in W}m(w)b(w)\lambda_w\le eC(\lambda)
 \qquad(\lambda\ge0).
$$
This proves (1). The maximum exists by normalizing
$\max_w\lambda_w=1$, since the empty suffix alone gives
$C(\lambda)\ge1$ then. For one source divide each suffix
weight by $m(w)$ to obtain the stated reciprocal sum.
The equality construction routes all the mass and (3)
recovers a witness.

To obtain (2), let $s$ range over the feasible mass polytope
at $e$ and impose $m(w)b(w)\le s_w$ on the unit box of
sources. This is equivalent by downward closure. Dualize
just those inequalities at prices $\lambda\ge0$. The maximum
over $s$ contributes $eC(\lambda)$, and the maximum over
the box contributes the positive parts in (2). Finite linear
programming duality gives equality, since the program is
feasible and bounded. One may restrict each price to
$[0,h_w/m(w)]$ by monotonicity of $C$.

## 3. A direct dual proof

For (1) the original program has dual objective
$\sum_w b(w)\mu(w)$ on nonnegative masses on full words,
with total mass at most one. Write $\mu(v)$ for the mass
on $D_v$. The column for $g(jv)$ imposes
$$
 \mu(jv)\le m(j)\mu(v),\qquad |jv|=r,
$$
since it feeds $v0,v1$. Summing over last letters gives
the inequality also at each shorter positive length.

We show that $C(\lambda)$ is the minimum total mass with
these column constraints and $\mu(w)\ge m(w)\lambda_w$ on
$W$, omitting the unit bound. On the full prefix tree give
$v$ the demand $a(v)=m(v)\max_{w\in W,\ w\text{ ends in }v}
\lambda_w$, using zero for an empty list. Set $H=a$ at
depth $r$ and compute upwards
$$
 H(v)=\max(a(v),H(v0)+H(v1)).
$$
The root value is $C(\lambda)$ by splitting antichains at
each node. Dropping initial letters in the column inequalities
gives $\mu(v)\ge a(v)$, hence $\mu(v)\ge H(v)$ by additivity.

Conversely $H(jv)\le m(j)H(v)$. This follows for the demands
by inclusion of suffix lists, and then for the child sums
by upward induction. Start with $\mu(\varnothing)=H(\varnothing)$.
Give each first child a mass between $H(j)$ and
$m(j)\mu(\varnothing)$, with total the root mass. This is
possible since the lower bounds sum to at most the required
total and the upper bounds to twice that total. At a nonroot
internal node $jv$ split its mass between $jv0,jv1$, using
the intervals
$$
 [H(jvi),m(j)\mu(vi)]\qquad(i=0,1).
$$
Assign one level at a time so the endpoints are known.
The intervals are nonempty, their lower bounds sum to at
most $\mu(jv)$, and their upper bounds sum to
$m(j)\mu(v)\ge\mu(jv)$. This proves the extension.

Normalize the extension by its total to meet the unit
constraint. Its dual value is at least the ratio in (1)
by nonnegativity of $b$. In reverse, for a dual vector
use $\lambda_w=\mu(w)/m(w)$ on $W$, giving $C(\lambda)\le1$.
A zero price vector contributes zero. This proves (1) again.

Prices restricted to indicators need not suffice. At depth
one take $b=(1,1/2)$. The three nonzero indicators yield
ratios $1/2,1/2,5/8$. Prices $(1,1/3)$ give $3/4$, attained
by $g=(1/2,0)$ in the primal.
