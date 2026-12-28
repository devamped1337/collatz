---
name: theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence
desc: |
  Count finite gap lists from all odd classes, then check
  reversed offsets and the variance of overlapping tests.
  Compare finite currents by exact quadratic energy and
  verify the terminal correction to the discounted drift.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence

[[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/_index|..]]

[[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
and use integers and exact fractions.

## Gap averages

Use $D=4$ consecutive windows of $k$ gaps, $1\le k\le3$.
Keep each gap at most $G=3$. Quick mode takes $D=3$,
$1\le k\le2$, and $G=2$. Write $b=k+D-1$. Read the
first $b$ gaps of every positive odd class modulo
$2^{Gb+1}$. Check that every retained list of total $L$
occurs $2^{Gb-L}$ times.

Under this conditioning the independent gap probabilities
are $2^{G-g}/(2^G-1)$. Compute the density on $k$ trits
by summing the offsets with these weights. Check each
window in forward affine order against the offset from
its reversed list. At the density clipped at two, compare
the average over all $D$ windows with the predicted mean
and check that its variance is at most $(2k-1)/D$ times
the individual variance, as used in
[[theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/_proof|Section 3 of the proof]].

| Mode | Digits | Lists | Retained starts |
| --- | ---: | ---: | ---: |
| Full | 1 | 81 | 2401 |
| Full | 2 | 243 | 16807 |
| Full | 3 | 729 | 117649 |
| Quick | 1 | 8 | 27 |
| Quick | 2 | 16 | 81 |

## Discounted flows

With the loop deleted, grow the unit tree at one to
depth $n=5$ at gap limit nine, or depth three at gap
limit eight in quick mode. This gives $231$ sites including
$154$ terminal sites, or $22$ including $14$ in quick mode.
Require conservation up to the terminal level. At $p=2$
and $s=1,2$, compute the minimum cost per unit flow on
each subtree upwards. The site cost is $x^{1-s}$ times
squared flow. If the child coefficients are $c_i$, the
minimum cost of splitting unit flow among them is
$1/\sum_i c_i^{-1}$, by Cauchy–Schwarz. Sending mass in
proportion to $c_i^{-1}$ realizes it.

Check conservation and the predicted cost directly.
The excess for equal splitting must equal the energy of
the difference of the two flows. Check (7) with the
terminal $\nu$ mass subtracted from one, and (11) at
all $1\le j\le n$ with test $x\bmod27$. Its left side
uses depths through $n-j$ because only these vertices
have a full $j$ levels below them.

The tests do not estimate the infinite optimum, the
density of the basin, or the limiting profile.
