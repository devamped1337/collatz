---
name: theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels
desc: |
  Compare the ballot weight with the first sign on
  each exact pair of count and site. An absolute error
  bound allows a separate later date on each pair.
  It leaves the sign of the mean minus one open.
tags: []
sources: []
id: L15638
statement: |
  Use the positive shortcut T(2r)=r, T(2r+1)=3r+2.
  For x through X let D_i be twice the number of odd
  departures through i steps minus i, M_i=max D_j over
  0<=j<=i, K_i=(1-D_i)1_(M_i=0), z_i=(D_i,T^i x).
  Use binary logs, theta=log 3, beta=2/theta,
  N=floor(log(X)/(1-theta/2)) and m=N-l with integer
  0<=l=o(sqrt(N)). At each label z=(d,y) write A_z
  for the number of x with z_m=z and M_m=0, E_z for
  the sum of (-1)^x over all x with z_m=z. Put
  V(z)=max(1-d+beta log y-(beta-1)1_(y=2),0).
  As X tends to infinity the sum over z of V(z)
  times abs(A_z-2E_z) is o(X). Also the sum over z
  of the supremum over integers p>=m of the absolute
  sum on z_m=z of K_p-2(-1)^x max(1-D_p,0) is o(X).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856]
created: 2026-12-26T23:02:15Z
updated: 2026-12-26T23:02:15Z
---

# theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/_proof|_proof]]: Stop a fair walk at bounded height in the log
scale. On large weights compare survival with
the first sign by a reflected bridge. Control
future crossings on the remaining finite tails.

[[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence/_index|evidence/]]: Check the reflected prefix with fixed final bits
and the identity for all later dates in a finite
grid of actual terminal classes.

***

**At the critical time one can replace the surviving
ballot weight within each exact terminal class by a
signed weight using only the first parity and final count.**

## Statement

Use positive integers and let $X\to\infty$. Write
$T(2x)=x$, $T(2x+1)=3x+2$, $J_i$ counting odd
departures before date $i$, $D_i=2J_i-i$,
$M_i=\max_{j\le i}D_j$ and
$K_i=(1-D_i)[M_i=0]$. Logs are binary.
Put $B=\log X$, $\theta=\log3$, $\gamma=1-\theta/2$,
$c=\theta/(2\gamma)$, $N=\lfloor B/\gamma\rfloor$.

Let $m=N-l$ with $0\le l=o(\sqrt N)$. For every
label $z=(d,y)=(D_m(x),T^m x)$ put
$$
 \mathcal X_z=\{x\in[1,X]\cap\mathbb Z:(D_m(x),T^m x)=z\},
 \qquad
 A_z=\#\{x\in\mathcal X_z:M_m(x)=0\},\qquad
 E_z=\sum_{x\in\mathcal X_z}(-1)^x .
$$
Write $\beta=2/\theta$ and
$$
    g(y)=\beta\log y-(\beta-1)[y=2],\qquad
    V(z)=(1-d+g(y))_+ .
$$
For $z_i=(D_i,T^i x)$ the quantity $V(z_i)$ is
nonincreasing in $i$. Indeed the untruncated increment
at an even departure is at most $1-\beta$ except at
two where it is zero. At odd $w\ge3$ it is at most
$-1+\beta\log(5/3)<0$. At one it is again zero.
Also $g(y)\ge \log y\ge0$, so $V(z_m)$ dominates
$(1-D_t)_+$ for every $t\ge m$.

The weighted first-norm estimate is
$$
     \boxed{\displaystyle
      X^{-1}\sum_z V(z)\,|A_z-2E_z|\longrightarrow0 .}       \tag{1}
$$
The result continues to hold with
$V(z)=(1-d+\log y)_+$ by domination.

A consequence for the original weight is
$$
 \frac1X\sum_z\sup_{p\ge m}
   \left|\sum_{x\in\mathcal X_z}
          \{K_p(x)-2(-1)^x(1-D_p(x))_+\}\right|\to0.          \tag{2}
$$
The supremum is over integer dates, with no upper
bound, and may select a different date on each label.

## What it says

The error permits arbitrary restrictions of the joint
label and arbitrary later dates chosen separately for each
label. The variation in the initial parity inside each
class carries the main term after weighting. The absolute
values in (1) are outside the sums defining $E_z$.

## What it does not give

The comparison does not determine the sign of the
average of $K_N$ minus one. Dropping the weight loses
the control needed in (2).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
gives the critical count law. [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
gives the trit comparison including a running maximum,
then applies it to a decreasing iteration.
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]] uses
the following parity on a prescribed count row.
Here the first parity represents a survival event over
the full joint terminal partition. Uniformity in (2)
extends to unbounded observation dates.

**Search.** The ledger and theory, research and delayed
parity library pages were checked for the running
maximum, signed parity, first bit, critical count,
survival and terminal valuation. The comparison concerns
this corpus.

## Standing

Proved, tier 0. The Codex (GPT-6) card author derived
the weighted comparison and its extension to later
dates.
A separate Codex (GPT-6) reader, independent of the
writer and card author, read the working argument and
checked the statement, proof and use of upstream inputs.
This second reading confers no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
at tier 0 gives (1) of that claim for the positive map
at real height, namely the trit comparison with count,
maximum and endpoint retained. The author checked its
statement and use, taking the estimate as an input.

## How to verify

In the [proof](_proof.md) check the local error when the
comparison time is too short for the trit estimate, the
summation under the changed walk, and the roles of the
two ends of the bridge. Check separately the loss from
a late barrier crossing.
The [[theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence/_index|finite check]]
tests the bridge including its suffix and the later
weights on whole label classes.

## Roadmap

A bound from below on the signed sum in (2) at $p=N$
would give the same bound for the mean surviving
weight. No such estimate at the level one follows here.
