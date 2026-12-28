---
name: theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/evidence
desc: |
  Compute upper bounds for the logarithms of least common
  multiples through 64 million. Check the cubic factors,
  two entropy estimates, and cycle inequalities.
tags: []
sources: []
created: 2026-12-26T09:48:07Z
updated: 2026-12-26T09:52:10Z
---

# theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/evidence

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|..]]

[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/evidence/main.py
```
Allow several seconds for the full run. Adding `--quick`
takes about a second and stops the sieve at $16\,000\,000$.
Only the full run covers the required range.

For the [height proof](../height.md) the program sieves odd
integers in blocks, merges prime powers, and accumulates
integer upper bounds in units of $10^{-16}$ through
$64\,000\,000$ in full mode. It checks the two maxima and
their locations, and compares the prime power jumps through
$1000$ with exact least common multiples.

Both modes use Arb balls at 160 bits through python-flint
for the remaining numerical estimates. They check the
prime-power tail, the roots and six real intervals for
the cubics, the circle and lower interval at every corner,
and the rounding and exponent costs. For the
[word estimate](../code.md) they check the distance tails,
block sizes, coefficient errors, intermediate distances,
and the two curvature and tangent bounds. For the
[cycle proof](../_proof.md) they check the phase inequalities,
the overlap of the rank and word ranges, and the two
contradictions at the cutoff with derivative bounds.

No nontrivial positive integer cycle is known for an
instance test. The program checks finite steps of the
proof. It does not establish the symbolic reductions,
verify the assumed prime estimate, or rerun the earlier
finite cycle exclusion.
