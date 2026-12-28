---
name: theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence
desc: |
  Compare the nested matching to the exact maximum at each
  deadline and charge full-octave matches to count ties.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence

[[theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/_index|..]]

[[theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/evidence/main.py
```
or add `--quick`. Both modes use integer arithmetic and
the shared checking tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16046_reversing_neighboring_records/_index|L16046]]
take every $0\le t\le b\le11$ (quick through 8). Lift
old partners, match the remainder, and compare the covered
off-diagonal count with the sum of minima over ordered
records in each prefix. The totals over these experiments
are 1212 and 108. Test each involution, the retained bits,
and reversal on a second common lift three dates later.

On full octaves keep only survivors at $2B$. The table gives
the exact numbers of points matchable at $B$. All longer
prefixes through $B$ give zero. Check throughout that twice
the number of survivors visiting a count tie between $t$
and $B$ bounds coverage.

| $B$ | $t=0$ | $t=1$ |
| --- | ---: | ---: |
| 4 | 32 | 0 |
| 5 | 126 | 0 |
| 6 | 606 | 0 |
| 7 | 3050 | 218 |

Quick mode uses the first two rows. These checks test
the matching and counting steps only. They give no
asymptotic rate or bound for other deadlines.
