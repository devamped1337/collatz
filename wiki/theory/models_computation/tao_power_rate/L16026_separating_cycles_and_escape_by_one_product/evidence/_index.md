---
name: theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/evidence
desc: |
  Recompute all eight cuts for five products and check
  twenty interpolation vertices. Compare the tagged tests,
  negative probabilities, and Fourier coefficient with
  sums over pairs of draws in synthetic mixtures.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/evidence

[[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_index|..]]

[[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/evidence/main.py
```
or add `--quick`. Both modes use the shared tools, Python
integers, fractions, and mpmath. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_proof|Section 3 of the proof]],
partition the starting octave at every bit change of any
of the five readings, using rational powers of two to the
angles. Check all eight table rows and the extreme one-hit
values. Test both mean endpoints against each row and each
other. Over the twenty vertices the smallest and largest
signed means must be $68431/100000$ and $5849/7680$.
The largest ratio of absolute to signed sums must be
$128983/68431$. These computations are exact.

For Sections 1 and 2 take synthetic mixtures with four
masses on a hit, a cycle law of mean $414/1000$, and
escape marks $0,\log_2(13/12)$. Use all 165 allocations
in eighths, or all 35 in quarters with `--quick`.
Enumerate ordered pairs of draws on each constant cell
of the common angle. With exact fractions check the six
ordered tag probabilities, the tagged negative probability,
both untagged negative bounds, and the one-product ratio.

In each cell integrate the constant signed mean against
the second harmonic using the endpoint exponentials.
Compare the sum with the complex expression in Section 2
and check both magnitude bounds. Also integrate the signed
mean on hit-escape pairs in uniform angle and compare with
$2ade$. These diagnostics use 45 decimal digits and
absolute tolerance $10^{-30}$ without certified rounding
bounds. The proof gives the harmonic estimates analytically.

The mixture checks concern the model calculations. They
give no instance of escape or an extra cycle, no asymptotic
test, and no replay of the escape bound or its descent input.
