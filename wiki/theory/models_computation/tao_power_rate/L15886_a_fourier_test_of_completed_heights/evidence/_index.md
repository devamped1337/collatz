---
name: theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence
desc: |
  Recover unsigned and signed height counts from trit
  sums at shorter odd clocks. Test the Gaussian moment
  cancellation at rational parameters and enumerate
  binary refinements of unit classes.
tags: []
sources: []
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence

[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_index|..]]

[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence/main.py
```
or add `--quick`. Both modes take about a second or less
on a typical laptop. The program uses Python integers and
fractions with the repository evidence tools.

## Finite renewal

Use the notation of [[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_index|L15886]].
Compute $Q_m$ directly with $U$. At each $1\le m\le M$
use every integer cutoff through $Y$ and every distinct
attained height $Q_m(x)\le Y$, counting ties. Compare the
total count and the sum of $(-1)^{x+1}$ through each cutoff
$y$ to the finite version of
[[theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/_proof|the renewal in (8)]].

For $1\le j\le m$, $h\ge j$, sum $\chi(x)$ through
$Q_{m-j}(x)\le y3^j/2^h$. At $j=m$ add the unsigned count
at the same threshold, the remainder from stopping the
iteration at $H_0$. Multiply the result by $3^{-j}$ and by
$$
 \binom{h-1}{j-1}
 \quad\text{or}\quad
 \binom{h-1}{j-1}-2[h>j]\binom{h-2}{j-1}
$$
for the unsigned or signed count, omitting the shifted
term at $h=j$. These coefficients follow by multiplying
(8) by $y$ and using $p_j(h)$ or $p_j(h)-p_j(h-1)$.
There are no contributions below threshold one. Since
$Q_{m-j}(x)\ge x$, starts through $Y(3/2)^M$ suffice for
every sum.

For (9) substitute the Gaussian second and fourth moments
at $A=-1/2,-2/5,-3/7$ and $w=0,1$. These are rational
tests of the cancellation, with the general identity
proved in §3.

## Refinements

For $1\le h\le s\le S$, $0\le\ell\le E$ and every
unit class modulo $2^h3^\ell$, enumerate all $2^s$
refinements. Check the initial count, the change of
site and count on adding $2^{h+s}3^\ell$, and (4)
with $Q_{h+s+2}$ on the left and $Q_{h+s+2-J_{h+s}}$
on the right. Check the binomial frequencies, the sum
of the first signs **after** the prefix at each count,
and the exact second moment of the count factor.

| Range | Full | Quick |
| --- | ---: | ---: |
| $M$ | 6 | 3 |
| $Y$ | 64 | 16 |
| Pairs of clock and cutoff | 566 | 77 |
| $S$ | 6 | 4 |
| $E$ | 2 | 1 |
| Classes across all parameter choices | 1080 | 78 |

These checks give no estimate for escape, the asymptotic
Fourier error, or the prime comparison.
