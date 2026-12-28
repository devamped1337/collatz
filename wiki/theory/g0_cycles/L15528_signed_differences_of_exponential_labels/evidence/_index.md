---
name: theory/g0_cycles/L15528_signed_differences_of_exponential_labels/evidence
desc: |
  Exact matrix tests of basis volumes and the ratio of
  complementary minors for quadratic and cubic factors.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15528_signed_differences_of_exponential_labels/evidence

[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|..]]

[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15528_signed_differences_of_exponential_labels/evidence/main.py
```
or add `--quick`. Both modes use rational matrices
in python-flint and take a few seconds or less.

The [proof](../_proof.md) uses a change of polynomial basis
twice. The program computes the change by interpolation on
the triangular integer grid and checks its determinant by
(4). For $P=2x^d+3x-5y$ and $d=2,3$ it interpolates the
multiplication matrices in both bases and evaluates both
bases directly at integral points on $P=0$ with successive
positive multiples of five as abscissas. In ordinary
coordinates it checks that the ratio of complementary minors
is a nonzero integer. In bounded coordinates it checks the
same minors against that multiplier times the ratio of
volumes used in (7). The columns selected for multiplication
are indexed by monomials divisible by $x^d$.

Both modes use $R=6$, $h=1/3$, $p=5/7$, $a=2/3$,
$\gamma=1/11$, and $e=1/5,1/125$. The full run takes
$n=d+1,d+2,d+3$. The quick run takes only $n=d+1$.
The tests concern the algebraic identities at these inputs.
They do not test the analytic estimates, the uniformity in
the curve coefficients, or the limiting count.
