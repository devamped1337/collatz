---
name: theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence
desc: |
  Compare direct crossings with inverse counts.
  Check the parents of each endpoint at three
  exact phase multipliers.
tags: []
sources: []
created: 2026-12-26T23:07:29Z
updated: 2026-12-26T23:07:29Z
---

# theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence

[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|..]]

[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence/main.py
```
or add `--quick`. Both modes take about a second or less.

At every $0\le n\le13$ (quick mode $n\le7$), compute the
two heights of each start $1\le x\le2^n$ by direct
iteration. Find the first power of two at or above the
earlier height and count its reciprocal only if strictly
below the next height. Compare the sum times $2^n$ with
the integer in (3) of [[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]] scaled the
same way. The latter uses inverse branches distinguished
by their number of odd steps. In particular the test
includes the all-even word.

For $1\le y\le48$ (quick mode $y\le12$) compare all
parents of $y$ at date $n+1$ with the two terms at $y$
in the phase recurrence, retaining the input trit. Use
phase multipliers $2^s=1,3/2,7/4$. The shifted multiplier
is $3\cdot2^s$, so all comparisons are rational.

Full mode makes 2,030 comparisons and quick mode 296.
They test the exact identities. They do not assess escape
or the approach to the limiting loss.
