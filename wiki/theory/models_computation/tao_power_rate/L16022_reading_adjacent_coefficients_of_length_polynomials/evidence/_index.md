---
name: theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence
desc: |
  Compare finite coefficient lists by starts and by first
  minimum. Test the two length rules on both dynamics and
  on all rotations of the changed cycle.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence

[[theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/_index|..]]

[[theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The comparisons use integers and rational weights.

For each rule restrict the starts to the first 2048 odd
integers, together with $1201,626331,837799,1117065$,
counting each once. The extra controls include a head
divisible by three, a head prime to three, and a strict
arrival to the latter. Check the cut by sixteenth powers,
the odd part of the lift by odd returns, the three-bit
test, and the final count in the second clock by the
product of the individual correction factors.

Compare each full coefficient list on this sample with
the sum grouped by minimum and rank. Use both marking
rules at $L=0,1,3,8,13$ and $m=6,7,8,16,31,32,64$.
The cases at $L=0$ check the finite grouping only. Quick
mode takes the first 64 odd starts and the same four
controls at $L=0,1$ and $m=6,7,16$.

At all 41 odd rotations of the altered cycle check the
factor $2^{65}$ of the lift and both rules at $m=82$.
There are 41 even-date marks and no odd-date mark in
the first rule. The second count equals $48=h_{82}$,
so a finite count at the escape rank can occur on a
cycle. These checks do not estimate the infinite head
tail or the convergence of the slope labels.
