---
name: theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence
desc: |
  Compare exact ranks by eliminating from the last
  column. Test the recurrence on singular windows.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence

[[theory/g2_divergence/L16228_doubling_the_stopped_column_order/_index|..]]

[[theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence/main.py
~~~

Allow half a minute and 200 MiB. The program joins two
lists of residues exactly, using Python integers. It covers
all orders through $n+m=40$, recovering the sample of
[issue 62](https://github.com/plasma-ai/collatz/issues/62)
under the two cutoffs and computing the omitted order.
It checks the recurrence after trimming for $0\le d\le3$
on all words of length $4d+3$. The short run with
`--quick` covers the recurrence and the orders through 20.

## Longer diagonals

Run the [[theory/models_computation/L16223_two_block_heights_through_depth_86/evidence/_index|height verifier]]
for the comparisons through $n+m=86$. It computes the
small ranks from the first column forward and uses
thirteen explicit additional rows on longer diagonals.
Its short run checks the comparisons through $n+m=69$.
The witnesses are only used to show that a rank is
attained, so no completeness of their selection is needed.

The limits require the [[theory/g2_divergence/L16228_doubling_the_stopped_column_order/_proof|proof]].
