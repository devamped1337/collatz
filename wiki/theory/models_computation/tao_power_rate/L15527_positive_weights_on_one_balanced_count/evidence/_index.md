---
name: theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence
desc: |
  Compare balanced windows to exact differences of the source
  expansion. Test the half-unit shift and sample the integrals
  of the first two positive kernels.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence

[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

For even $2\le n\le20$, put $k=n/2$, $D=(4/3)^k$. On each
interval
$$
 D/M<x\le BD,\qquad B\in\{1,3\},\quad M\in\{1,3,27,729\},
 \quad (B,M)\ne(1,1),
$$
the program sums the reciprocals with $J_n(x)=k$ by direct
iteration and by subtracting inside
[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_proof|proof (4)]].
The two cutoffs use integer comparisons and all sums use
rational arithmetic. There are 70 windows, or 35 through
$n=10$ in the quick run.

The expansion keeps only $q=J_j(y)\ge\max(0,j-k)$, since
otherwise $k-1-q>n-1-j$. Consequently it suffices to visit
$y\le B2^j3^{-\max(0,j-k)}+1/2$. For every active term
on octave $l$ the program checks $M3^q2^l>2^j$, the integer
form of (10) for $M=3^{v\sqrt n/2}$. A control removes
the half unit from the odd cutoff. At $n=6,B=1,M=3$ this
gives $1$ in place of the direct sum $3/2$.

For $\beta=1/2,2,16$ the program also integrates
$f'_\beta(t)K_j(t)$ for $j=0,1$ and compares with
$(1+a\beta)^{-j}$. These are test parameters. Completing
the square gives the numerical formula
$$
 K_0(t)=1-\sqrt{\pi/2}\,t e^{t^2/2}
                         \operatorname{erfc}(t/\sqrt2).
$$
For $K_1$ it uses the difference formula on the card.
The integration is in $s=\beta t$ on $[0,10]$ by Simpson's
rule with 1600 subintervals, or 400 in the quick run. The
tolerance $10^{-6}$ checks numerical agreement in floating
point. It gives no certified bound on the integral.

The finite windows do not test an asymptotic, the estimates
for large sources, or the existence of escape or extra cycles.
