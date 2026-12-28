---
name: theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence
desc: |
  Verify the period, the odd excursion, the affine formula,
  and the threshold inequalities.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence

[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_index|..]]

[[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/evidence/main.py
~~~

The power computation traverses complete periods for the
small inputs. The second test follows the odd map and two
shortcut steps, then compares with the affine prediction.

The limits require the [[theory/g2_divergence/L16219_contact_at_the_least_unresolved_unit/_proof|proof]].
