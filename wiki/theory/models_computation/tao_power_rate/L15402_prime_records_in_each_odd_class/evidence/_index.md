---
name: theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence
desc: |
  Enumerate the cell words and reconstruct the lifted
  value from a cut. Check both adjacent pairs by direct
  iteration and by descent to smaller starts.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|..]]

[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/evidence/main.py
```
or add `--quick` for the smaller ranges. Both runs took
under a second locally. All tests use integer arithmetic.

The [comparison proof](../_proof.md) uses a triangular
permutation at fixed fractional part. The full run checks
the four fractions $0,1/4,1/2,3/4$ on every 14-bit word
with successive lengths $2,4,2,4,2$. The quick run keeps
the first three lengths and uses eight bits. At each cut
$t=0,\ldots,32$ the lifted value after $t+3$ odd departures
is reconstructed from the shortcut site and count, for all
starts through $2048$ or $128$ in the quick run.

For a visitor to one at date $t$ put $s=t-2J_t$. Each
further lap adds two steps and one odd departure. Two
visitors agree eventually at a common date in site and
count exactly when their $s$ values agree. Equality lets
the earlier visitor fill the time difference with laps.
Conversely, from agreement they can reach one together.
The program computes $s$ by induction on the start,
requiring a smaller iterate within 512 steps for each
start from two through $131073$ or $2049$ in the quick
run. It tests the decision by comparing both records at
date 256 on the first $2048$ adjacent pairs or $128$ in
the quick run. Every path in that direct comparison is
checked to be on the cycle by then.

For centers $X<x\le2X$ count failures of eventual agreement
with $x+1$ and $x-1$ separately. The prime table uses the
sieve of Eratosthenes. The quick run checks the first two rows.

| $\log_2 X$ | Odd | Right | Left | Prime | Right | Left |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 128 | 102 | 60 | 43 | 35 | 21 |
| 10 | 512 | 389 | 234 | 137 | 110 | 63 |
| 12 | 2048 | 1462 | 877 | 464 | 330 | 200 |
| 14 | 8192 | 5678 | 3417 | 1612 | 1117 | 668 |
| 16 | 32768 | 21972 | 13171 | 5709 | 3828 | 2280 |

The [length argument](../neighboring_lengths.md) also
uses $10^{20}<2^{19}3^{30}$, checked directly in both runs.
No asymptotic estimate or statement about untested orbits
follows from these finite counts.
