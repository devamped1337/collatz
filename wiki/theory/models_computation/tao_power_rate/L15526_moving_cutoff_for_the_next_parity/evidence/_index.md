---
name: theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence
desc: |
  Exact finite checks of the next parity split and the pair
  polynomials. Numerical checks of the clock conversion and
  the product integral used for the moments.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence

[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|..]]

[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

The program compares the signed sums by direct iteration and
by the first parity split in
[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof|proof (10)]].
At each $1\le n\le10$ take all distinct integer cutoffs
$$
 M\in\{1,2,3,2^n,2^n-1,2^{\lfloor n/2\rfloor}+1\}.
$$
Every $0\le k\le n$ is tested in exact rational arithmetic,
374 rows in all. The quick run stops at $n=6$ with 146 rows.

For an artificial probability with masses in proportion
$2,3,5$ at $0,49/625,1$, the three nonzero square roots
of pair distances are $7/25,24/25,1$. The exact pair mean
is $326/625$. The program compares the moment polynomial
$L_h$ with direct evaluation on all ordered pairs, then
checks the interval from the partial sum and the remaining
coefficient mass. This uses rational arithmetic through
$h=20$ or $h=8$ in the quick run.

Two numerical checks use floating point. For odd fractions
$1/2,61/100,5/8,63/100$ the program compares the two formulas
for the slope in (6) and the unnormalized thresholds in (9).
It uses dates $30,101,300$, every count through
$\lfloor n/\theta\rfloor$, and $\ln X/\ln D$ equal to
$1/4,4/5,1$. The tolerance is $10^{-10}$.

For rates $b=1/4,1,8$ and $j=1,2,3,4$ the program estimates
$\Pr(bW_j<R|G|)$ by integrating the distribution function
of $W_j$ at $r|g|/b$ against the joint density of $R,|G|$.
It compares the result with $(1+b)^{-j}$ at tolerance
$5\cdot10^{-4}$. The midpoint rule on $[0,10]^2$ uses
400 intervals per axis, or 200 in the quick run, and
normalizes by the sampled mass.

These tolerances are numerical comparisons. The proof supplies
the identities. The checks establish no distributional limit
and use no example of an additional cycle or escaping start.
