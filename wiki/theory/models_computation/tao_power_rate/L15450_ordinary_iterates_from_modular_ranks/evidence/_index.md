---
name: theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence
desc: |
  Check low weights, rank residues, site recovery, changes
  of the selected sets and an odd label at the excluded
  residue threshold.
tags: []
sources: []
created: 2026-12-26T08:15:10Z
updated: 2026-12-26T08:21:23Z
---

# theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence

[[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_index|..]]

[[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence/main.py
```
or add `--quick`. Full mode takes about three seconds and
quick mode about one second.

At $q=2^{52}-1$ calculate $BW_q(d)$ on $(X/2,X]$ by
the exact path formula with rational arithmetic and final
clipping. Require a known continuation within 256 steps of
each input. Sort once by weight, then by label. For integers
$k\ge0$, $s\ge1$, $k+s$ up to the specified depth, count
triples $(d,k,s)$ passing the strict tests in [[theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/_index|L15450]]
at $t=1,9,17$. Check the forced divisibility at every pass.
Separately, in each binary class check (1) for each of the
first $\lfloor X/(2^{k+s}v)\rfloor$ labels in the common
order.

Full mode uses $X=8192$ and depth eight. The three totals
are $541,2989,4942$ with 840 rank checks. Quick mode uses
$X=4096$ and depth six. The totals are $218,1182,1926$
with 344 rank checks. Both modes take $K=2$, $s=4$ to
recover all sites through date two at starts $1,2,3,4$.
The numbers of complete replacements are $1,1,2,0$.
A separate check at $k=0$, $s=1$ finds that the odd label
$5461$ passes the $t=18$ test and fails the $t=17$ test.

Both modes check the rational bound $r<141/250$ in the
Fourier argument by squaring, the strict upper bound one
for the sum of the squared run bounds, and the negative
slope $-1/16$ at index 16 forced by a constant ratio.

The computations sample small precisions. They do not
verify the asymptotic range, the density calculation or
any growth assumption on an infinite path.
