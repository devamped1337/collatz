---
name: theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids
desc: |
  At every cutoff on a growing ternary grid, odd starts
  outnumber or tie even starts after cancellation and a
  shift of positive mass. A relative estimate at each
  target gives the proportion of odd starts when the
  number of odd departures is small compared with time.
tags: []
sources: []
id: L15655
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. For integer p>=1,
  x=1,...,2^p, let J count odd departures in p steps. At
  each r=T^p(x)/3^J with reduced denominator N(r) let
  s_p(r) count odd starts minus even starts. Let S_p(t)
  sum s_p(r) over r<=t. For F_p(t) first cancel at each r,
  then shift positive mass to r+1/N(r) before summing.
  Put W(k)=ln ln(e^e k), f(k)=sqrt(W(k)) exp(sqrt(2 ln(3) W(k))).
  There is an absolute C such that F_p(t)=S_p(t)>=0 for
  t=n/3^m, integers m>=1, 0<=n<=3^m, p>=C m f(m).
  At any positive integer n prime to three let B and c
  count lists of j positive integer gaps a for which the
  successive replacements y -> (2^a y-1)/3 starting at
  y=n are integral, with sum of gaps at most p and exactly
  p respectively. For every fixed integer A>=1 there is
  C_A such that uniformly for j>=2, p>=C_A j f(j), and
  all such n, B>0 and c/B=(j/p)(1+O_A(1/p+(j/p)^A)).
  For n<3^j this is the odd-start proportion at n/3^j.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_proof|_proof]]: Estimate the last cost in a budget of inverse gaps. A
character sum controls long lists, and a two-gap count
gives a local estimate for short lists. Apply the atom
signs to the recursion for the cumulative sums.

[[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence/_index|evidence/]]: Compare forward counts with inverse lists and both
signed sums at finite cutoffs. Check the recursion,
the count for two gaps, and the primitive character
identity using exact arithmetic.

***

**The signed cumulative count is nonnegative at every
point of a growing ternary grid, even after shifting the
uncancelled positive mass one cell to the right.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$. For integers $p\ge1$
and $1\le x\le2^p$ let $J_p(x)$ count odd departures
in $p$ steps. At each distinct value
$r=T^p(x)/3^{J_p(x)}$ let $N(r)$ be its denominator in
lowest terms and let $s_p(r)$ count odd starts minus even
starts. Use $s_p^\pm(r)=\max(\pm s_p(r),0)$, taking
these parts after cancellation at each value. Put
$$
 S_p(t)=\sum_{r\le t}s_p(r),\qquad
 F_p(t)=\sum_{r+1/N(r)\le t}s_p^+(r)-\sum_{r\le t}s_p^-(r).
$$
For $k\ge1$ put
$$
 W(k)=\ln\ln(e^e k),\qquad
 f(k)=\sqrt{W(k)}\exp\big(\sqrt{2\ln3\,W(k)}\big).
$$
There is an absolute $C$ such that for integers $m\ge1$,
$0\le n\le3^m$, and $p\ge C m f(m)$,
$$
               F_p(n/3^m)=S_p(n/3^m)\ge0.                    \tag{1}
$$

For any positive integer $n$ prime to three, start at
$y=n$ and read a list of $j$ positive integer gaps $a$.
Each replacement $y\mapsto(2^a y-1)/3$ must give an
integer. Write $B_{p,j}(n)$ for the count with gap sum
at most $p$, and $c_{p,j}(n)$ for the count with sum
exactly $p$. For every fixed integer $A\ge1$ there is
$C_A$ such that uniformly for integers $j\ge2$,
$p\ge C_A j f(j)$, and all such $n$, we have $B_{p,j}(n)>0$
and
$$
 \frac{c_{p,j}(n)}{B_{p,j}(n)}
   =\frac jp\left(1+O_A\left(\frac1p+\left(\frac jp\right)^A\right)\right).
                                                               \tag{2}
$$
When $n<3^j$ this is the proportion of odd starts among
all starts at the atom $n/3^j$.

## What it says

The cutoff in (1) includes all atoms up to it, even those
with much larger denominators than $3^m$. At fixed depth
$j$ the signed mass at each reduced atom is eventually
negative. The proof uses these signs at earlier dates to
control the full cumulative sums. The factor $f(m)$ grows
more slowly than every fixed positive power of $\ln m$.

## What it does not give

For $j=1$ the exact cost has a parity obstruction, so (2)
starts at two. For example at target $1$ a single gap
must be even. Equality of the two sums can also fail
outside the range of (1). At $p=2$ and $t=1/3$ they
are $F_2(t)=0$ and $S_2(t)=1$. The proof gives no
order theorem for all dates and cutoffs. In particular,
it does not reach $m/p\to\ln2/\ln3$ or exclude escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759, part (a1)]]
bounds multiplicative characters for geometric gaps of
mean two.
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]]
treats entropy at fixed duration and replacement of
individual trits for gap densities in compact subintervals
of the stated ranges.
[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
controls frequencies of patterns in inverse words.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
gives exponential rates for fixed counts at positive
targets of subexponential size. Here (2) resolves one
specified bit, the initial parity, with relative error
uniform at small odd density and arbitrary unit targets.
Equation (1) compares the signed totals at every grid point.

**The search behind "new".** The targeted comparison on
2026-12-26 covered the ledger, related theory and research,
and library cards. Terms included ternary grids, signed
order, odd and even starts, normalized endpoints, geometric
gaps, multiplicative characters, and exact cost. The
comparison is local to the corpus. No outside literature
search was made.

## Standing

Proved, tier 0. The GPT-6 card author wrote the working
argument for (1) and (2), using a cumulative recursion and
a method of conditioning on the remaining gaps from other
working arguments. A separate GPT-6 reader working on
orbit rays, independent of the writers and the card author,
read the proofs of (1) and (2) in the working text,
including the recursion and the suffix argument. The card
author derived the full proof here. This version uses only
real weights at growing character depth and a shorter
coefficient estimate at polynomial length. The second
reading concerned the working text. No independent
verification record is filed.

**Dependency roles.** No prior claim or conditional
mathematical input is needed. The proof derives the
character sum and the count for two consecutive gaps.
It uses finite Fourier inversion, Taylor estimates,
and Stirling's formula.

## How to verify

Check the normalization in (9) of the [proof](_proof.md),
then the two coefficient errors in (14). In (17) the
change of mean cancels the linear cost of undoing the
weight on a prefix. Check the strict inequality at the
right edge of the interval in (20) before using (21).
The [[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/evidence/_index|finite checks]]
compare inverse counts with forward iteration, test the
signed recursion, and evaluate the character identity
exactly at small depths.

## Roadmap

The grid estimate leaves open the ordinary and shifted
signs for general cutoffs when grid depth is proportional
to the number of steps.
