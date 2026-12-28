---
name: theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence
desc: |
  Compare full odd periods to the exact multiplicities of
  individual words. Count admissible local pairs with and
  without a common divisor restriction.
tags: []
sources: []
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence

[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|..]]

[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/evidence/main.py --quick
```
Both runs take less than a second on a typical local run.

At each length $m$ from two through eleven, enumerate the
$3\cdot2^{m+1}$ odd starts in one period for the two extra
bits and the residue modulo three. Exact integer comparisons
select the words passing every prefix multiplier test.
There are $1,2,3,4,8,13,19,38,64,128$ of them by length.
The quick run stops at seven. In each mode the check recovers
each word six times with odd arrival, three times also with
odd half-difference, and once with all three factors prime to
six. It checks the final gap formula on those odd arrivals.

Also count pairs of residues for $p=5,7,11$ on rows
$(m,r)=(5,4),(7,5),(9,7)$. These include $v_5(D)=0,1,2$
respectively. On each row exactly $(p-1)(p-2)$ pairs have
nonzero distinct endpoints. Imposing the local part of $G=1$
leaves the count unchanged. These checks concern
[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_proof|Sections 2 and 3 of the proof]].
They do not test the approximation over partial periods,
the infinite product, or the order of the sieve error.
