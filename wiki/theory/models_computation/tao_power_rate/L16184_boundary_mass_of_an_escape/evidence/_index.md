---
name: theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence
desc: |
  Test the binary and real prefix identities, periodic readings,
  a fixed odd trap and congruence-preserving changes.
tags: []
sources: []
created: 2026-12-27T10:47:19Z
updated: 2026-12-27T10:55:41Z
---

# theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence

[[theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/_index|..]]

[[theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence/main.py
~~~

The program uses Python integers and exact fractions, the repository
checker and `evidence/util/acoustic_layers.py` in L16182.
Allow a few seconds. The option `--quick` reduces the first two
ranges only.

**Finite cuts.** For starts 1 through 256 and cut lengths 1 through
64, check the calibration, telescoping identity and binary residue
modulo $2^t$ at each length $t$. These are 16384 cuts. Quick mode
uses starts through 32 and lengths through 16.

**Periodic readings.** For each binary word of length $1\le n\le10$,
sum the prefix slopes through length $n-1$ and divide by one minus
the full slope. Require an odd denominator at most $3^n$. Store the
shortest repeating block at each reading and require it to agree
on every collision. The 2046 words must give 1966 different readings.
Quick mode takes lengths through five and checks collisions without
the full-range count.

**Fixed trap.** At $M=10^{12}+3$ check the native first visit to
one at 162 steps, the fixed successor under the edit, delay $-2$
and error $-2(M+1)$. The all-odd geometric recurrence gives squared
norm 3 and endpoint mass $1/3$.

**Congruence tests.** Use $Q=-1$ or $Q=2^s w$ for $0\le s\le6$ and
$w=3,9,15$. Put $m=2^{1+v_2(|Q|)}$. Start at $mu-1$ for
$u=7,12,15,19$ when prime to three. Check 128 steps per chain for
readiness, growth, congruence and the delay residual. Require at
least one edit per chain and exactly 4518 edits across 70 chains.
For positive $Q$ and odd units modulo three from 101 through 159,
enumerate $0\le k<m$ and require a unique preliminary link reaching
$-1$ modulo $m$ after the next $s$ native steps. There are 420
such tests.

No finite prefix certifies escape, a positive operator gap or
infinitely many returns to a bin. The [proof](../_proof.md) treats
these implications separately.
