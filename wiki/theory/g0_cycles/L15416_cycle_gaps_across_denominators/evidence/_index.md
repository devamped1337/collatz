---
name: theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence
desc: |
  Test the signed product, injectivity on periodic sites, and
  the partition into long runs or many low visits on actual
  cycles generated from words.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence

[[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_index|..]]

[[theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence/main.py --quick
```

Allow a few seconds. Use exact integers and fractions. The full
run takes one rotation of every primitive binary word containing
a one through length twelve. Quick mode stops at eight. Both add
the two period-27 cycles from $187/5$ and $347/5$.

Starting at the affine fixed point, the program iterates the
actual map and checks the least lap, disjointness, the permutation
of sites, sign, odd minimum, reduced denominator, and product
giving the logarithmic gap. With a low cutoff of two and horizons
one and three it tests the two alternatives in the
[run argument](../_proof.md), checking runs cyclically through
the end of a lap. These cutoffs test the partition and ratio bound
on a run. They do not test the asymptotic multiplier threshold,
the contraction of the recursion, or the analytic hypotheses.
