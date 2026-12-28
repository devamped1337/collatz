---
name: theory/g0_cycles/L16044_high_cycles_by_bounded_changes/evidence
desc: |
  Exhaust the small valuations in the increment-two control.
  Replay three one-change cycles and balanced cycles with
  varying numbers of disjoint swaps and inverse depths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16044_high_cycles_by_bounded_changes/evidence

[[theory/g0_cycles/L16044_high_cycles_by_bounded_changes/_index|..]]

[[theory/g0_cycles/L16044_high_cycles_by_bounded_changes/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L16044_high_cycles_by_bounded_changes/evidence/main.py
```
or add `--quick`. The program uses integer arithmetic
and takes a few seconds or less in either mode.

**Required finite cover.** Both modes run Section 2 of
the [proof](../_proof.md). For each unresolved class retain
all reachable pairs of endpoint and odd count, merging
identical pairs. When a class succeeds at length $t$
credit its $2^{24-t}$ descendants at the final modulus.
The class $-1\bmod4096$ accounts for $2^{14}$ descendants
handled analytically. The check covers all other
$2^{24}-2^{14}$ anchor classes and requires no unresolved
class to remain. This is the only finite enumeration used
in the proof.

**Examples.** Both modes check a full simple lap when
only the odd image at $433$, $167$, or $233$ changes
by one, two, or three respectively. The minima are
$155,91,91$ and the shortcut periods $46,27,27$.

For the rounding construction both modes test $p/q=8/5$
at depth two and all $1\le r\le5$. Full mode adds
$65/41$ at depth three for all $1\le r\le41$, and
$485/306$ at depth four for $r=1,7,31,153,306$.
The program brackets a fixed point on the initial
progression by doubling and bisection and checks
equality directly. It verifies the resulting cycles,
the finite count bound, correction cap, support, partner
separation, and forward congruences from each pair.
At the odd successors of changed cycle inputs it matches
inverse shortcut paths and odd inverse paths with gaps
one through four through the stated depth.

These examples do not test arbitrarily high walks, the
logarithm estimate, asymptotic bounds, or inverse paths
at all roots and gaps. The quick run has 10 checks and
the full run has 56.
