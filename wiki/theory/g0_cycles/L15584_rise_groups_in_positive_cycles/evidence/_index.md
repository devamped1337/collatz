---
name: theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence
desc: |
  Check the height, probability and scale constants with
  rational arithmetic. Test the three-place product on
  all selections of groups in short integer paths.
created: 2026-12-26T20:35:17Z
updated: 2026-12-26T20:35:17Z
---

# theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence

[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_index|..]]

[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/main.py|main.py]]: ...

***

Run either command from the repository root. Both modes use
Python and the shared tools package and take a few seconds.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15584_rise_groups_in_positive_cycles/evidence/main.py --quick
~~~

## Constants and windows

Both modes perform the same numerical checks for
[[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/_proof|the scale argument]]
and [[theory/g0_cycles/L15584_rise_groups_in_positive_cycles/counts|the count of windows]].
Use exact fractions. Bound each exponential in a denominator
from below by its first 30 nonnegative terms. Check the
probability margins, the loss from rounding the order
threshold and the stability of the order parameter from
$K=49$ onwards. For the large parameter estimate check
the uniform inequalities on coefficients and the first
47 values for the induction in steps of 16.

Compute the integer charges for $1\le K<49$. The largest
required additive coefficient after rounding up is 1519.
Check the threshold at each $5\le K\le48$ and the sum
of cubes inequality above that range. Test the early
integer values of $t$ and the two linear comparisons.
Of the 464 dyadic slices, 443 use the window sum at both
endpoints. The rest use the linear estimate. Finish with
the constants in the bound for $t>2^{45}$.

For path counts check the growth factor and log errors,
both sets of local ranges, the thresholds with shifted
charges and the large scale estimate. With shifted charges
420 slices require the sum. For the powers of four verify
the probability and grid margins, compute the charges
through $K=26$, then check the uniform bounds starting
at $K=27$.

## Orbit examples

Take all lists of eight gaps from $\{1,2,3,4\}$ beginning
and ending with 1, or five gaps in quick mode. Solve the
composed affine equation modulo twice the halving denominator
to make the last site odd. Add one period of this congruence
to the starting value and verify every division and odd
site by direct iteration.

For every nonempty selection of complete rise groups,
read each complementary piece separately. Compute its
correction by forward recursion and compare the result
with the difference of the scaled endpoints. Check both
bounds in (3), the exact dimension accounting for both
boundary pieces, the sum of the vector,
and the product bound (4) by removing the exact powers
of two and three. At two use the sum in place of the first
coordinate. Full mode checks 24,958 selections and quick
mode checks 226. These are finite paths and need not close.
The intersection and polynomial arguments require the proof.
