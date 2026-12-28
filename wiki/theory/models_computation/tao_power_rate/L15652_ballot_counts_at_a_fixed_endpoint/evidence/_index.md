---
name: theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence
desc: |
  Compare forward and reversed strip counts. Check the
  first-visit product on the cycle of one and the number
  of odd records on abstract cyclic words.
tags: []
sources: []
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence

[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|..]]

[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence/main.py
```
or add `--quick`. Both runs take about a second or less.
All comparisons use integers or exact rationals.

For the stopped walk in [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|the proof of L15652]]
use $2^{B-L}=2,3,5,7$. Compare a forward count of surviving
first crossings with full enumeration testing each earlier
size in reverse, including ties at the cutoff. Use all
dates through 15, or through 9 in quick mode. For every
start through 1024, or 64 in quick mode, follow the shortcut
to the first eight visits to each of one and two. Check
the first-visit and lap product identities, stopping with
failure if the next visit is missing within 500 dates.
Finally count records by reverse heights on every sign word
with positive total of length one through 12, or through
7 in quick mode. Compare with the net increase per period.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Nonempty stopping cells | 15 | 13 |
| Stopped prefixes | 32 | 24 |
| Marked visits | 16384 | 1024 |
| Positive-total words | 3458 | 113 |

The words need not come from integer cycles. These checks
do not test the error bounds or the limit measures.
