---
name: theory/g0_cycles/L15486_collective_margin_from_return_durations/evidence
desc: |
  Recompute the two upper sums for the odd-site reciprocal
  integral. Compare small tables of least durations in both
  directions, and test the grouped endpoint estimates by
  direct summation.
created: 2026-12-26T08:37:50Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15486_collective_margin_from_return_durations/evidence

[[theory/g0_cycles/L15486_collective_margin_from_return_durations/_index|..]]

[[theory/g0_cycles/L15486_collective_margin_from_return_durations/evidence/main.py|main.py]]: ...

***

## How to run

Use the repository environment at its root.

```sh
nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L15486_collective_margin_from_return_durations/evidence/main.py
nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L15486_collective_margin_from_return_durations/evidence/main.py --quick
```

The full calculation takes about twenty seconds. Allow
a second for the small checks alone. The [program](main.py)
uses integers, rational arithmetic, and the repository's
evidence harness. It reads no external data.

## Scope

The full run implements the [proof](../_proof.md). From
each of the two floors it integrates the upper bound for
the odd-site count through $2^{360}$, rounding each term
up in units of $2^{-80}$. It adds the analytic tail
bound in those units and checks equality with the stated
integer. The seven tables with $B=2,4,\ldots,128$ in
powers of two use the caps through depth ten. The table
without caps through depth fourteen covers all
$2\cdot3^{14}$ units. Its extra cost limit $4i$ at
depth $i$ is justified in Section 2. The value 255
denotes an unavailable class.

For greater depths every cumulative row starts at zero
and extends constantly beyond its last entry. Multiplying
$G(t)$ in (7) by the integer numerator of $cVq$ and
taking a common denominator $6q\,2^{20+t}$ avoids any
rounding before the final floor plus one. Every logarithm
used to index a table or choose a depth is evaluated by
comparison with integer powers.

Both modes compare the forward minimum of each residue
with an enumeration of all last gaps backwards, at depths
four through seven for $B=2,8,128$ and for the unrestricted
table. They also check cumulative domination starting from
depth three. In the unrestricted comparison $B=2^{40}$ in
the cumulative recursion permits every needed minimum.
At $B=2$, depths 20 through 26, 35 comparisons check
the grouped charges against a direct sum of exact ceilings.
They include a case where the dyadic endpoint lowers the
count in a duration class of positive weight. Both modes
check the correction estimate, logarithm bound, depth
range, and final rational comparisons.

The quick run uses the stated integral totals only for
the final comparisons. Only the full run certifies those
totals. Neither run tests an instance of a nontrivial
cycle, establishes the tail estimate of L13496 (a), or
repeats a descent calculation.
