---
name: theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence
desc: |
  Check the exponents of both mean estimates with
  rational arithmetic. Enumerate small integer vectors
  and test the two determinant divisibilities and
  recovery of a primitive triple from its direction.
tags: []
sources: []
created: 2026-12-26T23:16:11Z
updated: 2026-12-26T23:16:11Z
---

# theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence

[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|..]]

[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence/main.py
```
or add `--quick`. Both modes use Python integer and
rational arithmetic and take less than a second in
the test environment.

For the [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof|proof of L15668]]
both modes check the three vertices of (19).
They compute the exponent of (14) from all five
terms and that of (5) from the four terms after the
one involving $\xi$. Starting with the sieve volume
in (13), they recover the exponents in the square
and large-value bounds. The least margin in the
second comparison of (24) is $1/3000$.

For (21) the program checks the endpoint tests at
$\sigma=1.602,1.635$, $\rho=0,.017$, and
$v=0,.195,.219$. On the upper band it checks the
inner mean also at $b=0,.137$. The maxima of affine
expressions are controlled by their vertex values
on each box. Outside the box use the monotonicity
in Section 5 of the proof.

For the integer identities (4) and (8), take every
integer $2\le H\le10$ in full mode or $2\le H\le6$
in quick mode. Use $Q=2H$, $R=\lfloor H/2\rfloor$.
Enumerate $H<h,h'\le2H$, $0<|r|\le R$, and
$1\le q,q'\le Q$ in a common dyadic band. Whenever
$r$ divides $hq-h'q'$, form $d=(hq-h'q')/r$ and
choose $n,n'$ with $\min(n,n')=1$, $n-n'=d$.
Keep $|\Delta|\le HQ$. Check (4) and its sign
symmetry, the reduced denominator, and the formula
for $\Delta$ in the exceptional and ordinary cases.

Within each $H$ compare all distinct primitive pairs
$(u,v)$ for fixed $(x,x',s,t)$, testing divisibility
of their determinant by $|s|/t$. For fixed $u,v,t,k$
and sign of $s$ with $k\ne0$, check uniqueness of the
primitive triple at each $x/b$, and test divisibility
by $v$ of the determinants between distinct directions.

| Cases | Full | Quick |
| --- | ---: | ---: |
| Retained tuples | 10378 | 1330 |
| Tuples with $k=0$ | 6228 | 850 |
| First determinant comparisons | 1735 | 168 |
| Second determinant comparisons | 13076 | 738 |

The enumeration tests steps of the proof. It does
not establish the asymptotic spacing estimates,
the transforms, or the moment bound.
