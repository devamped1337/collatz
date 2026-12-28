---
name: theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence
desc: |
  Sum the clipped score on full parity periods and compare
  with the lattice formula. Test the negative threshold
  by exact exponentiation.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence

[[theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/_index|..]]

[[theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence/main.py
```
or add `--quick`. Both modes take about a second and
use integer arithmetic.

For every $1\le p\le16$ compute the surviving heights
on $0\le x<2^p$ by shortcut iteration. Compare the
sum with (3) in the proof at each threshold $b=j/3$ for
$0\le j\le3p+1$, multiplying both means by $3\cdot2^p$.
This includes lattice points, intervals between them,
and thresholds exceeding the support. Quick mode stops
at date 10.

For $X=512$ and all $1\le x\le X$, $1\le p\le N=43$,
test $D_p(-x)\ge-b$ with the moving threshold in the
statement by checking $X^2 3^{p+D_p(-x)}\ge4^p$.
Require examples with positive surviving height, where
the shift removes a positive payoff. Quick mode uses
$X=64$ and $N=28$. The checks give no control of the
limiting errors or the mean delay.
