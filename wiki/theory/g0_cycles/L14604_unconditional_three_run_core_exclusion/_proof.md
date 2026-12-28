---
name: theory/g0_cycles/L14604_unconditional_three_run_core_exclusion/_proof
desc: |
  A nontrivial cycle of the stated shape has its minimum below
  (2^18433/3)K_0^(17/3) by L2921, with K_0 its primitive period, and
  so below the premise of L2982 at K, which then makes it trivial.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:07:46Z
---

# theory/g0_cycles/L14604_unconditional_three_run_core_exclusion/_proof

***

This is the proof of
[[theory/g0_cycles/L14604_unconditional_three_run_core_exclusion/_index|L14604]].
It uses the statement of
[[theory/g0_cycles/L2982_three_run_contracting_core_exclusion/_index|L2982]]
and the second assertion of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]].
Put $H(K)=(2^{18433}/3)K^{17/3}$, which increases with $K$.

Let the cycle be as in the statement, with minimum $m$ and $K$ odd
steps in the period that is tiled. If its shortcut cycle is $1,2$,
there is nothing to prove. Otherwise its odd labels form a nontrivial
positive integer cycle of the accelerated odd map
$x\mapsto(3x+1)/2^{v_2(3x+1)}$. Let $K_0$ be its primitive period, so
$K_0\le K$. L2921 gives $m<H(K_0)\le H(K)$.

Then every hypothesis of L2982 holds, the minimum premise included,
and L2982 says that the shortcut cycle is $1,2$. This contradicts the
case assumption. So the shortcut cycle is $1,2$ in every case.

The trivial cycle does occur in the stated shape: its odd exponent
word is $(2)$, a single exponent $e\ge2$ with no leftover ones. So
the conclusion cannot be strengthened to the absence of any cycle.
