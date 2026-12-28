---
name: theory/g0_cycles/L16082_denominators_near_odd_spread_two
desc: |
  In positive rational cycles with odd spread at most two
  plus a vanishing excess, the denominator grows faster
  than every power of the shortcut period. A second bound
  for either sign assumes a growing least absolute odd site.
tags: []
sources: []
id: L16082
statement: |
  On rationals of odd denominator take T(x)=x/2 for even
  numerator and T(x)=(3x+1)/2 for odd numerator, in reduced
  form. In a nonzero cycle of least period A let K count odd
  sites, b be the common reduced denominator, M and X the
  least and greatest absolute odd sites, and e=max(0,X/M-2).
  Write log=log_2 and interpret 1/0 as infinity. Use L14700(a)
  with its stated inputs.
  (a) For positive cycles with A tending to infinity and e
  tending to zero, put H=min(A,log(1/e)). Then
  log b >> H log A / log H, in particular log b/log A
  tends to infinity.
  (b) For either sign with K and M tending to infinity and
  e tending to zero, put L=min(M^(19/98),e^(-19/79)).
  Then log b >> L log(1+K/L). Both constants are absolute.
  (c) For either sign with A tending to infinity, if
  |A ln 2-K ln 3| and X-2M are bounded above, then
  log b >> A^(19/98) log A, with constant allowed to
  depend on the two bounds. [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L14700]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16082_denominators_near_odd_spread_two

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16082_denominators_near_odd_spread_two/_proof|_proof]]: Count real paths from an exact boundary point. A
logarithm estimate separates choices at large minima.
For the positive sign an odd determinant rules out
two short returns from opposite ends.

[[theory/g0_cycles/L16082_denominators_near_odd_spread_two/evidence/_index|evidence/]]: Compare boundary enumeration with affine inequalities,
test return parameters from opposite ends, and check
both decoding lengths on rational cycles of both signs.

***

**A positive rational cycle whose odd spread approaches two
from above must have a denominator larger than every fixed
power of its period.**

## Statement

For a reduced rational with odd denominator take $T(x)=x/2$
if the numerator is even and $T(x)=(3x+1)/2$ otherwise.
Consider a nonzero cycle of least period $A$. Let $K$ count
the odd sites, $b$ be the common reduced denominator, and
$M,X$ be the minimum and maximum of the absolute values of
the odd sites. Write $\epsilon=\max(0,X/M-2)$ and $\log=\log_2$.
At zero excess take $1/\epsilon=+\infty$.

**(a)** On positive cycles with $A\to\infty$ and
$\epsilon\to0$, put $H=\min(A,\log(1/\epsilon))$. Then
$$
 \log b\gg\frac{H\log A}{\log H}.
$$
In particular $\log b/\log A\to\infty$.

**(b)** On cycles of either sign with $K,M\to\infty$ and
$\epsilon\to0$, put $L=\min(M^{19/98},\epsilon^{-19/79})$.
Then
$$
 \log b\gg L\log(1+K/L).
$$
The constants in (a) and (b) are absolute.

**(c)** For either sign with $A\to\infty$, suppose
$|A\ln2-K\ln3|$ and $X-2M$ are bounded above. Then
$\log b\gg A^{19/98}\log A$. The constant may depend on
the two bounds.

## What it says

When the excess vanishes identically, (a) gives exponential
growth in $A$. The same proof handles arbitrarily slow
decay of a positive excess. In (b) the growth of $M$ limits
how often a real path in the same interval can have two
choices of gap. This yields (c) even when the excess in
ordinary units stays positive.

## What it does not give

Part (a) has no negative counterpart here without a growth
condition on $M$. Neither estimate treats a fixed spread
strictly above two as the period tends to infinity.

## What was on file and what is new

[[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636]]
gives mechanical structure and exact coprimality at spread
at most two in the range $3^K<2^A<4^K$.
[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|L14722]]
bounds $K$ by a power of the offset for spread through $5/2$
and either sign. Here the denominator exponent in (a) grows
without bound. The interval in (c) includes the positive
rational examples of
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
with $0<X-2M<1$ and logarithmic gap tending to zero.

**The search behind "new".** A targeted comparison covered
the ledger, theory, research, and library cards for narrow
rational cycles, spread two, and superpolynomial denominators.
It compares the indicated results only. No literature
priority search was made.

## Standing

Author-recorded, tier 0. Working arguments supplied the
boundary count and the two-return determinant. The GPT-6
card author read those arguments and derived the proof
including the full range of $H$. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
bounds the height in all parts and separates branch dates
in (b). Its two-sided estimate is taken as stated with its
prime bound, continued fraction results, and finite
computations through L13505. Those inputs were not
rederived here.

## How to verify

In the [proof](_proof.md) check the two directions from a
boundary point, the parity of the determinant, and the
loss of the factor $t+1$ when $H$ is small. Run the
[finite checks](evidence/_index.md) on both signs.

## Roadmap

The remaining case for a common estimate at either sign
is negative cycles with bounded $M$. The backward
extension can then branch even below spread two.
