---
name: theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence
desc: |
  Compare exact lifted jumps with inverse counts and
  recover normalized first arrivals from the signed
  source. Test the first site retained by the table.
tags: []
sources: []
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence

[[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
fractions with the shared evidence tools. Allow a few
seconds per run.

For [[theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/_index|L15857 (2)]] form the even
minus odd counts directly at each lifted value. Compare
them with the two inverse counts for $1\le k\le8$ and
all positive odd $y\le25$. Quick mode uses $k\le4$ and
$y\le13$. The case $k=1,y=4$ checks that an even target
can fail the identity.

At $\{1,2\}$, $\{5,8,11\}$, and $\{3,9,17\}$ count
first visits forward and form the source with shifted
coefficients $-1,-1/3$. Recover each normalized count
and its first difference by binomial convolution, testing
against backward enumeration with earlier visits forbidden.
Use all dates through ten and all feasible count indices,
through six in quick mode. The forward bounds come from
$U^k x\ge(3/2)^k x$ and $T^h x\ge2^{-h}x$.

Check both directions of exclusion and the distance
boundary on small paths. Build the selection at all even
$2\le H\le50$. The first nonempty list is $\{155\}$
at $H=50$. In full mode also compare that atom directly
to the two first-visit counts. It has 743 even and
680 odd starts. These tests concern finite identities.
They give no estimate of the limiting means.
