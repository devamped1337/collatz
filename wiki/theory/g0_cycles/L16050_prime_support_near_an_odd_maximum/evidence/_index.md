---
name: theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence
desc: |
  Test carry and gcd bounds, prime power insertions,
  and sliding window inequalities by exact integer products
  on positive odd paths. Check two decimal comparisons.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence

[[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/_index|..]]

[[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence/main.py
```
or append `--quick`. Both modes use Python integers and
fractions and take a few seconds or less.

For the [[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/_proof|arc estimates in L16050]],
take all odd starts below the cutoff and keep paths ending
at their maximum above one. Test every carry identity,
common divisor bound, and insertion of a repeated prime
power exceeding $2(L+1)$ by comparing the integer products
whose logs are the coordinates. The test counts insertions
after the first for each prime at this finite threshold.
For every window length from two to $L+1$ compare the
product of pairwise gcds with the product divided by the lcm,
using both the original values and their radicals. Also
test the averaged upper bound on the gcd loss.

| Mode | Returns | Cutoff | Paths | Pairs of gcd above $2(L+1)$ | Later insertions |
| --- | ---: | ---: | ---: | ---: | ---: |
| Quick | 8 | 512 | 24 | 10 | 10 |
| Full | 8 | 8192 | 367 | 208 | 169 |
| Full | 16 | 8192 | 124 | 81 | 62 |

The program also checks the comparisons with $1.84$ and
$0.324$. The path tests exercise finite steps of the proof.
They do not test the asymptotic lengths and constants,
rational abc, or any nontrivial positive cycle.
