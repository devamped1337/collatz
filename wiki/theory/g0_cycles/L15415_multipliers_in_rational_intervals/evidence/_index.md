---
name: theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence
desc: |
  Rational logarithm enclosures for both moving cuts and the
  large interval bound. Short signed paths also test the two
  congruences and integral separation at a common image.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence

[[theory/g0_cycles/L15415_multipliers_in_rational_intervals/_index|..]]

[[theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15415_multipliers_in_rational_intervals/evidence/main.py --quick
```

Allow a few seconds in either mode. Both use exact fractions
and the logarithm series in the [proof](../_proof.md) to
enclose the entropy, the log odds, and the coefficients of
the multiplier. For each cut the program checks the horizon,
the interval of drift, the two exponents and their margins
at both endpoints of the interval for $\theta$. The proof
justifies using endpoints and absorbing the vanishing losses.

For reduced fractions in $[-2,2]$ of denominator prime to six
through $31$, the program also takes all cuts through date
eight and tests all future lengths one through eight. It
compares the actual numerator at the cut with the residues
specified by the past and future, and checks that distinct
starts reaching the same image at the same time and odd count
differ by integers. Quick mode uses denominators through seven
and both lengths through four. These finite examples do not
test the asymptotic counts or either analytic input.
