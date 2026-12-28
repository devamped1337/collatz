---
name: theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/evidence
desc: |
  Check the exact prefix lift on signed polynomial evaluations
  and the first-hit clock translations for floor carries, pure
  halvings and paths to the two disjoint visitor targets.
tags: []
sources: []
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/evidence

[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/_index|..]]

[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/evidence/main.py --quick
```

The full run took about one second locally. The quick run
took less than one second. Both use exact Python integers.

For $P(x)=a+cx^d$, take $1\le d\le4$, $a\in\{-3,0,1\}$,
$c\in\{-2,1,4\}$, $q=2^e$ or $3\cdot2^e$, $1\le e\le6$,
every $0\le r<q$ and $v\in\{-2,1,3\}$. Compute the shifted
coefficients by the binomial formula, extract the maximal even
binary exponent and test the [lift](../transfer.md) by iterating
from $P(r+qv)$ and $P(r)$ directly. The full run checks 54,432
lifts, including 18,300 with negative base evaluation at positive
depth. The quick run uses $e\le3$ and checks 6,048 lifts.

For $F=\{1,5,32\}$ and $1\le x\le512$, compare first hits
from $x$ and $3^d x+I$ for $1\le d\le4$ and every
$0\le I<3^d$. Among 61,440 pairs there are 2,726 meetings
in site and adjusted count by the earlier hit. For each such
pair the second site label and hit time agree with the first,
and the second odd count is smaller by $d$. Also check all
1,021 shifts by one or two initial halvings avoiding $F$
before reaching $x$. The quick run uses $x\le64$, $d\le2$
and finds 125 meetings in 768 pairs and 125 halving tests.
The first-hit search fails explicitly if any examined start
has no hit by 512 steps. The paths from 85, 32 and 5 check
the targets used in the [threshold argument](../patterns.md).

These checks cover exact identities and signs. They do not
test the distributional comparisons, the existence of a miss
or the infinite selection.
