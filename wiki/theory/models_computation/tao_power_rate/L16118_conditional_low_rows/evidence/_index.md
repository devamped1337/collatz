---
name: theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence
desc: |
  Check first downward crossings, exact low-row counts,
  transport of lifts, and the error in the edge count.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence

[[theory/models_computation/tao_power_rate/L16118_conditional_low_rows/_index|..]]

[[theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence/main.py
```
or append `--quick`. Both modes use exact Python integers
and the shared evidence tools. Allow a few seconds.

For [L16118](../_index.md), the crossing test takes every
$x$ in the octave of index $b$, tags $a=4,5,6$, and
$|c|\le2^{2a-8}$. Stop by date $b$ at the first centered
count at most two, using $Q=1$ for this arithmetic test
only. Check the earliest possible crossing date, the
count, and the offset range $-1\le w_t<4$ from the
geometric bound in [Section 4](../_proof.md). Check
there are at most five sites for each $x,t$.

For $0\le h\le h_*$ enumerate all $0<j<4\cdot2^h$.
Compare forward counts for tags one through three with
the residue polynomials computed from every tuple of
least positive gap residues. Check the binomial lower
bound and the number of tuples per residue.

Take $B=256$, $m=128$, $n=192$, and $2^{D+2}$ consecutive
parents starting at $2^B+\lfloor 2^n\sqrt2\rfloor$.
On surviving edges through $n$, enumerate all grids
through depth $D$ with $r=0$. Test the lift at odd date
$m$ on each point of either parent color, and the even
offset rule at consecutive depths. On grids with exactly
those colors at depth at least three, test the error
in (4) against twice the number of low points with two
or more initial odd departures in three steps.

| Coverage | Full | Quick |
| --- | ---: | ---: |
| $b,h_*,D$ | 10, 12, 6 | 7, 8, 5 |
| Crossings | 1695 | 66 |
| Distinct crossing sites summed over starts and dates | 793 | 50 |
| Inverse counts | 1352 | 936 |
| Retained parents | 113 | 58 |
| Two-color incidence tests | 30 | 14 |
| Lift comparisons | 8710 | 2524 |

These checks test finite identities. The first test uses
small parameters outside the asymptotic estimates.
The conditional probabilities, uniformity, and limiting
claims rely on the proof.
