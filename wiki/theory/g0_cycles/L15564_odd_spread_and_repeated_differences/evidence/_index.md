---
name: theory/g0_cycles/L15564_odd_spread_and_repeated_differences/evidence
desc: |
  Check both rational parameter rows. Compute the subset
  polynomials by orthogonalization and test the support and
  sign matrices on signed spheres through length twelve.
  Enumerate the local cases of the convexity proof.
tags: []
sources: []
created: 2026-12-26T12:13:58Z
updated: 2026-12-26T12:13:58Z
---

# theory/g0_cycles/L15564_odd_spread_and_repeated_differences/evidence

[[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_index|..]]

[[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15564_odd_spread_and_repeated_differences/evidence/main.py
```

The default takes about a second or less. Add `--quick` to
stop at length six instead of twelve. The program uses
integers and fractions from the standard library and the
repository tools.

## Checks

Both modes enclose the logarithms and roots in Section 7 of
the [proof](../_proof.md) and check the resulting strict
inequalities for the uniform estimate, the two height
ceilings, and the repeated differences. They enumerate the
ordinary triples modulo eight, the triples divisible by
three at the last rank, and all four-mark comparisons up to
a common power of two.

For each length from two through the mode limit and each
positive radius at most half that length, the program
constructs monic subset polynomials by exact orthogonalization
in the intersection law. It checks (7) from their norms.
It then sums over the possible overlap sizes and numbers
of opposite signs. It compares diagonal squares and norms
in (10), and every entry for multiplication by the overlap
and sign inner product against (8) and (11). The comparisons
use signs and squares so that no floating point arithmetic
is needed. The sign degree zero also tests the unsigned
subset calculation used in the binary case.

## Limits

There is no known nontrivial positive integer cycle on which
to test these asymptotic claims. The tests check steps of
the proof and no instance of the asymptotic conclusions.
The passage to large dimensions, convexity over a whole
lap, and the uniform counting argument are proved in prose.
