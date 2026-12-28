---
name: theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence
desc: |
  Check the entropy and geometric factors, the ceilings in
  the prime rows, and both halves of signed progressions
  with and without a factor of three in the offset.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence

[[theory/models_computation/tao_power_rate/L16031_effective_deadline/_index|..]]

[[theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence/main.py
```
or add `--quick`. Allow several seconds. Both modes use
the shared harness, Python integers, and python-flint.

For [[theory/models_computation/tao_power_rate/L16031_effective_deadline/_index|L16031]],
evaluate the entropy savings and geometric factors for all
nine pairs by Arb interval arithmetic at 160 bits. Check the
ceiling of $B$ in every row of (a) and the coefficient of
$H+1$ in (b), along with the trivial range below $4r^2$.

For an exact test of the signed progressions in
[[theory/models_computation/tao_power_rate/L16031_effective_deadline/_proof|the proof, Section 1]],
take $q=\pm1,\pm5,\pm15,\pm27$ and $2\le h\le9$, or $h\le6$
in quick mode. On either sign of the shell
$|q|2^h\le|y|<|q|2^{h+1}$ take all multiples of each distinct
$\gcd(|q|,3^j)$ for $0\le j\le3$. Iterate directly under $T_q$
and compare the entire set of sites and their parity words
with the two halves of each lifted progression under $T_1$.
Use both lengths $\lfloor45(h-1)/37\rfloor$ and
$\lfloor3(h-1)/2\rfloor$, counting equal lengths once.

| Grid | Full | Quick |
| --- | ---: | ---: |
| Signed shells with length and divisor | 480 | 288 |
| Progression halves | 7920 | 4752 |
| Sites counted across the grid | 537504 | 64416 |

These checks do not reach the strong prefix thresholds or
verify the record estimate or number-theoretic inputs. The
[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence/_index|finite certificates of L16030]]
cover the separate inequalities for the longer test.
