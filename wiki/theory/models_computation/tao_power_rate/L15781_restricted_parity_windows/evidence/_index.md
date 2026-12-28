---
name: theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence
desc: |
  Test the residue formula in both directions and compare
  the sets placed by strict inverse words with direct counts
  in two subintervals. Include moduli sharing factors with six.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence

[[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_index|..]]

[[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow several seconds. The checks use integer arithmetic.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/evidence/main.py --quick
~~~

## Congruences

For each $1\le M\le36$ (quick mode through 12) and every
$0\le a<M$, take $x=a+kM$ for $-8\le k<8$. Put $u=v_2(M)$.
Check that exactly eight distinct outputs occur after $u+1$
steps with the last step odd. Require each output to be two
modulo three. At every integer between the extreme outputs,
including both ends, compare recovery or rejection by
[[theory/models_computation/tao_power_rate/L15781_restricted_parity_windows/_proof|equation (5)]]
with the direct image and its preimage.

## Placement

Use $h=17$, $t=34$, $j=14$, strictness $1/8$, and endpoints
$y=11,17$ (quick mode only 11). For each $M=6,9,12,18$
enumerate inverse suffixes with the required count, keeping
strict paths from units. Lift through (5) in every class.
Compare the resulting starts without repetitions with a
forward scan on
$$
                 y-6<3^j2^{-t}x\le y
$$
inside $[1,1+2^h)$. The forward test requires endpoint $y$,
count $j$, an odd step at date $u$, and a strict suffix
from an odd site at $u+1$. That site is automatically
prime to three. Check that the first contraction to scale
$2^{-h}$ has not occurred through $t$.

The entries give occupied classes and total starts.

| $y$ | $M=6$ | $M=9$ | $M=12$ | $M=18$ |
| --- | --- | --- | --- | --- |
| 11 | 6, 45 | 9, 50 | 12, 44 | 17, 45 |
| 17 | 6, 8 | 6, 10 | 4, 4 | 8, 8 |

These examples test the placement argument with different
coverage of the classes. They do not test an asymptotic
instance, the strict arrival theorem, or the probability
estimate for the remaining bits.
