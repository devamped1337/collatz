---
name: theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/evidence
desc: |
  Check inverse excursion widths and all block drops. Compare
  a finite odd level with the corresponding first-entry rows,
  and check suffix multipliers at the least sites.
tags: []
sources: []
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/evidence

[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_index|..]]

[[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less and use
integer and rational arithmetic.

For the inverse count in [[theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/_proof|Sections 1 and 3]]
take a full period of the shortcut parity code, starting at
$1,\ldots,2^H$ and reversing each length-$H$ path. There are
$1292$ paths with nonnegative inverse gains at $H=12$ and
$88$ at $H=8$ in quick mode. On each retained path, compare
$2^{d_i}$ exactly, check the width bound at all excursions,
and test the bound on the drop over every block by the length
inside its first excursion.

Use the odd orbit of $27$ through return $D=30$ and all odd
starts below $2^{14}$. In quick mode use $D=12$ and starts
below $2^{11}$. Check that the reference endpoint occurs
just once through $2D$ returns. Compare the set matching at
depth $D$ with the set entering the reference segment for the
first time at a site with the same odd date. On every match,
check the suffix condition at the least odd site through $D$
and compare the truncated product defining $A$ with
$2^{H_D(x)}S^D(27)/3^D$.

The full set has $80$ starts including $56$ units. The
minimum precedes the first entry on $9$ paths and follows
it on $19$. The quick counts are $16,11,0,3$. These checks
cover finite identities. They test neither escape nor the
limiting exponents.
