---
name: theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence
desc: |
  On complete periods check mean squared trit bias. Decode
  the two starting residues from a final reduced intercept.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence

[[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_index|..]]

[[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence/main.py
```
or add `--quick`. Allow a few seconds. The arithmetic uses
exact integers and fractions and the shared checking tools.

For [[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_index|L16045]]
take lengths through 10, or 7 in quick mode. For starting
pairs with $(d,I)$ equal to $(0,1),(1,-1),(3,17),(4,-80)$,
enumerate all low words and group the next trit by the
conditioning data for each extra credit from zero through
two. Check nonincrease of the mean square on this range.

At each positive length $l$ take every $0<z<2^l$ as lower
site, gap $2l$, and intercept $-31,0,19$. The final gap
is at least $l$. Compare both residues decoded by (7)
with the actual inputs. The formula works on signed sites
as well. Neither test certifies decay rates, the asymptotic
laws, nor any label hypothesis.
