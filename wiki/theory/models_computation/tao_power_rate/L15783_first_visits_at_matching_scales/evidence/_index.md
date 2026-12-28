---
name: theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence
desc: |
  Test affine lifts at unequal dates, stopped clocks,
  suffix addition and exact first-visit ratios.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence

[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_index|..]]

[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. Allow about five seconds in full mode. All arithmetic
uses integers and exact fractions.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/main.py --quick
```

The checks cover finite identities in the
[[theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/_proof|proof]].
Use $n=11$ in full mode and $n=8$ for the quick check.

For each $1\le u\le2^n$ pair $u$ with each of
$u+4,3u,3u+1,9u-2$. Lift $u$ by $2^n$ and compare both
site changes with their predicted slopes at $n-2$.
Check that equality of both slopes and sites is preserved,
with examples of slope ties at equal and unequal sites.
Also keep the second count through $n$.

For all starts in that range, follow the shortcut path
through one with a failure bound of 1,000 steps. Later
terms cannot reduce the tilted minimum since their sites
are at least one. Compare the earliest minimum to the
first site minimizing its own suffix, after raising the
tilted values to the sixteenth power. For visits to
five before that minimum, test the clock to one by
adding the fixed four-step suffix.

With $N=n$ take the two lists of part (b) for $y=5$
and $z=85$. Neither target visits the other, although
both reach eight. Compute the first-visit products by
multiplying $3x/(3x+1)$ at each odd departure $x$.
For every ordered pair, compare the multiplier modulo
powers of $4/3$ to the prediction from the ratio of
starts and the clock difference. Group pairs by reduced
ratio and multiplier and require a unique difference
in each group.

| Observation | Quick | Full |
| --- | ---: | ---: |
| Equal slopes and equal sites | 156 | 1,592 |
| Equal slopes and distinct sites | 104 | 668 |
| Suffixes from five | 234 | 1,915 |
| Ordered product pairs | 954 | 62,100 |
| Distinct ratio and multiplier pairs | 696 | 44,279 |

These checks do not test the asymptotic rates, the
Subspace Theorem, the paper inputs or any unbounded orbit.
