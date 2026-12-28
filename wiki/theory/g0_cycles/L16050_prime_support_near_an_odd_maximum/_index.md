---
name: theory/g0_cycles/L16050_prime_support_near_an_odd_maximum
desc: |
  In the last H/sqrt(ln H) odd returns to a maximum of
  log size H, the prime count is at least
  (4 ln 2 / ln(9/2) - o(1)) H/ln H. The log lcm grows at least as H^(3/2).
  Rational abc gives the latter bound for the log radical
  and a linear prime count on a longer arc.
tags: []
sources: []
id: L16050
statement: |
  Let y_0,...,y_L be positive odd integers with 2^a_i y_(i+1)
  =3y_i+1, a_i>=1 integral, and X=y_L=max_i y_i. Repetitions
  are allowed. Use natural logs, H=ln X, D=ln(9/2),
  c=4 ln 2/D, b=2 sqrt(2)/(3 sqrt(D)), R=rad(prod_i y_i),
  w=omega(R) and M=lcm_i y_i, including both endpoints.
  Uniformly as X tends to infinity, for L=floor(H/sqrt(ln H))
  one has w>=(c-o(1))H/ln H, ln R>=(c-o(1))H and
  ln M>=(b-o(1))H^(3/2). Assume now rational abc, i.e. for
  every e>0, positive coprime A+B=C satisfy
  C <<_e rad(ABC)^(1+e). Then for the same length
  ln R>=(b-o(1))H^(3/2). Also, for fixed 0<alpha<1/ln 2
  and L=floor(alpha H), w/H is at least
  alpha(1-alpha ln(3/2)/2)/(1+D alpha)-o(1).
  In particular under abc a positive cycle with sufficiently
  large maximum odd X has more than 0.324 ln X distinct
  prime divisors of its odd sites. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16050_prime_support_near_an_odd_maximum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/_proof|_proof]]: Bound a common divisor by the intervening carry. Separate
small and large prime powers, then average lcm losses in
shorter windows. Under rational abc, fixed groups of
successive sites lose little log mass to repeated factors.

[[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence/_index|evidence/]]: Test carry and gcd bounds, prime power insertions,
and sliding window inequalities by exact integer products
on positive odd paths. Check two decimal comparisons.

***

**The odd sites just before a maximum $X$ already involve primes
with product greater than $X^{1.84}$ for sufficiently large $X$.**

## Statement

Take positive odd integers $y_0,\ldots,y_L$ with
$2^{a_i}y_{i+1}=3y_i+1$ for positive integers $a_i$. Let
$X=y_L=\max_i y_i$ and $H=\ln X$. Use natural logarithms.
Let $R$ be the product of all distinct primes dividing the sites,
$w$ their number, and $M$ the least common multiple of the sites.
Include both endpoints. Dates may repeat a site, so these
estimates apply at the odd maximum of a cycle, reading cyclically.

Put
$$
 D=\ln(9/2),\qquad c=\frac{4\ln 2}{D},\qquad
 b=\frac{2\sqrt2}{3\sqrt D}.
$$
As $X\to\infty$ the estimates below are uniform over the paths.

**Short arc.** Take $L=\lfloor H/\sqrt{\ln H}\rfloor$. Then
$$
 w\ge(c-o(1))\frac H{\ln H},\qquad
 \ln R\ge(c-o(1))H,\qquad \ln M\ge(b-o(1))H^{3/2}.
$$

**Conditional estimates.** Assume rational abc. For every
$\epsilon>0$ assume that positive coprime integers $A+B=C$
satisfy $C\ll_\epsilon\operatorname{rad}(ABC)^{1+\epsilon}$,
where the radical multiplies distinct prime factors once.
On the short arc,
$$
                  \ln R\ge(b-o(1))H^{3/2}.
$$
For any fixed $0<\alpha<1/\ln 2$, take instead
$L=\lfloor\alpha H\rfloor$. Then
$$
 \frac wH\ge
 \frac{\alpha(1-\alpha\ln(3/2)/2)}{1+D\alpha}-o(1).
$$
In particular under abc, more than $0.324\ln X$ different
primes divide the odd sites of a positive cycle of sufficiently
large odd maximum $X$.

## What it says

A large prime power cannot divide two sites close together
in the coordinate measuring both the ternary and binary growth
along the path. Inserting occurrences in order of decreasing
exponent bounds the total contribution of one prime. Shorter
windows inside the arc give a separate bound on the lcm.

## What it does not give

Large exponents contribute to the lcm even when the radical is
small. The elementary proof gives no linear bound in $H$ on
the prime count. Neither estimate excludes a general cycle.

## Comparison

L13703(c) applies a conditional radical bound to individual
relations. L13893 bounds common divisors on odd arcs.
L14214 counts primes in terms of the odd period through
independent twists. L14446 counts distinct twist labels near
a peak. The bounds here concern the primes themselves on an
arc of prescribed length in terms of the maximum.

## Standing

Author proof at tier 0. The GPT-6 card author read a working
argument on prime support and derived the insertion bound,
the window average, and the conditional estimates below.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No claim is used as a premise.
Only the conditional estimates assume rational abc. The proof
derives its consequence for fixed lists of linear polynomials.

## How to verify

In the [proof](_proof.md), check the contribution discarded
in each cell, the splitting of a gap on insertion, and the
number of windows containing each pair. In the abc argument
keep the group size and the gap cap fixed while taking the
height limit. The [[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence/_index|finite checks]]
test the common factors, the spacing of prime powers,
and the lcm and radical inequalities on odd paths.

## Roadmap

The arc estimates are proved with the given hypotheses.
A comparison in the other direction would be needed to
exclude cycles by their prime support.
