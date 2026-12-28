---
name: theory/g0_cycles/L16089_pair_spread_of_integer_cycles/evidence
desc: |
  Compute the return carries from actual shortcut steps.
  Enumerate the possible signed jumps, compare rank itineraries,
  and check the bounds in each period range.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16089_pair_spread_of_integer_cycles/evidence

[[theory/g0_cycles/L16089_pair_spread_of_integer_cycles/_index|..]]

[[theory/g0_cycles/L16089_pair_spread_of_integer_cycles/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16089_pair_spread_of_integer_cycles/evidence/main.py
```

or add `--quick`. Both modes use integer and rational arithmetic
with the repository evidence helpers. Allow a few seconds.

**Carries.** Check the pair rule (3) of the
[proof](../_proof.md) on starts 1 through 16. At each return
pattern of length $q=2,3,6$ pairs in Section 3, take starts
1 through $4^q$, retain the ones with the prescribed weights,
and recover the carry from the endpoint and initial value.
This tests the widths for $q=2,3$ and every entry of the
six-pair table on all 32 orientations of each pattern.

For each number of terms from one to four, form all sums of
six-pair carries, retaining the number of type $H$ summands.
Two terms give 810 different pairs of count and sum, with
the count determined by the sum. Four terms give 17,129
pairs. The range of sums has width less than $2\cdot3^9$,
and a difference of $3^9$ occurs only at counts four against
zero. The proof also gives modular arguments for the two
properties used at ties.

**First returns.** Check each integer $32\le N\le400$
and every $d$ in (4) coprime to $N$, using all integer spans
$1\le B\le N/32$. Take all base ranks in $I$ and all offsets
from zero through $B$. Read weights by addition modulo $N$
until the first return of the base. Check the words and that
every cut occurs. Returns after $2,3,6$ pairs from $k$ number
$7638,47805,3989$, respectively. Quick mode stops at $N=160$,
giving $208,1350,121$.

**Margins.** Compare powers of two and three for (4), use
a rational lower bound on $\ln2$ to test both finite height
and code estimates at their lower endpoints, and test the
large-range constants at $b=8191$. These include (12), the
size required to contradict (14), the seventh difference,
and the last code bound.

The computations check steps of the argument. They reach
no example of a nontrivial positive integer cycle. They do
not recheck the inputs L14485 and L14701(c), establish the
general recurrence argument, or replace the uniform estimates
of the proof.
