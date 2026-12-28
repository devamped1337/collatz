---
name: theory/models_computation/L16007_hidden_bit_classification/evidence
desc: |
  Check the box potentials, normalized walks, doubling orbits and
  one-switch examples, the right-bit blocks and the control maps.
tags: []
sources: []
created: 2026-12-27T06:32:55Z
updated: 2026-12-27T06:32:55Z
---

# theory/models_computation/L16007_hidden_bit_classification/evidence

[[theory/models_computation/L16007_hidden_bit_classification/_index|..]]

[[theory/models_computation/L16007_hidden_bit_classification/evidence/main.py|main.py]]: ...

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L16007_hidden_bit_classification/evidence/main.py
```

The [program](main.py) uses the repository tools and the Python standard
library. All inputs are in the program. It uses integer and rational
arithmetic, including integer exponents for phases. Allow tens of seconds
for the full run. With `--quick` the checks take a few seconds and omit
the word searches for left digits 7, 8, 10, 11 and 12.

For left digits 3 through 12 the program checks the upper inequalities
on every box and the strict normalized returns. It verifies the prime
factorizations and doubling orders and constructs the local orbit labels.
The full run searches the word families in the [proof](../_proof.md)
until it reaches the required orbit count for each listed greatest common
divisor. The 57-step row uses 21 pairs. These computations certify the
finite inputs to the lifting argument.

Both modes also check the following.

- For the second digit they test $5\le p\le84$ odd steps with
  $r=3^u$ for every $0\le u\le p$.
- For digits 2 through 15 they reconstruct one common odd modulus
  and check the one-switch affine endpoints at exponent zero.
- They verify the closing equation and the change in critical counts
  on the 11-step and 87-step walks, including the physical join failures.
- They test three two-shell forecasts and all 128 input residues of
  the block rule for the fifth bit from the right.
- They replay the integer and rational control laps, the two edited
  laps at 445 and their repair, a single-site trap, 512 odd steps from
  7 under the multiplier five and nine edited paths of 128 steps each.

Finite path checks give no conclusion about escape. The uniform bounds
and persistence at arbitrarily large heights use the proof.
