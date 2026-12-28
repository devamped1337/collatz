---
name: theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence
desc: |
  Compare every pair of interior dates to direct iteration
  at three sample lengths. Check the same-side exceptional
  primes and the displacement test by counting joint roots.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence

[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_index|..]]

[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence/main.py --quick
```
Both modes took less than a second in local tests.

Use one full odd period with arrival bit at each length
$6,9,12$, omitting $12$ in quick mode. The check finds
$8,38,226$ starts, respectively, passing all multiplier
tests and arriving odd. For every pair of intermediate odd
dates, choose an unused interval from three pieces with
boundaries between pairs. Read all sites outside it from
the two ends modulo $25\cdot7$ and compare the chosen sites
with direct iteration. Also check the divided displacement
formula with the exact gcd, including common primes of the
modulus and the unreduced denominator.

At $p=5,7,11$ count joint zeros among $X,3X+d,Y,Y-X$ for
all pairs $X,Y$ modulo $p$. The first two have disjoint
roots for $d=1$ and coincident roots for $d=p$. All other
pairs have one simultaneous zero. These are integer checks
on the local calculations in
[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_proof|Sections 1–3 of the proof]].
They do not test a limit theorem.
