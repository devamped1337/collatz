---
name: research/models_computation/prime_lifts/evidence
desc: |
  Test the translations representing earlier lifts and
  the exact quadratic identity for two prime requirements.
tags: []
sources: []
created: 2026-12-26T08:33:27Z
updated: 2026-12-26T08:33:27Z
---

# research/models_computation/prime_lifts/evidence

[[research/models_computation/prime_lifts/_index|..]]

[[research/models_computation/prime_lifts/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/research/models_computation/prime_lifts/evidence/main.py
```
or add `--quick`. Both modes take less than a second.

For the [[research/models_computation/prime_lifts/positive_proportion|positive proportion argument]]
the program checks (5) in three nested levels at four
ordinary odd offsets. It enumerates roots at odd primes
through 41 after an affine substitution and checks the
normalization and quadratic sum of Section 4 in rational
arithmetic. Full mode uses all ten pairs of five heights.
Quick mode uses two pairs.

These checks concern the finite arithmetic only. The
offsets in the examples all reach one. The distribution
estimates and the conclusions about a hypothetical least
miss are not tested.
