---
name: theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/evidence
desc: |
  Exhaust short digit strings over two alphabets. Check the
  rank profile, both recurrence orders, and the sharp rank
  examples by integer elimination.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/evidence

[[theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/_index|..]]

[[theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/evidence/main.py
```
or add `--quick`. The standard library and repository evidence
helpers suffice. Both modes take a few seconds or less, using
exact integer elimination and rational reduction.

Take all nonempty words up to length nine in binary and five
in ternary, allowing leading zeros. Quick mode stops at five
and three. For each word of length $L$ compute all $L$ ranks
and compare them with (1) of the [proof](../_proof.md).
Solve each prediction problem by comparing the input and
augmented ranks, including the constant column in the affine
case. Check that the minimum homogeneous order lies between
$R_*$ and $L+1-R_*$ and that the minimum affine order differs
downwards by at most one. The exhaustive list includes both
orientations.

Use $(b,a)=(2,3),(3,2),(10,3)$. For every $n\ge1$ with
$a^n$ of length $k\le14$ in base $b$, append $k$ or $k+3$
zero digits at the low end. Quick mode uses $k\le6$.
Reduce the normalized rational and test its denominator
against $b^k$. Check rank $k$ directly at each allowed shape.

The tests do not verify the number-field theorem or give
an error bound for the asymptotic estimate.
