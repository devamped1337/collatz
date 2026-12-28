---
name: theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/evidence
desc: |
  Verify the quadratic rate, the cost of omitted runs, the endpoint
  residue formula, and finite ordinary lifts of the test word.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/evidence

[[theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/_index|..]]

[[theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/evidence/main.py
```
or add `--quick`. Both modes use the repository tools and
Python integers and fractions. Allow a few seconds.

Test the logarithm comparisons in
[Section 4](../_proof.md) by integer powers and substitute
the rational upper bounds in the rate. Check the positive
composition count through run length 256, or 32 in quick
mode.

For odd positive starts below 8192, or 1024 in quick
mode, test the endpoint residue at each of the first
nine returns. Require both a small decoded endpoint above
one and two distinct large endpoints with equal words.

For the test word, compute $E_j$ by the binary length of
$\lfloor100\cdot3^j/(10+j)^2\rfloor$. Check nesting of
the starting classes through 256 returns, or 32 in quick
mode. Iterate from two consecutive representatives of
the final class and check every valuation.

No known escape is being tested. The tests do not prove
the limiting occupancy or infinite-word assertions.
