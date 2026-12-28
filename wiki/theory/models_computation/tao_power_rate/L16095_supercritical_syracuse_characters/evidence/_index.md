---
name: theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/evidence
desc: |
  Check the character at both denominators on every composition
  of a given duration and telescope reverse carries on every
  subinterval of a finite count word.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/evidence

[[theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/_index|..]]

[[theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/evidence/main.py|main.py]]: ...

***

Run from the repository root with the project environment.
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/evidence/main.py
```
Append `--quick` to reduce both ranges. The tests use integers
and modular inverses and take a few seconds or less.

For every positive composition of duration $d$ with any number
of gaps, form the ternary offset directly. Separately form the
real numerator from the reversed positions and compute its dyadic
correction. Test [identity (9)](../_proof.md) with $t=1$ for
$0\le k\le d$ by clearing denominators. Also test the character
from the extra term of (14) for every prefix length with $a=1$.

For all strings of $H$ counts in $\{0,1,2\}$, use initial
multipliers $2^{-5},3,2^8$ and compute the centered lifts
directly. For each multiplier and each interval of reverse
steps check the integer identity (12), its divisibility, and
the strict size and valuation bounds for nonzero groups when
$3^{u_b-u_a}>4^{b-a}$.

| Mode | Duration | Character tests | Steps | Intervals per multiplier |
| --- | --- | --- | --- | --- |
| Quick | 8 | 1152 | 4 | 810 |
| Full | 12 | 26624 | 7 | 61236 |

These checks give finite tests of the phase identities. They
do not determine any limiting constant, certify the imported
theorem, or test eventual maximization.
