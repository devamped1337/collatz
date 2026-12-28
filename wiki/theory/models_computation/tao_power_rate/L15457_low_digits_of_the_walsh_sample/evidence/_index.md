---
name: theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence
desc: |
  Compare the finite absolute count gaps with a sum of squares.
  Verify mixed flip and refresh against a full Walsh transform
  and test the two affine children including denominator three.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_index|..]]

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence/main.py
```
or add `--quick`. Both modes take under a second and use
integers and exact rational numbers.

For [[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_proof|the low-word proof]] use every word of lengths
$1$ through $5$ with all five-bit high words. At each word
length the program checks both lifted sites and counts. It
forms the finite sum of absolute gaps and checks its signed
Walsh transform against twice the sum of squares of the
coefficients of all count thresholds. This uses
$|a-b|=\sum_j(\mathbf1_{a>j}-\mathbf1_{b>j})^2$ for
nonnegative integers. It also checks the inverse parity
formula for every mask. Quick mode uses at most three low
bits and three high bits.

On an eight-bit cube the program takes an indicator of a
count threshold and compares all flips followed by all
refreshes on the four low positions to the full squared
Walsh transform. Quick mode takes four total bits and two
low positions. Both modes compare one-step affine children
for exponents zero through six and intercepts $-12$ through
$12$ at two arguments, including an actual denominator three.

These checks concern finite identities. They give no rate for
the limit defining the distance and no verification of the
asymptotic sample laws.
