---
name: theory/models_computation/tao_power_rate/L15413_binary_length_variation/evidence
desc: |
  Check binary lengths, the product of odd corrections and
  the restart identity by exact arithmetic on two octaves.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15413_binary_length_variation/evidence

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|..]]

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15413_binary_length_variation/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.

For each $X\le x<2X$ compare $x,x+1$ at
$N=\lfloor(\log_2 X)/\gamma\rfloor$. Compute $N$ by the
integer inequality $4^N\le X^2 3^N$. The full run has
$X=1024$, $N=48$. The quick run has $X=128$, $N=33$.

Compute the integer updates directly and separately by
shortcut steps and the rational product of the corrections.
Check all dates through the odd site after $N$ departures,
including dates on runs of constant count. Restart at shortcut
date $\lfloor N/2\rfloor$ and check all later updated integers
through count $N$. Through $s$ distinct transient odd sites
the correction product is at most
$\prod_{i=1}^s(1+1/i)=s+1$. Check this upper bound after
dividing out the factor $4/3$ for each odd departure on
the cycle of one.

In the full run $401$ pairs have counted agreement by the
restart date, and in the quick run $46$ do. Their final
length differences all vanish. The sums of absolute differences
and squared differences over **all** pairs are $5535,66407$
in the full run and $621,6009$ in the quick run.

These are checks on the identities in the
[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_proof|proof]]. A positive finite sum gives no
information about the vanishing of the limiting square-root
mean.
