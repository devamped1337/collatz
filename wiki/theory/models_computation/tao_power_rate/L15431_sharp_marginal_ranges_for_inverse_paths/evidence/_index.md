---
name: theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/evidence
desc: |
  Exact terminal paths for the sharpness construction
  and checks on both local residue rules.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/evidence

[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/evidence/main.py
```
or add `--quick`. Both modes use the repository tools and take
about a second or less.

Take the terminal inverse words of the [proof](../_proof.md)
at slopes $3/5,5/8$ and lengths of one through six periods
in full mode or one through two in quick mode. At three
consecutive odd lifts above $2^{20}$ check the integer
predecessors and strict inequalities with exponent $1/128$
by taking integer powers. Check the exact source increments
and the two available choices prime to six.

For the [interior law](../interior.md), trace the parities
of all residues modulo $2^l$ and their translates by $2^l$.
Check the bijection on parity words and the formula for the
last one to three odd departures whenever available, comparing
to the actual state modulo the indicated power of three.
Use $1\le l\le10$ in full mode or $1\le l\le6$ in quick mode.

These checks do not establish the entropy inequality,
the asymptotic counterexamples or convergence in law.
