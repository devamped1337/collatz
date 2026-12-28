---
name: theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence
desc: |
  Compare strict inverse trees with forward record minima,
  test the column and normalization identities at a finite
  boundary, and check head visits under both rules.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence

[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|..]]

[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less
and use integer and rational arithmetic with the repository
checker. Full mode takes $d=9$, $X=4096$. Quick mode uses
$d=6$, $X=2048$. Both use $a=1/16,53/256$ on both maps.
The tilt comparisons raise the sites to the denominator
of $a$ and shift by the numerator times the date.

For every target $1\le v\le9$ and duration $0\le l\le d$,
compare the strict inverse tree of starts and counts with
record lows on forward paths. Starts through $9\cdot2^d$
suffice since each step retains at least half the site.
Check the finite column identity for $0\le i\le d$,
suppressing $v$,
$$
 \sum_{l=0}^d\sum_{k\le i}E_l(k)
        =\tfrac12\sum_{l<d}R_l(i)+\sum_{k\le i}R_d(k).
$$
For odd targets compare the odd-start reciprocal sums by
count and residue modulo nine with subtraction of the
even extensions. Only lengths below $d$ admit a further
step within the cutoff.

For the derivative of the transform at zero, compare the
coefficients of $-\ln 2$ and $\ln 3$ separately. With
$M=\sum_{l<d,k}R_l(k)$, the finite sum over $l\le d$
of $(l,k)E_l(k)$ must equal
$\sum_k(d,k)R_d(k)-(1,1/2)M$. The boundary terms in
these checks avoid assuming the asymptotic formulas.

For every word of length $d$ with at most half ones in
every suffix, check the inverse class in the interval
of $3^k$ integers starting at $2^{20}$, with $k$ its number
of ones. Check strictness at the larger tilt and the
endpoint by forward steps. These words are a subset
of those used for positivity. Their number equals
$\binom d{\lfloor d/2\rfloor}$ by reflection at the first
excess of ones in the reversed word. Also check that
the powers of two cover the unit classes modulo $3^d$.

Check both sets of parents of every site through $1819$
by forward enumeration, including both images of $1201$.
For every positive odd start through $X$, compare its first
tilted minimum and the dates of all first visits to heads
with direct odd iteration until a repeat. Failure to repeat
within $1024$ distinct odd sites fails the check. At each
head in this range test the successor's unit condition and
the two size inequalities used to bound its incoming gap.
At $a=1/16$ check that $1201$ is a head only under $F$.

These finite checks do not give the decay, positivity in
the limit, normalization of the infinite sum, or an estimate
on accumulated delays.
