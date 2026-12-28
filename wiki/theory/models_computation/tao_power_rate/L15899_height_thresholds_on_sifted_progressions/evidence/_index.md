---
name: theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence
desc: |
  Test the two clock regimes, reconstruct the exact
  valuation classes from their next digits, and compare
  the two ways of averaging a sampled class.
tags: []
sources: []
created: 2026-12-27T03:55:43Z
updated: 2026-12-27T03:55:43Z
---

# theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence

[[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_index|..]]

[[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.
The program uses Python integers and fractions with the
repository evidence tools and a separate infinity symbol
for a zero shifted input.

Use the notation of [[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_index|L15899]].
The checks concern the finite steps of
[[theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/_proof|§§1, 3–6 of the proof]].

| Range | Full | Quick |
| --- | ---: | ---: |
| Last start $X$ | 256 | 64 |
| Last delay $t$ | 7 | 4 |
| Number of progression indices | 256 | 128 |

For each $1\le x\le X$, delay $t$ starting at one, and
$0\le m\le t+2$, compute $Q_m(x)$ directly via $U$.
Check the restart at the delayed pair if $J_t(x)\le m$
and the bound $0\le Q_m(x)-x\le2^t$ otherwise.

For $d=1,3,15,45$ and $a\in\{1,d\}$ use $x=a+dn$
from index zero. Take the shift lists $(0)$ and
$(0,-45,210)$ and primes in two groups $\{3,5,7\}$
and $\{11,13,17,19\}$. Identify the infinite entries.
For every finite vector use one representative to
compute the step of the required divisibilities and
the forbidden next digits. Compare the resulting set
of indices to all occurrences found by direct division.
Check both bounds in (6) with $k=2$ and require a
strictly positive error somewhere.

For every odd $b<2X$ take the signed test at clock
three and cutoff $X/2$. Let $S$ exclude starts divisible
by any of the seven primes. Compare the sum of absolute
errors over direct draws from $S$ with the sum of
absolute centered class totals. Also check that drawing
uniformly among occupied classes gives a different
average for at least one modulus.

For $1\le s$ through the last delay and each class modulo
$1,3,5,15$, use the first $2^s$ positive members. Check
the frequencies of each count, the sum of the first
signs at that count, and the second moment $1/s$ of
$L_s$ on the complete block.

These tests give no asymptotic estimate or check of
the infinite height.
