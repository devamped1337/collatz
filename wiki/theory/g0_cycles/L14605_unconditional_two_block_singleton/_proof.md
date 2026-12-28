---
name: theory/g0_cycles/L14605_unconditional_two_block_singleton/_proof
desc: |
  L12550 gives K >= 8192 >= 1636 for the primitive period, and clause
  (c) of L14600 at (n,K)=(A,K) gives a gap above A^(-13.3). These are
  the two hypotheses of L11672, which then gives the claim. L13505(b)
  gives the gap bound by a second route.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-26T02:18:02Z
---

# theory/g0_cycles/L14605_unconditional_two_block_singleton/_proof

***

This is the proof of
[[theory/g0_cycles/L14605_unconditional_two_block_singleton/_index|L14605]].
It uses the statements of
[[theory/g0_cycles/L11672_christoffel_block_complexity/_index|L11672]],
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550]]
and clause (c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]].
Logarithms are natural.

## The two hypotheses of L11672

Let the cycle be as in the statement, with original primitive odd
period $K$ and total $A$ over one primitive period. L12550 states
that every primitive nontrivial positive ordinary odd cycle has at
least $8192$ odd phases, so $K\ge8192\ge1636$.

Multiplying $2^{e_i}=(3x_i+1)/x_{i+1}$ around the primitive period
gives $2^A/3^K=\prod_i(1+1/(3x_i))>1$, so
$\Lambda=A\ln2-K\ln3>0$. Clause (c) of L14600 at $(n,K)=(A,K)$, with
$K\ge4$, gives $\Lambda>A^{-13.3}$, where $A^{-13.3}$ is the positive
$t$ with $t^{10}=A^{-133}$. In particular $\Lambda\ge A^{-13.3}$.

## The conclusion

Both hypotheses of L11672 hold for the cycle, so L11672 applies to
every coprime positive two-block presentation of its original word in
the rotation arrangement: $h>K\log_32-13.3\log_3A-\log_3(4/3)$ and
$\min(n_0,n_1)=1$.

## The route through L13505(b)

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
gives $\Lambda>2^{-53}K^{-25/6}$ for all positive $n,K$ with
$n\ln2>K\ln3$. Since $A>\tfrac{79}{50}K$, from $2^{79}<3^{50}$, this
exceeds $A^{-13.3}$ once $K\ge29$, by the comparison
$2^{53}K^{25/6}\le(79K/50)^{13.3}$ there, which the evidence of L14600
checks in exact thirtieth powers at $K=29$ and which persists since the
exponent of $K$ on the right is larger. This route rests on Dusart's
published bound and Khinchin's Theorems 13 and 19.

## Remarks

The proof of L11672 reads its logarithmic hypothesis as Rhin's
Proposition at the triple $(0,A,-K)$, which gives
$|\Lambda|\ge A^{-13.3}$ on both sides. Only the positive side is needed here,
because every positive $3x+1$ cycle has $\Lambda>0$. Positive cycles
of $3x-1$ have $\Lambda<0$ and are outside the claim.

The proof of L11672 also cites a finite floor $K\ge1636$ from a
research page. L12550 gives the stronger floor $K\ge8192$ as a claim,
and this proof uses that.
