---
name: theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/evidence
desc: |
  Check signed lifts and the inverse suffix for every unit
  row at small depths. Exhibit both singleton orientations
  for the actual visit to five.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/evidence

[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|..]]

[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/evidence/main.py
```

Both modes take a few seconds or less. The program uses
integer arithmetic and the shared checking harness.

The full run takes $1\le k\le4$ and $h=6k$. It compares
the signed formula of the
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_proof|proof]]
with direct iteration of both positive lifts at $u=1,17$
for all $7380$ choices of $(k,s,t)$. It also checks
the separation inequality and intercept range. It builds
all $80$ unit suffixes and follows their paths for
$n=0,1,17$, testing both the endpoint and odd count.
The `--quick` run stops at $k=2$, with $90$ signed cases
and $8$ suffixes.

For the indicator of visiting $5$, both modes enumerate
every column at $(k,B)=(1,7)$ and the full mode also at
$(2,14)$. There are $7$ and $360$ distinct columns,
respectively. Each singleton and its complement must occur.
For a witness to each, the program checks the unit rows
again on the lifted binary inputs. The visit test stops
at $1$ or $5$ and fails if it reaches neither within the
loop. Starts $2$ and $3$ test the need to avoid defects
before transferring a mark through a counted merger.

These tests do not verify the limiting estimates, choose
the constants in the theorem, or test a component missing
one.
