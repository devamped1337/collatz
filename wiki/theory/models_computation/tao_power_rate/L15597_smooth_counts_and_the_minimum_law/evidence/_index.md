---
name: theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence
desc: |
  Compare the signed offset calculation to direct iteration
  and check nontrivial minimum labels divisible by three.
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence

[[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_index|..]]

[[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/main.py|main.py]]: ...

***

Run from the repository root. Each mode uses Python and
the repository tools, takes about a second here and runs
31 checks in exact arithmetic.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/main.py --quick
~~~

**Truncation.** Use the notation of the
[[theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/_proof|proof]]. For $z=1,2,3,5,8,15,17$ generate the
strict parents through depth $m=11$ ($6$ in quick mode).
Evaluate $A_z$ through that depth at $w=0,1,2,4$. Separately
try all starts $z\le x\le2^m z$ by forward iteration. A
larger start cannot reach $z$ by time $m$. Check the form of
(4) that retains the final row,
$$
 \sum_{t=0}^m\sum_h \lambda^w\int d_z^{-1-w}\,dE_t(h)
   =(1-Q(w))\sum_{t<m}F_{z,t}(w)+F_{z,m}(w),
$$
where $F_{z,t}$ is the contribution to $F_z$ from date $t$.
The multiplier of the first sum on the right vanishes at
both zero and one. At zero the terminal row is exactly the
mass whose limit is $\gamma b_z$. Negative terms occur in
the signed rows.

**Minimum labels.** For $x\le4096$ ($128$ in quick mode)
and the integers within two of $2^i v$ for $0\le i\le5$,
$v=626331,1993215,3732423$, compute the first minimum by
comparing $2^t(T^t x)^{16}$. Stop when the time alone
excludes a new minimum, or at one. Check strictness of the
prefix and the minimum property at the label. For every
label divisible by three compare its sample exactly with
the sampled doubling copies and check (9). The three
displayed values of $v$ are such labels, assigned to
$704623,1,3542887$ respectively.

These examples do not check the boundary regularity
or the asymptotic rates.
