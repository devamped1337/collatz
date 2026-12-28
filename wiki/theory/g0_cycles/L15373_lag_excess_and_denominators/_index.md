---
name: theory/g0_cycles/L15373_lag_excess_and_denominators
desc: |
  Small total excess of gap sums forces a large reduced
  denominator for rational cycles with mean gap strictly
  between one and two. Most scaled lag differences retain
  nearly all the bits of a large denominator.
tags: []
sources: []
id: L15373
statement: |
  Use binary log. Take positive integer gaps g_i of least period
  p>1 with sum p<S<2p over a lap. Let A_0=0, A_(i+1)=A_i+g_i,
  s=S/p, g=gcd(S,p), h_i=A_i-is-min_j(A_j-js), h=floor(max h_i).
  For 0<l<p let b_l=floor(ls), r_l=lS-p b_l and let J_l count
  i modulo p with A_(i+l)-A_i different from b_l. Put
  D=sum_(0<l<p) J_l-p(p-g)/2. Equivalently D counts unordered
  pairs with |h_i-h_j|>=1, twice for integral differences and
  once for the others. Write x_i=X_i/Q for the unique
  p-periodic rational solution of 2^g_i x_(i+1)=3x_i+1, in
  lowest terms with Q>0. Put M=max |X_i|, Y=log Q.
  (a) For all sufficiently large real L with log M<=L<=sqrt(p),
  Y<=2^(-12)L^(33/34) implies D>p^2 L^(-33/17).
  (b) For fixed B>0, D<=B p^(67/50) implies Y>>_B p^(33/100)
  for all sufficiently large p.
  (c) Write Q_l for the odd part of the reduced denominator of
  2^(A_(i+l)-A_i-b_l) x_(i+l)-x_i. It is independent of i.
  The mean of log(Q/Q_l) over 0<l<p is at most
  2(sqrt(1+2Y)-1). For Y>0 and 0<u<=1, at most O(p/(u^3 Y))
  lags have log Q_l<=(1-u)Y. At most 2/u such lags lie in
  any interval of length u^2 Y/4, also when counted by r_l
  inside such an interval with at most one lag per phase.
  (d) If g=1, let E={p h_i:0<=i<p}, R_j=card(E intersect (E+j)).
  Then sum_(1<=j<p)((p-j)^2-R_j^2)>>pD for large p. For
  0<l<p with lS=1 mod p one has h<=J_l. For every sufficiently
  large prime p, S=ceil(p log 3) admits at least (3/2)^k/p
  rotation classes with D of order p^(67/50), h=floor(p^(17/50)),
  and J_l of order k=floor(p^(67/100)) at this inverse lag.
  In all but a vanishing fraction of these classes, the cyclic
  binary word with ones at A_0,...,A_(p-1) in S bits has at
  least k/(4t) distinct length-t factors for t=floor(p^(1/3)).
  For infinitely many primes p at least (3/2)^k/p classes
  meet the same estimates for D, h and J_l, have all gaps
  in {1,2,3}, and have S distinct cyclic binary factors of
  length t. In these same classes, for every 0<j<p and every
  integer b, at least p^(2/3) starts i modulo p have
  A_(i+j)-A_i unequal to b.
  All implied constants are absolute unless indicated.
  [map: odd returns of shortcut T on rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15373_lag_excess_and_denominators

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|_proof]]: If both excess and denominator are small, the heights
concentrate and the mean gap approaches log base two of three.
Aligning translated windows then gives a polynomial value
incompatible with the proposed bounds.

[[theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/_index|evidence/]]: Test the tied excess, clipped run cost, and lag denominators on signed
rational laps, with separate examples of cancellation and isolated lifts.

***

**For a rational cycle of large least odd period $p$ with
mean gap strictly between one and two, total excess
$D\le Bp^{67/50}$ forces $\gg_B p^{33/100}$ bits in the
reduced denominator. The estimate applies to both signs.**

## Statement

Use binary $\log$ and natural $\ln$. The shortcut map $T$ takes
$x$ to $x/2$ for even $x$, and to $(3x+1)/2$ for odd $x$.
On rationals of odd denominator use parity of the numerator.
A gap counts steps of $T$ between successive odd sites.

Let $g_i$ be positive integers with least period $p>1$.
Write $A_0=0$, $A_{i+1}=A_i+g_i$ on the
periodic extension of the gaps. Assume $p<S=A_p<2p$. Set
$$
 s=S/p,\qquad g=\gcd(S,p),\qquad d=2^S-3^p .
$$
The periodic solution of $2^{g_i}x_{i+1}=3x_i+1$ has the form
$$
 x_i=\frac{X_i}{Q}=\frac{N_i}{d},\qquad
 N_i=\sum_{j=0}^{p-1}3^{p-1-j}2^{A_{i+j}-A_i},
$$
where $X_i/Q$ is in lowest terms with $Q>0$. Write $Y=\log Q$
and $M=\max_i|X_i|$. Both signs of $d$ are allowed. Define
$$
 h_i=A_i-is-\min_j(A_j-js),\qquad h=\lfloor\max_i h_i\rfloor .
$$
For a lag $0<\ell<p$ let $b_\ell=\lfloor\ell s\rfloor$ and
$r_\ell=\ell S-pb_\ell$. Count all $p$ starting positions in
$$
 J_\ell=\#\{i\bmod p:A_{i+\ell}-A_i\ne b_\ell\}.
$$
The total excess is
$$
 D=\sum_{\ell=1}^{p-1}J_\ell-\frac{p(p-g)}2 .
$$

Equivalently, count unordered pairs at height distance at
least one, twice for integral differences and once otherwise.

**(a) At a given numerator bound.** For all sufficiently large
real $L$ with $\log M\le L\le\sqrt p$,
$$
 Y\le 2^{-12}L^{33/34}\quad\Longrightarrow\quad
 D>p^2 L^{-33/17}.
$$

**(b) At a given period.** For each fixed $B>0$, uniformly as
$p\to\infty$,
$$
 D\le Bp^{67/50}\quad\Longrightarrow\quad
 Y\gg_B p^{33/100}.
$$

**(c) Denominators of differences.** Let $Q_\ell$ be the odd
part of the reduced denominator of
$$
 2^{A_{i+\ell}-A_i-b_\ell}x_{i+\ell}-x_i .
$$
It is independent of $i$, and
$$
 \frac1{p-1}\sum_{\ell=1}^{p-1}\log(Q/Q_\ell)
 \le 2\big(\sqrt{1+2Y}-1\big).
$$
For $Y>0$ and $0<u\le1$ the lags with $\log Q_\ell\le(1-u)Y$
number $O(p/(u^3Y))$. Any interval of length $u^2Y/4$ contains
at most $2/u$ of them. The same local bound holds for the number
of distinct phases $r_\ell$ of such lags in an interval of that
length.

**(d) Coprime totals.** Suppose $g=1$. Put $E=\{p h_i:0\le i<p\}$
and $R_j=|E\cap(E+j)|$. For large $p$ the restricted sum of
squares satisfies
$$
 B_*=\sum_{j=1}^{p-1}\big((p-j)^2-R_j^2\big)\gg pD .
$$
At the lag $\ell$ with $r_\ell=1$ we have $h\le J_\ell$.
For all sufficiently large primes $p$, take $S=\lceil p\log 3\rceil$
and $k=\lfloor p^{67/100}\rfloor$. At least $(3/2)^k/p$ rotation
classes at these totals satisfy
$$
 D\asymp p^{67/50},\qquad
 h=\lfloor p^{17/50}\rfloor,\qquad J_\ell\asymp k
$$
at that lag. Put $t=\lfloor p^{1/3}\rfloor$. Encode the gaps
as a cyclic binary word of length $S$ with ones at the
positions $A_0,\ldots,A_{p-1}$. All but a vanishing fraction
of these classes have at least $k/(4t)$ distinct length-$t$
factors.

For infinitely many primes $p$ at least $(3/2)^k/p$ rotation
classes at the same totals satisfy the displayed estimates for
$D,h,J_\ell$ and all three further conditions below.

- All gaps belong to $\{1,2,3\}$.
- All $S$ cyclic binary factors of length $t$ are distinct.
- For every $0<j<p$ and every integer $b$, at least $p^{2/3}$
  starts $i\bmod p$ have $A_{i+j}-A_i\ne b$.

The implied constants are absolute unless indicated.

## What it says

For the balanced gaps $g_i=\lfloor(i+1)s\rfloor-\lfloor is\rfloor$
we have $J_\ell=r_\ell$. Their sum gives the baseline in $D$,
including when phases repeat. For $Q=1$, part (b) gives
$D/p^{67/50}\to\infty$ as $p\to\infty$. In this case
part (a) also gives the following width estimate for fixed
$0<\epsilon<1/2$ and sufficiently large $p$.
$$
 h+p^\epsilon\le\sqrt p/4\quad\Longrightarrow\quad
 D\gg_\epsilon \frac{p^2}{(h+p^\epsilon)^{33/17}} .
$$

For positive integer cycles the
[[theory/g0_cycles/L15585_total_excess_of_gap_sums/_index|stronger total excess bound of L15585]]
gives $D\gg p^{3/2}/\sqrt{\log(2p)}$. Its rational estimates
require $|S-p\log 3|=O(\log(2p))$. Part (b) here uses only
$p<S<2p$.

For fixed $B>0$ and large $p$, when $D\le Bp^{67/50}$ each
rotation leaves $\gg_B p^{33/100}$ bits of denominator
after reducing $N_i/d$. For fixed $0<u\le1$, at most
$O_{B,u}(p^{67/100})$ lags lose at least
a fraction $u$ of those bits in (c). The mean fractional loss
is $O_B(p^{-33/200})$. When $g=1$, $B_*\le Bp^{117/50}$
also forces $Y\gg_B p^{33/100}$.

## What it does not give

No bound here precludes integer cycles with large excess.
The estimate on the sum over lags gives no comparable gain
at each separate lag. Both constructions in (d) give rational
returns. Neither establishes optimality of the exponents.

## What was on file and what is new

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013(i) gives the individual denominator formula]]
used in (c), with $q,Q$ there corresponding to $Q,Q_\ell$ here.
Its part (ii) bounds $J_\ell$ at each lag in terms of the
displacement range and denominator.
[[theory/g2_divergence/L14421_height_rises_and_gap_disagreements/_index|L14421(3)]]
gives a stronger individual bound
$\log Q_\ell\ge p\,2^{-O_A(\log p/\log\log p)}$ for fixed
$A>0$, large $p$, positive rational laps and $J_\ell\le A\log p$,
using
[[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_index|L14203]]
and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|Rhin's estimate in L328]].
Indeed choose a start $i$ with
$A_{i+\ell}-A_i=b_\ell$. The cumulative sums from $i$ and
$i+\ell$ disagree after $j$ gaps precisely when the lag sum
from $i+j$ differs from $b_\ell$. There are $J_\ell$ such
disagreements, and the site difference has denominator $Q_\ell$.

Here we compare the sum over lags with the full balanced
count. The proof locates many windows whose cumulative gaps
can differ only in a small common set of columns. The
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|repeat bound of L13575]]
uses two exactly matching prefixes or a match extending both
ways. In the first family in (d), a long run of unit gaps
already gives the stronger $Y\gg p^{17/50}$ by repetition.
In the second family the bound from (b) still applies, yet
the repeat estimate in L13575(1) and both lag estimates of
L15013 give no positive lower bound for $Y$. See Sections 8
and 9 of the proof. The number of nonzero coefficients for
the residue test of
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|L15356]]
grows like $k$ in the second family. The
[[research/g0_cycles/critical_product_spectrum|spectral argument for critical products]]
also combines many cuts. Its denominator estimates concern a
prescribed partition into two block types with bounds on the
slope errors. No such partition is required here.

**The search behind "new".** The repository search on 2026-12-26
covered the ledger, theory, research, and library Markdown for
sums of consecutive gaps, lag excess, lag denominators, the
baseline, the exponents, and references to L15013. The comparison
also covered the paper's section on sums of consecutive gaps.
No separate literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. A supplied working text
gave the excess argument under a slope restriction, a polynomial
estimate, a bound for the mean loss, the coprime comparison,
and the family. An anonymous reader reported checking those
arguments. The writer's and reader's models are unidentified,
and independence from each other and the card author is
unestablished. The card author rederived the arguments, removed
the slope restriction by truncating the logarithm from below,
and grouped prime powers by least spacing. A separate Astra
reader checked the excess argument, the truncation, and the
coprime comparison and sharpened the spacing bound to the mean
in (c). The card author rederived this bound. A further
Astra reader suggested counting factor lists, which the card
author used in Section 8. For the second family, another
Astra reader derived the construction in Section 9 and a
separate reader checked the counting and comparisons. The
card author rederived the argument. No independent
verification record or formal proof is filed.

**Dependency roles.** The proof is self-contained, including
the denominator identity and the estimate at a ratio of powers.
The links above are comparisons.

## How to verify

Read the [[theory/g0_cycles/L15373_lag_excess_and_denominators/_proof|counting and interpolation proof]].
The [[theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/_index|finite checks]]
test identities and examples. They do not establish the
asymptotic estimates. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/main.py
```

## Roadmap

To use (b) for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of other positive cycles]],
one would still have to rule out integer returns above the
excess threshold and handle the finite range before the
asymptotic bound applies.
