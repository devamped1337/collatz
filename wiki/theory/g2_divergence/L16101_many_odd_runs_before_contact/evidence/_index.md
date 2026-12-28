---
name: theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence
desc: |
  Compare the encoded blocks with direct iteration,
  enumerate all paths from two finite starting ranges,
  and check the marked sites of the least sources.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence

[[theory/g2_divergence/L16101_many_odd_runs_before_contact/_index|..]]

[[theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16101_many_odd_runs_before_contact/evidence/main.py
```

The [program](main.py) uses the repository tools, exact
integers, and no external data. Allow a few seconds.
Pass `--quick` to keep only the first grid. The notation
comes from the [proof](../_proof.md).

| $h$ | $M$ | $X$ | $R$ | Short visits | Long visits | Words retained |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 16 | 32768 | 1 | 2283 | 2 | 5 |
| 6 | 18 | 131072 | 2 | 4595 | 106 | 17 |

The checker obtains the planted words from their affine
corrections and checks every lift by iteration. It follows
every start through $X$ to one, failing if this takes more
than 600 steps. The orbit then stays below the target
interval. The two visit columns count occurrences in
$[Y,2Y)$ with at most $R$ runs, split at date $M$.
The checker excludes all their residues, including those
from paths with fewer than $h$ odd departures. The minimum
odd counts on entry to the interval are three and six.
In particular the first grid is too small for the
large-height argument forcing $h$ odd departures.
The short-word residue test uses only words with at least
$h$ odd departures.

| $h$ | Selected targets | Least starts | Marked | Strict arrivals |
| --- | --- | --- | --- | --- |
| 4 | 55 | 51 | 2 | 40 |
| 6 | 17 | 17 | 0 | 17 |

The middle columns use the selection in Section 3.
The last column separately counts odd targets from
retained words meeting the strict inequalities of
Section 4. For every surviving target the program checks
the run restriction and that the whole prefix has the
same least start.

Across the entire target interval, allowing all residues,
the program finds 78 and 14 distinct least starts above
$X^{49/50}$ with arrival before $I$, descent at $I$, and
more than $R$ runs on every incoming path through $X$,
respectively. These are finite tests of the construction
and its conditions. Neither grid uses the asymptotic
choice of $h$ or $R$. The checks establish neither the
asymptotic counts nor the strict arrival estimate.
