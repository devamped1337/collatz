---
name: theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals
desc: |
  Changing one trit of a reflected arrival gives exactly
  two possible positive signs, at different even counts.
  This controls displacement at five dyadic cuts and
  their first ternary preimages at every date.
tags: []
sources: []
id: L15854
statement: |
  Use T(2v)=v, T(2v+1)=3v+2. At integer p>=1 put +1
  for odd x and -1 for even x at r=T^p(x)/3^J for
  1<=x<=2^p, J the odd departure count. Write s_p(r)
  for the net mass. D_p(t) sums through t after moving
  each positive net mass right by the reciprocal of
  its reduced denominator. For b=1,2 and integers k>=2,
  d>=0, p=d+k, the positive part of s_p((b 3^(k-1)-1)/3^k)
  is one if (d,b 2^(p-1) mod 3) is (1,1) or (3,2), and
  zero otherwise. For every p>=1 one has D_p(t)>=0
  at each reduced t=a/(2^h 3^m) in (0,1) with 1<=h<=3,
  m=0,1 and frac(3^m t) in {1/8,1/4,3/8,1/2,3/4}.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15640, L15642]
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/_proof|_proof]]: Test alternating residues in the reflected tree. A
charge for high valuations gives finite upper tables.
Only one possible lift per depth can lose positive
mass at the specified cuts.

[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence/_index|evidence/]]: Compute both alternating upper tables by valuation.
Check small budgets, the thirty lift inequalities,
and the shifted sums at twenty-fourths.

***

**Changing one trit of a reflected arrival permits two
exceptional positive signs, but only one can occur at a
given date for each choice of that trit.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$. At integer $p\ge1$ and
$1\le x\le2^p$ write $J_p(x)$ for the odd departure count.
Let $s_p(r)$ count odd starts minus even starts at
$r=T^p x/3^{J_p(x)}$, zero at a missing atom. For $b=1,2$
and integers $k\ge2,d\ge0,p=d+k$,
$$
 \left(s_p\left(\frac{b3^{k-1}-1}{3^k}\right)\right)_+
  =[d=1,\ b2^{p-1}\equiv1\bmod3]
   +[d=3,\ b2^{p-1}\equiv2\bmod3].
$$
Here $u_+=\max(u,0)$. With $N(r)$ the reduced denominator,
put
$$
 D_p(t)=\sum_{r+1/N(r)\le t}(s_p(r))_+
                  -\sum_{r\le t}(-s_p(r))_+ .
$$
At every date $p\ge1$ we have $D_p(t)\ge0$ for each
$t=a/(2^h3^m)\in(0,1)$ in lowest terms satisfying
$$
  1\le h\le3,\qquad m\in\{0,1\},\qquad
           \{3^m t\}\in\{1/8,1/4,3/8,1/2,3/4\}.
$$

## What it says

In the first formula the sum of positive parts over
$2\le k\le p$ at fixed $b,p$ is at most one. The last
few steps can lose only this much at a cut with $m=1$.
A crossing already supplies this unit in the ordinary
sum once $p-h\ge5$.

## What it does not give

The assertion at cuts with a factor three in the
denominator stops at $m=1$. It gives no sign theorem at
all twenty-fourths or on arbitrary ternary preimages.
The formula gives the positive part only.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|L15642]]
uses the atoms at $1-3^{-k}$. At the two translated
positions here, one further inverse odd step selects
an alternating residue rather than all arrivals. In
particular nonpositivity for every $1\le k<p$ at the
original positions does not carry over.

**The search behind "new".** The local comparison on
2026-12-27 covered the ledger, related theory and research,
and library cards for the reflected shortcut, signed
atoms, odd budgets, ternary grids, and dyadic cutoffs.
No outside literature search was made.

## Standing

Proved, tier 0. A working argument on the reflected
endpoint supplied the residue test, the charge for large
valuations, and the final lifts. The GPT-6 card author
derived the alternating count, the upper recurrence,
and the cutoff proof and ran an integer implementation.
The existing reflected estimates were read where used
and taken as inputs. No independent verification record
is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/_index|L15640]]
supplies the reflected first-visit tree and the first
inequality of (5) in its proof for all finite budgets.
[[theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/_index|L15642]]
supplies the signs at $1-3^{-k}$ for $m=0$. Both inputs
are tier 0. The signed history estimate is unnecessary.

## How to verify

Check the phase at the last inverse odd step, the exit
from the zero residue in Section 2 of the [proof](_proof.md),
and the direction of cancellation in Section 3. Run the
[[theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence/_index|full upper tables and cut checks]].
Quick mode omits the large tables.

## Roadmap

The five dyadic points and their first ternary preimages
are covered. The proof leaves later preimages undecided.
