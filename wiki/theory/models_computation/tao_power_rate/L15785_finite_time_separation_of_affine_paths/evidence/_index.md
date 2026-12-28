---
name: theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/evidence
desc: |
  Enumerate short affine paths and ternary unit residues.
  Check the departure identity, first differing letter,
  denominator lift, and nonzero polynomial truncations.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/evidence

[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with the shared Python tools.
Allow a few seconds. All comparisons use integers.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/evidence/main.py --quick
~~~

The program checks finite steps of the
[[theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/_proof|proof]].
It does not test the asymptotic claims, the Subspace Theorem,
the integral bound, or the common factor argument.

## Gaps

Use $n=10$ in full mode and $n=7$ in quick mode. Over all
residues modulo $2^n$ take the degrees $-2$ through $2$ with
shifts $0,1,-5/3,16/9,7/27$. Compute both rows by iteration.
Check the signed gap mean at each date and compare increments
of the absolute gap mean with departures from a tie as in (1).

For $2\le d<n$, $s=\lfloor d/2\rfloor+1$, take every
translation of valuation $d$ modulo $4^s$. Check the first
differing letter for every base residue there. For all counts
from zero to $2s$ check the unperturbed distance used for (8).

## Sparse errors

For $3\le b\le8$ (quick mode through five), take all
$1\le z<3^b$ prime to three. Use a lift modulo $4^b$.
Check (9) at every $1\le i<b$ with $s=b-i$. Read the
centered residues of $A_0(4/3)^i$ for $1\le i\le b$ and
check the integral recurrence and the threshold $1/7$ at
each nonzero error. Starting at the first residue, group
error positions by rounding their index divided by three
to the nearest integer. In (10) this takes $d=3$, $D=12$.
Evaluate every truncation through degree $\lfloor b/3\rfloor$
after clearing denominators and compare with the nonzero
terminal term of the corresponding prefix.

| Observation | Quick | Full |
| --- | ---: | ---: |
| Maps and dates for drift | 175 | 250 |
| Counted departures over all base residues | 1,784 | 18,772 |
| First differences | 752 | 4,080 |
| Lifted positions | 846 | 42,642 |
| Nonzero errors | 620 | 31,572 |
| Truncations | 468 | 19,422 |
