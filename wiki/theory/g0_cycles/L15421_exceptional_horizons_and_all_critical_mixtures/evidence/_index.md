---
name: theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence
desc: |
  Enumerate joint exponent images and test the two coprimality
  requirements on a multiplier by exact congruences.
tags: []
sources: []
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence

[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_index|..]]

[[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence/main.py
```
or add `--quick`. Both modes take about a second with integer
arithmetic and the repository tools.

The [[theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/_proof|shift estimate]] bounds the
probability of a joint target by the reciprocal of the least
common multiple of the projected orders $n_p(lq)$. Compute
$d_p$ by listing all products of powers of two and three,
then enumerate the image of every exponent pair modulo that
least common multiple. Test the projection orders, largest
target count, and the necessary divisibilities for nonzero
shifts of both signs through a full period.

| Primes | $l$ | $q$ |
| --- | --- | --- |
| 5, 7, 13, 17, 19 | 6 | 667 |
| 5, 7, 13, 17, 19 | 5 | 23 |
| 5, 7, 7, 13 | 4 | 29 |

For the first two rows, also compare all central congruences
modulo $p^a$ for $1\le a\le4$ on pairs of exponents from one
through 32 before and after multiplication by $q$. The quick
run keeps the first row with $667=23\cdot29$. Both modes check
the two failure cases at five. Squaring creates a hit from
$3-2$, and taking fifth powers increases the valuation of
$3^2-2^2$. This tests the finite group calculations. It does
not test the shifted-prime count or any asymptotic claim.
