---
name: theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence
desc: |
  Check the reciprocal increment, the correction modulo
  three, the binomial convolution, and the reverse gap
  count on finite grids. At time 39 a separate rational
  bound places the full loss below one eighth.
tags: []
sources: []
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence

[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|..]]

[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence/main.py
```
or add `--quick`. The full check takes a few seconds and
the quick one less than a second. Both use Python integers
and rational numbers with the repository evidence tools.

## Finite rows

Use the positive shortcut and notation of
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_index|L15646]].
For each $0\le n\le N$ and odd $1\le y\le Y$, enumerate
all paths from starts $1\le x\le2^nY$ that land there.
This is exhaustive since $T^n x\ge x/2^n$. Earlier visits
are allowed. Multiply the corrections $3u/(3u+1)$ at odd
departures to compute the loss directly. Test the loss
identity per occupied count and site, and the correction
modulo three on every count and site at positive times.
Using the masked forward sums, reconstruct all rows by
the binomial convolution. Independently enumerate every
subset of $1,\ldots,n$ as the partial sums of gaps in
inverse order. The unused time counts initial halvings.
Check the resulting residue count against the forward
rows. These are the finite identities in
[[theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/_proof|the proof, (7), (8), the gap calculation for (12), and (13)]].

| Scope | Full | Quick |
| --- | ---: | ---: |
| Last time $N$ | 10 | 7 |
| Last odd site $Y$ | 63 | 21 |
| Entries including zero counts | 2112 | 396 |
| Paths counted with multiplicity across times | 2043 | 282 |

## The lower bound can fail at a finite time

Full mode also checks $D'_{39}<1/8<c$, where
$\ln(4/3)>1/4$ by integrating $1/t$ on $[1,4/3]$.
Write $K_n(y)$ for the sum of $3^{J_n(x)}$ over all
starts with $T^n x=y$, allowing even $y$. For time 16
use all $2^{16}$ representatives of the parity words.
A word with $j$ odd steps supplies one start at each
positive $y$ in its endpoint class modulo $3^j$.
Indeed adding $2^{16}$ to the start adds $3^j$ at the
endpoint. Conversely, inverting the word keeps every
inverse integral on that class, reducing the modulus
by a factor of three at each odd inverse. Every integral
inverse from a positive site is positive. This checks
also the class at $j=0$. Sum by class at time 16, then use
$$
 K_{n+1}(y)=K_n(2y)+3[y\equiv2\bmod3]K_n((2y-1)/3)
$$
with the last term omitted unless integral. The program
bounds
$$
 \frac{114262}{10^6}<
 \sum_{\substack{y\le1280\\y\ {\rm odd}}}
       \frac{K_{39}(y)}{2^{39}y(3y+1)}
                  <\frac{114263}{10^6}.
$$
For $v\ge1$,
$$
 \sum_{y\le v}\frac{K_n(y)}{2^n y}
     =\sum_{T^n x\le v}\frac1{Z_n(x)}
     \le\sum_{x\le2^n v}\frac1x\le1+n\ln2+\ln v.
$$
Since $1/(3y+1)<1/(3y)$, the remaining loss beyond $Y$
is at most the integral from $Y$ to infinity of
$(1+n\ln2+\ln v)/(3v^2)$. This equals
$(2+n\ln2+\ln Y)/(3Y)$. At $n=39$, $Y=1280$ the numerator
is below $38$, using $1280<2^{11}$ and $\ln2<7/10$.
The latter follows by summing through degree three in
the exponential series at $7/10$. The program checks
that adding $38/(3Y)$ leaves the partial sum below $1/8$.

The finite tests give no bound on the infinite sum over
times in (3) of the card, no test on an escaping orbit,
and no check of the limiting assertions.
