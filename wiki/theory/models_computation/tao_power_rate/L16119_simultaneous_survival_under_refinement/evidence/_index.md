---
name: theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/evidence
desc: |
  Check cross intercepts, restarted rows, length increments
  after agreement, and the first two moments on complete grids.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/evidence

[[theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/_index|..]]

[[theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/evidence/main.py|main.py]]: ...

***

Run from the repository root using
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/evidence/main.py
```
or append `--quick`. Allow a few seconds. Both modes use
exact integers and the shared evidence tools.

For [L16119](../_index.md) take $m=b$ and enumerate every
parent and child through depth $d$. For each $1\le h\le d$
reconstruct each child from its low $h$ bits and parent.
Check injectivity of the word numerator at fixed count on
the left children and the cross congruence for every pair
in the specified count range. Test all sixteen parity
quadruples in the move identity.

Test both length differences at odd dates $m+h,m+h+2$
on merged children and on live pairs using the same
two states as the parent. The latter always have the
parent orientation on these grids. The separate parent
$2734$ and child $10937$ at dates 11 and 13 reverse
the order. Check the two nonzero differences there at
odd dates 13 and 15.

Compute the window histogram along full binary rays.
Compare its first two moments to counts from the single
grids and each parent with all its finer edges.

| Coverage | Full | Quick |
| --- | ---: | ---: |
| $m$ | 8 | 5 |
| $d$ | 6 | 3 |
| Cross congruences | 25159 | 100 |
| Rays with $0,1,\ldots,d+1$ live levels | 0, 138, 1186, 2543, 3806, 4584, 2614, 1513 | 0, 23, 72, 83, 78 |

These checks concern finite identities in the
[proof](../_proof.md). They do not certify the stopped
martingale estimates or any asymptotic rate.
