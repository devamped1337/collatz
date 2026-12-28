---
name: theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit
desc: |
  A shorter inverse route gives a larger first-visit count.
  Summing digit deficits at a common number of gaps widens
  the range of ternary classes while retaining both deadlines.
tags: []
sources: []
id: L15589
statement: |
  Let z be a positive odd integer prime to three, X>0 real,
  m=log_2(X/z), F=3558442364 and H=3549268831. If m>=F+2^27,
  then for each integer 0<=e<=(m-F)/512 and each class modulo
  3^e, at least X/(2^H z 3^e) odd x in (X/4,X) in that class
  first reach z within ln(x/z)/ln(4/3) Syracuse steps and
  within 3ln(x/z)/ln(4/3) ordinary steps. In particular all
  0<=e<=m/3000 are allowed for m>=2^32.
  [map: positive odd Syracuse and ordinary Collatz]
status: proved
tier: 0
depends_on:
  - L13795
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_proof|_proof]]: Two digit comparisons leave one entropy sum at a fixed
gap count. The inverse construction can stop two blocks
earlier and retain many distinct first-visit paths.

[[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/_index|evidence/]]: Exact rational checks for the wider digit range and the
shorter route, with examples of recovery by forward iteration.

***

**Both first-visit deadlines hold in every class modulo
$3^e$ through $e\le m/3000$ once $m=\log_2(X/z)\ge2^{32}$.**

## Statement

One ordinary step halves an even integer or sends an odd
integer $x$ to $3x+1$. A Syracuse step takes an odd integer
to the odd part of $3x+1$. Fix any positive odd integer $z$
prime to three. Put
$$
 m=\log_2(X/z),\qquad F=3558442364,\qquad H=3549268831 .
$$
For real $X>0$ with $m\ge F+2^{27}$ and every integer
$0\le e\le(m-F)/512$, each class modulo $3^e$ contains at least
$$
                  \frac{X}{2^H z3^e}
$$
odd $x\in(X/4,X)$ whose first visit to $z$ takes at most
$$
 \left\lfloor\frac{\ln(x/z)}{\ln(4/3)}\right\rfloor
 \quad\text{Syracuse steps and}\quad
 \left\lfloor\frac{3\ln(x/z)}{\ln(4/3)}\right\rfloor
 \quad\text{ordinary steps}.
$$
The starts are the same for both bounds. The simpler range in
the opening follows from $3000(2^{32}-F)>512\cdot2^{32}$.

## Comparison and limits

L13795 uses $3750000000$ for both $F$ and $H$, with divisor
$2048$ in the range for $e$. Here $F$ controls the height of
each intermediate site. Counting many such sites gives the
smaller $H$. The larger range for $e$ comes from combining
the entropy bounds for several digits before estimating the
loss in a single class.

This does not give the count with $H$ in place of $F$ in
the onset or class range. It does not prove that every start
visits one or that the proportion doing so tends to one.

## Standing

Proved at tier 0, recorded by Plasma AI. Section 8 of the
working text *Explicit density of Collatz visitors by finite
Fourier initialization and overlapping inverse blocks*
supplied the idea of summing disjoint entrances. A GPT-6.3
Astra reader independent of the source writer and card author
examined that text. A separate source review proposed retaining
both clocks using the full route of L13795. The card author
derived the shorter route, the sum over extra digits and the
resulting count here. The source readings do not verify these
extensions. No formal proof or verification record is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at tier 0 supplies the two residue sets, selected prefixes,
digit and total estimates, the inverse blocks through the
indicated cut and the initial inverse tree. Its finite inputs
are inherited. No density result from the working text is used.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/_proof|proof]],
check that the last digit sum uses one fixed number of gaps,
that the failure threshold is available at the earlier cut,
and that the first visit determines the intermediate site.
The [[theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/_index|checks]]
give exact arithmetic for these bounds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/main.py
~~~

## Roadmap

Can one get a comparable range for the ternary digits with
a substantially smaller onset?
