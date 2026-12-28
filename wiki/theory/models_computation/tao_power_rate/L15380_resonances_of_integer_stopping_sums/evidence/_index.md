---
name: theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence
desc: |
  Certify two phase and strip bounds, check the order of the record
  products and compare predicted and actual strict crossings.
created: 2026-12-26T10:16:07Z
updated: 2026-12-26T10:16:07Z
---

# theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence

[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_index|..]]

[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/main.py --quick
```

Both modes run all cases. Allow a few seconds with the repository
tools package and standard Python integer and rational arithmetic.

**Two disks.** For $x=2,3$ use $r=(x-1)/(x+1)$ and sum
$2r^i/i$ for odd $1\le i\le47$. The remaining series for $\ln x$
is positive and at most $2r^{49}/(49(1-r^2))$. These enclosures
give the bounds on $\theta=\log_2 3$ and $\mu=2\ln 2-\ln 3$
used in the
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof|integer pole proof]].
Use $\pi<22/7$ for the phase. In the table, $k$ is nearest to
$j\theta$, $b$ bounds $2\pi|j\theta-k|$, $R$ is the disk radius
and $d_*$ is the largest tested descent parameter $d=1-\gamma$.

| $j$ | $k$ | $b$ | $R$ | $d_*$ |
| --- | --- | --- | --- | --- |
| 53 | 84 | 0.019 | 0.009 | 0.17 |
| 306 | 485 | 0.00928 | 0.0018 | 0.19 |

In the shifted coordinate $z=p-2\pi i j/\ln 2$, the disk is
centered at $2\pi i(j\theta-k)/\mu$. Bound the second
derivative there by $2.3$ using $e^u\le1/(1-u)$ for
$0\le u<1$. Compare the constant and quadratic error with the
linear term by checking
$$
 (0.694 b/0.287)^2+1.15 R^2<0.287 R.
$$
For the strip, set $a=(1-d_*)/1.585-1/2$. The checker verifies
$a>0$ and $2a^2>0.694 d_* R$. The same comparison holds for
smaller positive $d$. Counting roots and transferring them to
poles of the unmarked series require the analytic argument.

**Word products.** Enumerate every composition of each integer
from 1 to 11 as a chronological gap word. Compare prefix heights
by integer powers. Appending a step to a surviving word must
give either survival or the first positive record. Check both
inverse products by adjoining a reversed first negative record
at either end and counting the decompositions. The words
$(1,2)$ and $(2,1)$ distinguish the two chronological orders.
For each word of total $L$ and each odd terminal residue modulo
16, solve the affine congruence for the start modulo $2^{L+4}$.
Forward iteration checks the gaps, final residue and offset.
This gives 16,376 refined cylinders.

**Integer crossings.** For each odd $1\le n<4096$ take
$\gamma=7/8$ and stop at the first $i\le32$ with
$2^{8L_i}>3^{8i}n$, or after 32 returns. Compare actual descent
using eighth powers. Up to the predicted crossing check that
actual descent is never earlier. At the crossing check the
product correction by bounding each earlier denominator using
the dyadic lower bound $2^{\lfloor7\lfloor\log_2 n\rfloor/8\rfloor}$
for $n^{7/8}$. The starts still at or above the threshold at
the predicted crossing are $1,9,97,107,2557$. The start 1 stays
there forever.

These finite cases do not establish convergence of the operator
series, the averaging error or the asymptotic rate criterion.
