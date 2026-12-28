---
name: theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/evidence
desc: |
  Check prefix choices and conditional pair laws on complete
  octaves. Recover two records from first entry. Compare
  integer walk counts with reflection at the diagonal.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/evidence

[[theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/_index|..]]

[[theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less with
integers and the repository evidence helpers.

For $t=\lceil L^{3/2}\rceil$, $b=t+k$, run every window in the
octave at $b$ through $s=b$. The columns after $k$ count all
neighbor changes, windows with any change, windows with differing
extremes and windows with exactly one change. Quick mode omits
the last row.

| $L$ | $t$ | $k$ | Changes | Any | Extremes | One |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 8 | 342 | 342 | 342 | 342 |
| 2 | 3 | 8 | 4109 | 2002 | 1643 | 429 |
| 3 | 6 | 6 | 15796 | 4096 | 4057 | 14 |
| 4 | 8 | 4 | 31194 | 4096 | 4096 | 0 |

For each low $t$-bit prefix use the representatives at the
first anchor with that prefix. Check persistence of their groups
for every suffix and compute the terminal counts and agreement
indicator of every neighboring pair and the extremes. Independently
restart each pair on $2^k$ consecutive lower sites with the
corresponding affine upper sites, and require identical histograms.
Check the outside fraction from the side sizes and the largest
outside class whenever there is exactly one change.

For starts through 2048 (quick 128), require arrival at one
within 256 steps. Minimize $2^j(T^jy)^{16}$ exactly. All later
visits after reaching one have larger tilted cost than at that
arrival. Check the minimum date, first visit to $\{5,7\}$ and
indicator of a visit to 13 against the path from first entry
into $D\cup\{5,7,13\}$ of [Section 4](../_proof.md). Require
examples of a miss, an immediate hit at entry and a delayed hit.

For each initial gap $2,4,6$, take two simple independent walks
from zero and that gap. Discard each pair at its first
equality. For every possible surviving
endpoint check the surviving count against the determinant of
the two free binomial kernels through step 12 (quick 6). Also
check that the sum of surviving gaps with multiplicities at step
$n$ equals the initial gap times $4^n$. Equal parities preclude
crossing without equality.

These checks test finite identities. The octaves are small,
and the simple walks test reflection separately. They do not
bound the integer transfer error or establish any limit.
