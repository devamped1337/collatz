---
name: theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/evidence
desc: |
  Compare each endpoint weight from forward paths and reverse
  strict arrivals. Check the finite walk decomposition and the
  product period for the two tests at the minimum.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/evidence

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|..]]

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/evidence/main.py
```
or add `--quick`. Both runs take a few seconds or less.

For $n=9$ and all $1\le x<2^{n+1}$ the forward calculation
chooses the earliest minimum by comparing $2^i(T^ix)^{16}$.
Independently enumerate all strict arrivals by reversing
from every possible minimum site and continuing forward
only through the first failure of the weak inequality.
Each minimum site is at most its start. The reverse search
keeps intermediate sites even if they exceed the starting
cutoff. The check compares the entire list of starts, cut
times, cut sites, endpoints and counts, and reconstructs
each start from its offset.

For $e^z=2/3,1,3/2$ compare every dyadic octave and every
endpoint subtotal by exact rational arithmetic. The forward
calculation uses $e^{zD_n(x)}/x$ directly. The reverse one
uses the strict row at $p(z)$, the exact $d_v(U)$ factor
and the remaining path. Agreement includes both the total
and maximum over endpoints.

Count all binary walks through length nine and check the
identity from splitting at the unique maximum. On one full
period of $3^5 2^4$ integers starting at $2^{16}$ compare
the fair strict arrival mass at length five restricted to
the weak forward test through four steps with the product
of the two walk probabilities. The quick run uses $n=5$
and lengths three and two for the product period.

The finite checks do not establish a limiting ratio, a
density, a time bound or convergence to one.
