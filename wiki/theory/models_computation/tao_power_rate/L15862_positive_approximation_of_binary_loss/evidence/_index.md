---
name: theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence
desc: |
  Enumerate strict arrivals by forward iteration, recover
  the count rows from geometric gap differences, and test
  the positive expansion at exact threshold endpoints.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence

[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|..]]

[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/evidence/main.py
```
or add `--quick`. Allow a few seconds with the repository
harness. Arithmetic is integral and rational throughout.

Test (10) and the summands in (13) of
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_proof|the proof of L15862]].
For each positive odd $z\le13$ and $0\le h\le10$, take
all starts $x\le2^h z$. This includes every start reaching
$z$ at date $h$. Keep such arrivals when every earlier
site $v$ at date $t$ satisfies $v^{128}>2^{h-t}z^{128}$.
This is strict arrival at a finite target. Only for a head
does it also identify the first global minimum. One is a
head, and the check makes no head assumption on other roots.

Separately enumerate odd inverse steps from $z$ with
all possible positive gaps through the duration bound.
Check strictness at the odd sites alone. Weight words
by $3^k2^{-u}$ for $k$ gaps of total $u$. Subtract the
preceding row with one independent geometric gap, then
convolve the resulting signed array with the binomial
rows as in (10). Compare with the weighted forward count
at every $0\le j\le h$, including the empty cells.

For $r=0,1,4$, sum the individual crossings of all these
starts at date $h+r$ by direct height increments. Compare
with the reconstructed row times the crossings from $z$
at date $r$, multiplying the phase parameter $2^s$ by
$3^j$ for count $j$. Use multipliers $1,3/2,9/8$ and both
endpoints $z/3^j,(z+1/3)/3^j$ for every occupied count.
These are exact endpoint tests at $r=0$.

Full mode makes 2184 checks and quick mode 619, the
latter at $z\le7$ and $h\le6$. These tests do not check
the limiting estimates, time averages, or the behavior
of an escaping integer. No such integer is known.
