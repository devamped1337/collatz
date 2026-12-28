---
name: theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence
desc: |
  Exact checks for lifted counts, visit clocks, finer
  classes, cell words and the dyadic character sum.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_index|..]]

[[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/evidence/main.py
```
or add `--quick`. The repository tools and standard library
suffice. Both modes use Python integers and take a few seconds
or less.

For the [[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/_proof|lift calculation]] the full check uses
every low residue at lengths $1\le k\le10$ and every upper
integer from 6 through 14. The quick check stops at seven.
Compare the affine formula to direct iteration in both site
and count. Check the offset bound and the binomial histogram.
For each lift the first visit to five through date $k+40$
must be recoverable from the first entry into $[1,5]$ after
the prefix. An entry at three takes one further step.
Both modes also try two lifts of each additional four-bit
word through $k=7$, comparing adjusted merger at $k+4$
against the reference digit one.

For the [[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/records|cell calculation]] check that
splitting a ten-bit word into successive lengths $4,2,4$
gives all tuples for every fraction $j/8$, $0\le j<8$.
For the [[theory/models_computation/tao_power_rate/L15490_binary_lifts_and_visits_to_five/progressions|character estimate]] check
the exact dyadic Parseval sum at the character of conductor
16 taking $-1$ to one and 5 to $\mathrm i$. Take $1\le s\le5$,
all odd classes modulo $2^s$, and all lengths $2^e\le32$
with $s+e\ge4$. The quick check stops at length eight.
Polynomial arithmetic at roots of unity computes the squared
moduli without rounding.

No instance of the limiting claims can be checked by this
program. It tests finite steps of the arguments. It checks
neither the analytic prime hypotheses nor any positive
trajectory known to miss one forever.
