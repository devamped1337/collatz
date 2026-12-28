---
name: theory/g0_cycles/L15414_fractions_at_two_moduli/evidence
desc: |
  Test Möbius inversion, the missing Fourier line, and the
  finite projective average with exact integer sums.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15414_fractions_at_two_moduli/evidence

[[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|..]]

[[theory/g0_cycles/L15414_fractions_at_two_moduli/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15414_fractions_at_two_moduli/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15414_fractions_at_two_moduli/evidence/main.py --quick
```

Allow a few seconds. The program uses integers throughout.

For $P,Q$ equal to $(1,1),(1,9),(8,1),(16,27)$ it compares
direct reduced counts in $[-2,3)$ with the joint residue
histogram after Möbius inversion, for denominators prime to
six through $101$ in full mode or $25$ in quick mode.

For $(Q,Q_0,P)=(9,3,8)$ and, in full mode, $(27,3,8)$ and
$(27,9,16)$, the test is centered on the fibers over $Q_0$.
The [determinant calculation](../determinant.md) is tested with
shifts $8k/(35v)$ over all units $v$ modulo $2Q$ for
$k=1,Q_0/3,Q_0$. The program checks the shift distribution and
the vanishing sum over $v$ for every first coordinate when
$k<Q_0$. At $k=Q_0$ the chosen test exhibits a nonzero sum.

For the same levels the program evaluates the
[projective average](../projective.md) over **every** matrix of
determinant $P$ modulo $Q$, for one lift of each coarse point
and the chosen centered test on the affine chart. It checks
the class size, zero mean, and positive second moment bounded
as in (2). These are finite tests on specified inputs. They do
not check smooth Fourier summation, the two external hypotheses,
or the asymptotic bounds.
