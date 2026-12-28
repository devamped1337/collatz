---
name: theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence
desc: |
  Factor finite truncations, check the valuation of the even
  factor, and test the weighted discriminant inequality.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence

[[theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/_index|..]]

[[theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence/main.py --quick
~~~

Allow a few seconds per mode. The [checker](main.py) uses
Python integers and fractions, python-flint for integer
factorization and resultants, and the repository harness.
The full grid takes odd starts through 255 and degrees through
12 up to the first repeated site, giving 1477 truncations.
The quick grid takes odd starts through 31 and degrees through
six, giving 88. Both modes include the split cubic at 213.

The checks compare direct evaluation at $2/3$ with the
terminal state identity, recover the polynomial from its
factors, and check uniqueness and valuation for the even
factor. They test squarefreeness at odd degrees, multiplicativity
of $\exp\mu$, and the scaled discriminant bound on irreducible
factors. They check no infinite escape and do not verify the
analytic inequalities or asymptotics.
