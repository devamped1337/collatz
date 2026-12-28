---
name: theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size
desc: |
  With a fixed deficit of odd steps and any fixed set
  of terminal sites, the normalized ballot count has an
  extended limit on its parity. A positive series at the
  first crossing of a sloping boundary tests finiteness.
tags: []
sources: []
id: L15878
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2, binary log,
  theta=log 3 and gamma=1-theta/2. Let D_i be twice the
  number of odd departures in i steps minus i and
  M_s=max_(0<=i<=s) D_i. Fix an integer h>=0, real rho and
  any set A of positive integers. For integers s,H>=0 put
  W=rho+gamma s-theta H/2 and f(s,H)=2^(-W) times the
  number of 1<=y<=2^W with M_s(y)<=H, D_s(y)=H-h and
  T^s y in A. As p tends to infinity through integers
  congruent to h modulo two, p^(3/2) f(p,0) has a limit
  in [0,infinity]. For any fixed L>10+abs(rho) this limit
  is finite iff the sum of (H+1) f(s,H) over s>=0, H>=1,
  s+H congruent to h modulo two and -2<=W-H-L<0 is finite.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13856]
created: 2026-12-27T02:26:09Z
updated: 2026-12-27T02:26:09Z
---

# theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_proof|_proof]]: Stop a fair walk when the log cutoff drops below
the remaining allowance plus a constant. Reverse
from a fixed cell and use reflection to control
late boundary violations and the signed errors.

[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence/_index|evidence/]]: Compare forward and reversed counts through first
crossing. Rebuild the ballot counts from the signed
errors and the stopped rows with exact rational cutoffs.

***

**At a fixed ballot height the normalized count has a
limit, possibly infinite, for every fixed set of endpoints.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$.
Let $J_i$ count the odd departures in the first $i$ steps,
$D_i=2J_i-i$, and $M_s=\max_{0\le i\le s}D_i$.
Fix an integer $h\ge0$, a real $\rho$, and any set
$A$ of positive integers. Set $X_p=2^{\gamma p+\rho}$.
Then
$$
 \lim_{\substack{p\to\infty\\p\equiv h\bmod 2}}
 \frac{p^{3/2}}{X_p}\#\{1\le x\le X_p:
      M_p(x)=0,\ D_p(x)=-h,\ T^p x\in A\}                      \tag{1}
$$
exists in $[0,\infty]$.

For any fixed $L>10+|\rho|$ and integers $s,H\ge0$ put
$$
 \begin{aligned}
 W&=\rho+\gamma s-\theta H/2,\qquad V=W-H-L,\\
 f(s,H)&=2^{-W}\#\{1\le y\le2^W:
       M_s(y)\le H,\ D_s(y)=H-h,\ T^s y\in A\}.
 \end{aligned}
$$
The limit in (1) is finite exactly when
$$
 \sum_{\substack{s\ge0,\ H\ge1,\ s+H\equiv h\bmod 2\\-2\le V<0}}
                        (H+1)f(s,H)<\infty.                   \tag{2}
$$

## What it says

Here $H$ is the allowance left before the excess would
cross the barrier. When $V$ first becomes negative, the
remaining $s$ steps have a starting cutoff comparable
to $2^H$ up to a fixed factor. The series keeps exactly
these scales. Its convergence does not depend on the
choice of $L$ in the stated range.

## What it does not give

The criterion leaves the value and finiteness of the
limit to be determined for particular endpoint sets.
Neither $h$ nor the offset $\rho$ varies with $p$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]]
gives an endpoint profile with a deficit or a date shift
on the square root scale. Both scaled parameters here
tend to zero. The limit uses an extra factor $\sqrt p$
and retains the contributions at bounded remaining dates.
[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_index|L15654]]
sums strict counts over dates and gives a lower bound at
one date. The barrier here allows equality.

**The search behind "new".** On 2026-12-27 the comparison
covered the ledger, theory, research, and library cards
for fixed ballot heights, strict returns, strict excursions,
$M_p=0$, and tilted minima. No outside search was made.

## Standing

Proved, tier 0. A working text supplied the boundary
expansion and the reversed walk. The GPT-6 card author
read that argument in full and rederived the crossing
limit, the uniform lower bound, and the series test.
No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
at tier 0 removes one ternary class with the maximum,
excess, and site retained. The author checked its statement
and the reduction to these three observations, taking
the digit estimate as given.

## How to verify

In the [proof](_proof.md) check the strict cut at the
boundary, the reversed transition weights, and the two
uses of reflection in controlling long paths. The
[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence/_index|finite checks]]
compare the two walk counts and reconstruct the signed
expansion on both parities.

## Roadmap

The extended limit and the finiteness test are proved.
Using (2) for a given set requires control of its counts
near the boundary.
