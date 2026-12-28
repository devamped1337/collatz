---
name: theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence
desc: |
  Enclose infinite roots on test words and compare them
  after each bit change or swap. Check first records and
  a periodic rational example.
tags: []
sources: []
created: 2026-12-26T08:10:42Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence

[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_index|..]]

[[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

Use exact integers and fractions. For every word of length
$n$, append an infinite tail of zeros. After ten additional
zeros the remaining sum in the root equation is between
$8Cu/(1+3\lambda u)$ and $8Cu$ at the current power $C$
and multiplier $\lambda$. Bisect at most twenty times with
these two bounds. For every change $0\to1$ and every swap
$01\to10$, require the upper endpoint of the new bracket
to be strictly below the lower endpoint of the old one.
Full mode takes $n=6$ with 192 changes and 80 swaps.
Quick mode takes $n=4$ with 32 changes and 12 swaps.
Check the first-record bounds of [[theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/_index|L15449]] on all these
words, with 98 records in full mode and 19 in quick mode.

In both modes use $m=3$, $K=3$, $N=120$. Solve for the
fixed point $y$ of the formal affine word
$10\,1^8\,0101\,1^{472}\,0^{280}$. The odd preimage
$x=(2y-1)/3$ lies strictly between $11/4$ and $3$.
Check its congruence modulo $120$ and denominator coprime
to $720$. Follow the actual numerator parities through the
first step and the full 766-step word. Every image is above
$x$ and the last is $y$. The separate comparison
$3^{251}<2^{400}$ checks the constant
$51/(50\delta)<4$ in the window estimate.

The test paths with zero tails need no positive mass.
These checks do not decide whether there is an ordinary
miss, nor do they test a limiting frequency.
