---
name: theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence
desc: |
  Compare the signed convolution with strict
  arrivals from exhaustive inverse histories.
  Use exact integer powers for the tilted test.
tags: []
sources: []
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence

[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_index|..]]

[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.


At each odd target $1\le z\le25$ and date $0\le t\le16$
enumerate all inverse histories, without pruning.
Quick mode uses $z\le11$ and $t\le10$. Select a history
if the site $y$ at every distance $v$ from the end,
$1\le v\le t$, has $y^{128}>2^v z^{128}$.
Sum reciprocal weights by ballot height. Compare
each cell $0\le h\le t$ with the binomial difference
and signed sum in
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_proof|the proof, equation (5)]].
For an inverse odd step test only the new strict
inequality. All arithmetic is integer or rational.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Histories | 4906 | 378 |
| Strict histories | 3455 | 277 |
| Rejected odd extensions of strict histories | 6 | 3 |
| Height and date cells across targets | 1989 | 396 |

At the head one these strict prefixes give the
actual minimum rows. At the other targets the
program tests the local identity for strict prefixes.
Indeed an even extension automatically respects the
strict test and an odd extension must pass the new
inequality. No head assumption is used for that
identity. These tests do not certify other heads,
bounds on infinite series, or an asymptotic estimate.
