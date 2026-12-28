---
name: theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence
desc: |
  Check critical gradient energy on four edited chains and
  the record split used to bound concentration away from zero.
tags: []
sources: []
created: 2026-12-27T10:46:08Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence

[[theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/_index|..]]

[[theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence/main.py
~~~

Allow up to a minute. This uses Python integers and fractions,
the repository checker and `util/crossing_paths.py` from
[[theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/evidence/_index|the crossing evidence]].

**Transport.** From 11 use the signed odd choice and the class
preserving additions 3 and 6. From 23 use the addition 12.
Check 96 steps per chain (16 with `--quick`). Verify the unit
condition, growth by at least $4/3$ and the retained congruence
for each positive addition. Starting with $u=1$ at $z$, update
$v=3xu/(2y)$ at $x\mapsto y$. Check $yv=z(3/2)^j$ after $j$
steps. At every prefix compare the sum of $x(v-u)^2$ with
the sum of $u^2/(9x)$ plus the correction obtained from
$(2y-3x)^2$.

**Records.** Use the unedited rules with $c=-1,1,5,7,17$ on all
starts from 16384 through 20479 (through 16447 with `--quick`).
For each strict record through time 14 compare powers of two and
three using the score $2^{15t}/3^{16J_t}$, where $J_t$ counts odd
departures. Among suffixes of lengths $j$ from $\lceil t/2\rceil$
through $t$, take the last minimizer of
$2^{31j}/3^{32(J_t-J_{t-j})}$. Check the length bound, the
strict comparison for every longer suffix, and the original
strict record test on all nonempty suffixes of the selected
segment. Verify the amplitude ratio by multiplying the odd
updates along the path and by splitting at the selected site.
Full coverage gives 94802 record splits.

The finite checks address the transport algebra and record
selection. They do not prove the infinite product bounds, the
limiting gradient coefficient, the concentration estimate or
the existence of an ordinary escaping component.
