---
name: theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence
desc: |
  Enumerate finite words and starts. Check all internal cuts
  at two grid spacings, recover gaps, compare carries and
  endpoint progressions, and count reflected and frozen paths.
tags: []
sources: []
created: 2026-12-26T23:14:28Z
updated: 2026-12-26T23:14:28Z
---

# theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence

[[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_index|..]]

[[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence/main.py
```
or add `--quick`. Both modes took under one second.

For [[theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/_proof|Sections 1–3 of the proof]],
take all binary words of lengths $1\le n\le9$, reduced
to $n\le6$ in quick mode. Use integer arithmetic throughout.

* Cut each word at every internal date. For spacings three
  and five and every grid position, compare the direct
  list with that obtained by shifting the left index by
  the length of the right piece and joining the two lists.
  This includes both histories and all departure counts.
* For $p>0$ ones recover their positions from the integer
  numerator at the total gap length. At every proper gap
  split compute the trits $p+1,p+2$ both directly and
  from the two component trits and lower residues.
* For starts through $3\cdot2^n+5$ compare the multiplicities
  of (word, input trit, endpoint) under direct iteration
  with the predicted affine intervals and residue classes.

For Sections 6 and 7 count words staying under each integer
barrier $h$ for each endpoint $u=-n,-n+2,\ldots,n$ with
$\max(0,u)\le h\le n$. Compare with the two binomial terms
from reflection. At every date from zero through $n$, freeze
all maximum histories for this length. Compare the sum of
absolute multiplicity changes with twice the number of
words setting a later strict record.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Words | 1,022 | 126 |
| Grid splits | 57,376 | 4,128 |
| Trit carries | 6,168 | 402 |
| Starts over all lengths | 3,111 | 408 |
| Endpoint and barrier pairs | 289 | 105 |
| Freezing dates over all lengths | 54 | 27 |

Both runs passed. These checks concern finite identities.
They give no admissible grid spacing for the asymptotic
law, no error estimate, and no value for the escape density.
