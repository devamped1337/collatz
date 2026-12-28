---
name: theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/evidence
desc: |
  Test both signs of the ternary exponent in the rounded
  expansion. Compare sibling counts, restart strides, and
  direct first agreement through the exact fair deadline.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/evidence

[[theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/_index|..]]

[[theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
Allow a few seconds. The quick run uses the smaller ranges below.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/evidence/main.py --quick
~~~

## Exact checks

* For $k=1,\ldots,256$ and $-3\le q\le3$ whenever $k3^q\ge1$,
  multiply by $3/4$ until the first value below one. Use the
  whole expansion through the previous value in (5) of the
  [proof](../_proof.md). Check the discrepancy bound, the
  endpoint, and the neighboring error of at least $1/7$.
  Quick mode uses $k\le32$.
* For $1\le k\le9$ and every binary prefix through length
  eight, compute both child gaps and the one-step drift
  of the absolute gap. Read each child on two lifts a full
  period apart. The changed site divided by the old lower
  slope gives the stride after freeing the parent integer.
  The smaller stride must be one or three, as in §7.
  Quick mode stops at length five.
* For integer scales $2\le X\le7$ use the largest $H$ with
  $4^H\le X^2 3^H$, exactly $\lfloor(\log_2 X)/\gamma\rfloor$.
  For $1\le k\le X$ on every residue modulo $2^H$, compare
  the first counted meeting through $H$ with equality of the
  terminal records after adding $2^H$ to both starts.
  Quick mode stops at $X=4$.

The full ranges give 1,756 rounded expansions, 4,599 prefix
tests, and 94,624 pairs at the deadline. Of the latter, 966
agree for the first time exactly at that date. At $X=2$ the
starts two and three first agree at date four. At date one
the starts one and four have the same site but different
counts. All computations use integers. They check finite
identities and conventions only. They do not verify the
Subspace Theorem or the limits on the [claim](../_index.md).
