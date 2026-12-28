---
name: theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence
desc: |
  Compare first visits with the signed convolution, including
  the least-return correction. Match forward binary crossings
  with inverse counts at central and displaced odd counts.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence

[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/_index|..]]

[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and take a
few seconds or less.

For (9) in the
[[theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/_proof|proof of L15860]]
use all $1\le y\le31$, $0\le p\le10$, $0\le j\le p$
(quick mode $y\le11$, $p\le7$). Enumerate starts through
$31\cdot2^{10}$ (quick mode $11\cdot2^7$). This suffices
since $T^p x\ge x/2^p$. Stop each path on a repeated site,
keeping counts of first visits and sums of the starting
mask $\chi$. Multiply (9) by $y2^p$. Each signed source at
date $r$ with $i$ odd departures has coefficient
$3^i\binom{p-1-r}{j-1-i}$. Find the least return by walking
from $y$ itself, then check the row with the single correction
$3^K\binom{p-P}{j-K}$ when $P\le p$.

At each even date $2\le p\le14$ (quick mode $p\le10$) take
$0\le p/2-j\le\sqrt{p/2}$. From every start through $2^p$
compute the first power of two at or above $Z_p(x)$ and
compare it with $Z_{p+1}(x)$. Group crossings with $m\ge1$ by site,
count, and $m$. Compare the full and first-visit counts with
inverse paths at every odd site satisfying
$y\le3^j/2^m<y+1/3$. At $(p,j)=(10,4)$ the four visits to
one have just one first visit, while all four visits to five
are first visits.

Full mode makes 2,062 checks and quick mode 408. They test
finite identities. They do not check eventual existence of
the selections, the joint error estimate, or the limits. No
escaping component is assumed available for testing.
