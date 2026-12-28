---
name: theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/evidence
desc: |
  Check the parity split and reflection on full
  periods, the endpoint implication on initial
  intervals, and the finite deficit at date 90.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/evidence

[[theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/_index|..]]

[[theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15630_ballot_heights_and_cycle_phases/evidence/main.py
```
or add `--quick`. The full run takes about five seconds.
Quick mode takes about a second or less.


The program uses integers. For every start in a full
period from date 1 through 16, split the excess,
maximum, and site at half the date and compare them
with a direct iteration. Compare the full histogram
with reflection, including forbidden parities, and
the score sum with the period length. Quick mode
stops at 10.

For $1\le p\le52$ test all positive starts strictly
below $2^{\gamma(p+1)}$ using integer square roots.
Check that $D_p\le0$ gives a site in $\{1,2\}$ in
these examples. This includes zero excess after an
earlier barrier crossing. Quick mode stops at 32.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Starts in full periods | 131070 | 2046 |
| Starts in initial intervals | 15236 | 835 |
| Nonpositive excess | 10189 | 733 |
| Zero after crossing | 397 | 52 |

The full run also directly sums $K_{90}$ through
$\lfloor(4/3)^{45}\rfloor=419028$. There are 36260
survivors and the score is 418286. Giving zero its
score 91 yields a deficit of 652 against 419029.
This is a finite obstruction to a pointwise lower
comparison. The calculations test no limit or phase
equidistribution and sample no extra cycle or escape.
