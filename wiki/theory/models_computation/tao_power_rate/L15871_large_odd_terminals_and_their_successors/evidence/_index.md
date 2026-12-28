---
name: theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence
desc: |
  Test legal classes and both families of density increments.
  Compare complete blocks of odd starts with the predicted
  record words and final ternary classes.
tags: []
sources: []
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence

[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_index|..]]

[[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
using the repository tools and Python integers.

For [[theory/models_computation/tao_power_rate/L15871_large_odd_terminals_and_their_successors/_proof|the proof, Sections 1–2]]
enumerate nonnegative words of lengths $0\le k\le6$ and
dates $k\le n\le12$, or through four and eight in quick
mode. Check each legal class and all three lifts. On
every residue modulo $3^k$ sum the two densities directly
with factors $2^k$ and $2^n$ respectively. Compare their
means with the harmonic and reflected counts and, for
positive $k$, compare the increments with the signed
formula (8) one length earlier.

For Section 7 take $q=0,1,2$ and $0\le 2j\le8$, or
through four in quick mode. At each odd start in a full
block of length $2^{2j+2}3^q$ run the forward steps,
keeping the next odd record at distance exactly $2j+1$.
Check it against direct descent from twice the start.
Compare the joint counts by word, initial residue modulo
$3^q$, and final residue modulo $3^{q+j+1}$ with one
copy of each allowed word per initial ternary residue
and the affine update of that residue.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Reverse words | 43 | 13 |
| Residues for increments | 1092 | 120 |
| Nonempty successor cells | 299 | 52 |

These checks do not establish convergence of the
densities or any distributional limit.
