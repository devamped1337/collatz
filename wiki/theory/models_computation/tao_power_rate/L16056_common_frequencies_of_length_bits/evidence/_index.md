---
name: theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence
desc: |
  Compare counted shortcut steps with the odd-return lift.
  Recover the circular lag-two sum using integer polynomials
  evaluated at roots of unity.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence

[[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/_index|..]]

[[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence/main.py
```

Both modes take about a second with the repository tools
and Python integers. Full mode takes $1\le x\le512$ and
$M=8,16,32$. With `--quick` use $1\le x\le64$ and
$M=8,16$. For $x,x+1$ compare the lift with the rescaled
shortcut through date $M$. Check that counted agreement
there gives identical length bits on the following block
of length $M$.

On the first block form the squared Fourier coefficients
of the contrast before dividing by $M^2$, multiply by the
lag-two phases, and sum. Reduce each exponent using
$X^{M/2}=-1$ for $X=e(1/M)$. The result must be $M$ times
the direct circular product sum. This checks the normalization
in [[theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/_proof|Section 5]]. The finite samples do not
test survival rates, large cycle behavior, or the asymptotic
error after truncating the frequency set.
