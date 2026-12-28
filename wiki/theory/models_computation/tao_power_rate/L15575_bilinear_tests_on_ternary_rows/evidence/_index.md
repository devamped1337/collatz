---
name: theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence
desc: |
  Compare the duration counts against forward returns and test
  both signs of the increment in the convexity inequality.
created: 2026-12-26T19:31:47Z
updated: 2026-12-26T19:31:47Z
---

# theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence

[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_index|..]]

[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/main.py --quick
```

Both modes run six checks in under one CPU second here.
They use the repository's `tools` package and exact integer
and rational arithmetic. No external data are needed.

## Pairing

For each depth $1\le t\le5$ and residue $y\bmod 3^t$, sum
the incoming parent weights over gap lengths. Put $q=3^{t-1}$
and $P=2q$. Integrality of $(2^g y-1)/3$ and its residue
modulo $q$ depend only on $g\bmod P$. Thus the coefficient
of that parent for $1\le g\le P$ is $3\cdot2^{P-g}/(2^P-1)$,
including all larger gaps congruent to $g$. Check the total
over residues at every depth.

On the 41 odd sites through 81 check (9) of the
[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_proof|proof of L15575]]
at each depth. For all 63 increments within the boxes, test
the square identity and the convex tangent inequality for
$k=1,2,3$. Use cap one and also the smaller cap $1/8$ to
exercise clipping. The checks require both signs and zero.

## Durations

Enumerate lists for $1\le t\le5$ and total duration $d\le12$
by choosing the intermediate partial sums. Independently
advance every positive odd start below $2^{12}$ with the
discount $3x/(3x+1)$ on each step from $x$. In the box
$y\le3^{t-1}$ a contributing start is at most $2^d y/3^t$
for a current list and at most $2^j y/3^{t-1}$ for a previous
list of duration $j<d$. This covers all required starts.

Compare all 819 cells, including duration zero, both before
and after subtracting the free gap contribution. Require a
negative cell above site one with no current list. On nonzero
cells above one also check $w\ge1$. At each depth count the
cells with $w\le H$ for $H=1,2,4,8,16$. The elementary bound
is $H+\sum_{g\ge1}3H2^{-g}=4H$ by counting potential starts
for each extra gap.

At $N=5$ and $H(5)=8$ the sum in (4a) has nonzero cells
at $(y,d)=(1,9),(1,10),(5,8)$ and equals $-729/5120$.
Indeed $2<\log_2 5<5/2$ implies $1/8<b(5)<1/3$ and
$5<U_5<7$. The ratio bound forces $2^d\le8\cdot243$.
The test includes site one and uses no clipping or divisor.
Positivity on escape concerns the limit.

These tests do not verify the image estimate in part (c),
the limiting formulas or the existence or absence of escape.
