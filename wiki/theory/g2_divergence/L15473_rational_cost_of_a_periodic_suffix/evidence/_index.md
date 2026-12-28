---
name: theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/evidence
desc: |
  Check all compatible cuts and periods at seven or ten bits.
  A second test distinguishes the height of the two-copy
  rational from the cost when only short periods are allowed.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/evidence

[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_index|..]]

[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/evidence/main.py
```

Both modes use exact integers, rational arithmetic, and the
repository tools. Both take a few seconds or less. The full run
uses $n=10$, and `--quick` uses $n=7$.

For all binary words of length $n$, [the program](main.py)
examines each cut and each period of its nonempty suffix.
It counts $\sum_{s=1}^n s2^s=(n-1)2^{n+1}+2$ cases because
a cut at $l$ with period $p$ allows exactly $2^{l+p}$ words.
Thus the two runs cover 18,434 and 1,538 cases respectively.

The program constructs the fixed point, prepends the first
$l$ bits by inverse steps, and checks the iterated formula (3)
in [the proof](../_proof.md). It runs the resulting fraction
forward, checking every parity, reduction of the denominator,
and return after one period. It also checks the upper bound
on $N$ in (5) and the lower bound when $B(l)>l$, computing
$2^{B(l)}$ as an integer. The program finds the true entry and
least period from repeated rational states, independently
finds the earliest cuts for every suffix period by comparing
bits, and checks (9) of [the recovery argument](../rates.md)
on its full applicable range.

For [the two-copy example](../rates.md) the program checks
the fixed point, height, and first possible cut at each
$1\le p\le a$ for $1\le a\le n$. None of these tests
establishes the asymptotic classification, the Subspace
Theorem, or a limiting rate.
