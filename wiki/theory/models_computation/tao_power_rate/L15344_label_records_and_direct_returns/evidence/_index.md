---
name: theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence
desc: |
  Integer inequalities for the direct return count and the
  common winner count. Finite profiles with three final fours
  and with eight all-odd switches.
tags: []
sources: []
created: 2026-12-26T03:18:01Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence

[[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_index|..]]

[[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/evidence/main.py
```
The full check takes a few seconds or less using Python integers
and fractions and the repository environment. The quick option
omits the two inverse profiles. There are 75 checks in full
and 47 in quick mode.

The 66 integers in `assets/thresholds.txt` encode the first
66 thresholds of Section 3 of the [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_proof|proof]] in hundredths.
They constitute a finite witness. The checker validates the
order, the join to the scaling rule and all 9,894 comparisons
on 150 ordinary blocks. It checks two terminal blocks, the
initial deficits in both domains and the two exceptional
prices at a start with two fours. The proof gives the
induction in the rank and the switch size. The ten entries
of Section 6 have their own 196 inequalities. No optimality
of either table is assumed.

The inverse examples came from searches for terminal exceptions
and for failure under the change of source domain. Each uses
the actual trits of the given target. The two lists of winners
and durations are recomputed by comparing inverse offsets
and checking every winning path forwards. A shortest path
takes at most $4d$ shortcuts, so its last gap is at most
$3d+1$. For cost, a last gap $g$ gives offset
$2^{-g}(1+3M)$ with $M\le(3/2)^{d-1}-1$ at the parent.
For $g>d+4$ this is below $1/16$, beaten by a gap at most
four. Integrality and the unit condition are settled by
$d+1$ trits since each step consumes one.

The examples give the three final fours at $187$, and
depths $3,4,5,6,7,8,9,11$ switching at $105486011$ with
all odd sources. Even the record bound fails there. Eight
ones take $6090751$ to the shortest depth-eleven winner
$156099311$, so the shortest durations at depths twelve
through nineteen increase by one each time. With the
all-odd maxima, depths nineteen and two are consecutive
strict records and their excess is seven. The finite tests
do not justify any inference about an infinite orbit without
the arguments of the proof.
