---
name: theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence
desc: |
  Check prefix decoding, the carry bounds at fixed excess,
  and the exact multiplicities of powers of two on ternary shells.
tags: []
sources: []
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence

[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|..]]

[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence/main.py
```
or add `--quick`. Both modes use integers and the repository
tools and take a few seconds or less.

The [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof|proof]]
uses a residue, duration, and integer part to recover a word.
For every length from one to seven and excess from zero to
ten, the program computes the residue from the series and
the integer part by composition. It reconstructs each word,
checks both bounds in (6), and counts the words per residue
at each excess. The quick limits are four and six.

The words $(1,7)$ and $(7,1)$ have duration eight and
residue eight modulo nine, with integer parts 14 and zero.
The one-letter words $(1)$ and $(3)$ share the same integer
part and residue but have different durations.

At depths one through eight, four in quick mode, the program
checks the complete distribution of $3^t 2^i$ over one
period of unit exponents at each valuation below the depth.
It tests neither an entropy limit nor the finiteness of
families of affine maps.
