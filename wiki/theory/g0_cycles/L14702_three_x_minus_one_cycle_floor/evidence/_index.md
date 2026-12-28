---
name: theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence
desc: |
  A scan of every odd start below 2^30 under 3x - 1, the three
  known cycles, and the convergents of log2 3 with denominator
  below 33413 that the Legendre window admits.
tags: []
sources: []
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence

[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|..]]

[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence/main.py
~~~

The full run takes under two minutes. With `--quick` the scan
stops at $2^{24}$ and the run takes a few seconds; a quick run does
not establish clause (b). The scan uses numpy; everything else uses
Python integers and fractions and the repository checker. No external
data is needed. Logarithms are enclosed between two rationals by the
series of $2\operatorname{atanh}(1/3)$ and $2\operatorname{atanh}(1/5)$.

It checks:

* the three cycles through $1$, $5$ and $17$, with $(n,K)$ equal to
  $(1,1)$, $(3,2)$ and $(11,7)$: the inequalities of (a), the
  quadratic ceilings, and agreement of the odd successor with $U$;
* the certificate of clause (b): every odd start $3\le x<2^{30}$
  other than $5$ and $17$ has an odd iterate below $x$, and $5$ and
  $17$ return first. The scan follows $x\mapsto(3x-1)/2^v$ in 64-bit
  integers, in blocks of $2^{22}$ starts, and fails if a value could
  exceed $2^{62}$. Below $2^{16}$ the same is checked by iterating
  $U$ with Python integers;
* the certificate of clause (c): $33413$ is the least $K$ with
  $2K^2>\ln2\,(3\cdot2^{30}-1)$, and $50508/31867$ is the only
  convergent of $\alpha$ below $\alpha$ with denominator below $33413$
  within $1/(\ln2\,(3\cdot2^{30}-1))$ of $\alpha$;
* at the cell $(50508,31867)$, the number
  $Q=\lfloor\rho_-/D\rfloor$ of L15011 is $1054720842<2^{30}$.

The second and third items are the finite computations of the
[proof](../_proof.md). The first tests clause (a) on the known
cycles. The fourth is not used by the statement; it backs the remark
on the card that joining (b) with L15011 (a) excludes the case
$K=31867$.
