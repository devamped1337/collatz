---
name: theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence
desc: |
  Check every order-eleven inequality in the nine-bit table
  and the numerical bounds for both method obstructions.
tags: []
sources: []
created: 2026-12-27T11:49:47Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence

[[theory/g0_cycles/L16186_high_moments_of_periodic_sites/_index|..]]

[[theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence/main.py
~~~

Allow about one minute. The program uses the repository checker,
Python integers, fractions and the logarithm helper in L16185.
It reads no external tables.

**Moment.** Integer iteration starts at six bits and lifts both
indices at seven, eight and nine bits. The candidate uses a root table
with $2^{16}+1$ entries, each bracketed by consecutive integer powers.
The final vector has 131,072 entries, minimum 95139454, maximum
268435456 and sum 15520975633496. For each entry the program checks
the two lift sums directly by taking eleventh powers with cleared
denominators at $V=3797930/10^6$. The validity of that test does
not depend on convergence of the iteration.

**Logarithms.** Both modes use rational series enclosures to check the
entropy parameter and entropy, the exponent below $0.9090$ and the
gain comparison at the stated cap. They check the numerical lower
bounds $0.904$ and $0.90805$ for the two methods, including the tilt
slope, intercept and both entropy estimates. These are restrictions
on those calculations only.

**Quick mode.** With `--quick` the program uses a 4,097-entry root
table, performs the six-bit iteration and tests a uniform vector
on its 2,048 rows at $V=4.2$. Only full mode checks the nine-bit
certificate at the smaller cap.

The separation argument, projection estimates and limiting deductions
are in the proof.
