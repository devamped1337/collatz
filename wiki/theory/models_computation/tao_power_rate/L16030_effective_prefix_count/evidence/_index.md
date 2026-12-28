---
name: theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence
desc: |
  Exact rational cover for the two Padé orders, integer
  computation of the energy polynomial, and seven entropy
  certificates in ball arithmetic. Small polynomials test
  the algebra separately.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence

[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_index|..]]

[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence/main.py
```
or add `--quick`. Allow several seconds in either mode.
Both use Python integers, python-flint, and the shared harness.

For [[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_index|L16030]],
both modes carry out the finite parts of
[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_proof|the proof, Sections 1, 3, and 7]].

* Check the binary log majorants in (8), the conversion of both
  prime estimates, and the minimum scale for the band endpoints.
* Cover the four real parameters of (6) by the subdivision in
  Section 3. The coordinates have denominator 1024 before
  interpolation. Integer units accommodate the interpolation,
  the real degree formulas, and every band denominator through
  50. Check all twelve vertex images of each cell using a common
  selection among 594 bands. A failure to cover at depth eight
  stops the program with an error.
* Recompute the 49 coefficients of $E_{12}$ by cyclic convolution
  and digit extraction. Check their sum $2^{36}$. Evaluate all
  seven rational witnesses at their specified positive tilts,
  with Arb at 160 bits. Check the two endpoints of each discard
  bound, the inequalities of Section 7, and the derivative test
  extending the losses to all larger heights.

The cover has 918 accepted cells and 1971 distinct vertices.
At most 26 bands are selected together. The minimum vertex
margin is
$$
           \frac{107577269452120232717881}
                {1201979750400000000000000000}>0.000089 .
$$
In table order the margins $\rho h_*-64-15\log h_*$ are
greater than $833,552,574,378,776,5313,945599$ bits, respectively.

As an additional check, take $1\le U<\ell\le16$ and
$1\le n\le16$ in full mode, replacing both 16s by 6 in quick
mode. Check the polynomial order and the consecutive
determinants within the grid. For primes $3,5,7,11,13$ test
divisibility of every coefficient under (9). This gives
1920 pairs of polynomials and 833 prime tests in full mode,
90 pairs and 12 tests in quick mode.

No feasible sample reaches the heights in (1). The program
does not prove the identities beyond its small grid, the
reduction to the finite inequalities, the block energy lemma,
or either number-theoretic input.
