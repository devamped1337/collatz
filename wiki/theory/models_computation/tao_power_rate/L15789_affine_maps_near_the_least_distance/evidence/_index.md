---
name: theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence
desc: |
  Count the unused sign extensions and check the two
  residue computations for affine inputs with denominator
  dividing nine, including idle runs at the final date.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence

[[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_index|..]]

[[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/main.py|main.py]]: ...

***

Run at repository root. Allow a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/main.py --quick
~~~

For $d=1,2$ and $r=z/9$ with $-10\le z\le10$, enumerate
the $2^m$ base residues at $m=9$ (quick mode $m=7$).
Compare the two mean formulas for $L_m-d$.
With $q=\lfloor m/2\rfloor$ use the exact binomial sum
for the signs left unused when $Q_m<q$. Check that
$2q\Pr(Q_m<q,d+S_q<0)$ bounds the loss in passing from
the deterministic mean in (6) of the
[[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_proof|proof]]
to $L_m-d$.

Reconstruct the offset modulo $2^m$ from the active bits
and the idle positions. At each idle run test the exact
divisibility and congruence in (12) and (13), including
zero remaining ternary depth. The full enumeration
has 21,504 pairs and 7,158 runs, of which 2,150 end at
the deadline. Quick mode has 5,376 pairs and 1,430 runs,
of which 458 end there. These finite checks do not test
the asymptotic estimates.
