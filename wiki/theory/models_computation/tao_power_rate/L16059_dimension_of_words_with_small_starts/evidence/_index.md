---
name: theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence
desc: |
  Solve the start congruence for every word at a fixed
  split. Compare with forward iteration and reconstruct
  leading digits using one crossing in each base.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence

[[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_index|..]]

[[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less.
The program uses the repository evidence tools and exact
integer and fraction arithmetic.

For [[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_proof|Sections 1 and 3 of the proof]],
take $(m,\ell)=(10,3)$ or $(6,3)$ in quick mode.
For every word of length $m+\ell$ solve the affine
congruence for its positive representative modulo $2^{m+\ell}$.
Compare all words with representative at most $2^m$ to
the words obtained from direct iteration through all $2^m$
starts. Check that changing the last free parity moves the
representative of the free prefix by $2^{m-1}$.

For $L=8$, or $6$ in quick mode, test the leading three
digits in each base on the $2^L$ consecutive starts from
$2^{10L}$, also $\lfloor 2^{10L}/3\rfloor$ and $3^{10L}-1$.
Compare the digits read from the shifted cell with direct
integer division at every departure and require a crossing
to occur in each base.

These checks address finite steps in constructing the
words. They do not verify the asymptotic continuation law,
the prediction bound, or any dimension.
