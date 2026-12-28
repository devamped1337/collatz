---
name: theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence
desc: |
  Exact enumeration checks the independence of two starts in
  their cells, the block sums that count the moves, and the
  lower bound for the intercept. Seeded runs for random shifts
  are printed and not checked. No limit is tested.
tags: []
sources: []
created: 2026-12-24T10:39:31Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence

[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|..]]

[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence/main.py
~~~

Allow three minutes. With `--quick` the run takes a few seconds. The
program uses Python integers and fractions for the checks and no
external data. It checks:

* for $x$ and $k$ uniform on dyadic ranges, that $x$ and $x+k$ are
  independent and uniform on their cells when the cells differ by
  $1,\ldots,2^p-1$, and that the other pairs of cells have total
  probability $2^{-p}$ (Section 2 of the [[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_proof|proof]]);
* for single shifts, that the mean square gap is the mean number of
  moves, and the bound (14) for the block sums (Section 3);
* along every word of a fixed length, the lower bound (17) for the
  normalized intercept (Section 4).

The last lines print seeded estimates for random shifts with $r$
binary digits. No check reads them. One run gave:

| $r$ | moves per step | mean gap at collapse (standard error) | $\sqrt{r/(\gamma\pi)}$ |
| --- | --- | --- | --- |
| 64 | 0.4995 | 9.55 (0.01) | 9.91 |
| 256 | 0.5003 | 19.67 (0.02) | 19.82 |
| 1024 | 0.5001 | 39.54 (0.04) | 39.63 |

Every trial counts the moves up to $\lfloor0.9\,r/\gamma\rfloor$
steps. If the paths coalesce sooner the count remains fixed. At
$r=64$ the runs gave 8.81 (0.13) further departures from a tie in
the first 4096 steps after collapse. This truncates the contribution
to $L(0,k)$ that the mean gap at collapse leaves out.

The digit estimate behind Section 1 and all limits are in the [[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_proof|proof]] and
its inputs only.
