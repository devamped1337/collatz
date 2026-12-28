---
name: theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence
desc: |
  Compare signed cuts with complete strict inverse rows and check
  conditional pair weights at prescribed multipliers.
created: 2026-12-26T09:39:16Z
updated: 2026-12-26T09:39:16Z
---

# theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence

[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_index|..]]

[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/main.py --quick
```

Allow a few seconds. Both modes use integer and rational arithmetic,
the standard library and the repository tools package.

**Cuts.** Take every integer $V/2\le v\le 2V$. Use the reflected
shortcut with odd update $(3x-1)/2$ and write $J_i^-$ for its
odd count. Through a finite horizon $L$, choose the first maximum
of $2^{15i}/3^{16J_i^-}$. For $v=9$ and $L=5$ this gives date
zero. Minimizing the actual state times $2^{i/16}$ gives date
five instead.

At the cut of date $t$ and state $y$, lift to the target
$z=3^L2^{15L+9}-y$. Check the ternary congruence, the parity and
integrality of every reverse step, both offset identities and
the strict height inequalities by sixteenth powers. Run the
positive path forward to compare its word, odd count and offset.
Check that the target and positive start together determine $v$.
For each pair of final odd count and reflected endpoint, select a
closed interval of width $V/16$ containing as many of its indices
as possible. Recover that count using the offset intervals with
slope $3^h/2^t$, where $h$ counts odds through the cut. Test the
bound $(y+8)/8$ for their widths.

Both modes use $V=64$ and $0\le L\le10$. For these boxes also
grow the entire positive strict inverse tree through depth $L$
at every target given by $1\le y\le2V$. Retain rows whose
reflected starts lie in range and whose remaining reflected path
does not beat the cut. Compare the complete set of dates, counts,
offsets, cut states and final marks with the forward enumeration.
Full mode adds the forward checks for
$(V,L)=(32,96),(128,43),(256,47),(512,53)$. The first of these
uses the global cut horizon $16(1+\log_2 V)$.

**Conditional pairs.** Put $V=2^n$. Take the global cut and
keep the indices with $t\le D$. Reconstruct the odd count and
reflected endpoint at $D$ from the cut and group by this pair.
For every $0\le c<BV/8$, use a signed test of visiting five
by date $5D$ from the lifted site. Multiply its value $\pm1$
by $(-1)^v$.

Check the square of the sum of absolute group sums against
the conditional second moment. Expand each group square over
ordered pairs, retaining the reciprocal group size. For pairs
at distance at most $V/8$, check the bound from the maximum
population in an interval of width $V/4$ per group. For the
others check the exact translation and its separation.

Both modes use $(n,D,B,b)=(5,5,1,1),(5,29,1,1)$. Full mode adds
$(5,97,1,1)$ and $(6,37,3,b)$ for $b=3,4,5$.

These are finite tests of steps in the
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof|concentration proof]].
They do not test the limiting short interval bound, independence
of the translated labels, or convergence in total variation.
