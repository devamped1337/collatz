---
name: theory/g2_divergence/L15340_rank_at_a_first_peak
desc: |
  At a first peak of log height H the even-count powers
  require order greater than 9H/20 after a large rise, and
  greater than H/2 for a late peak. A supporting line gives
  a separate determinant when the peak has room to its right.
tags: []
sources: []
id: L15340
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Set x_i=T^i x, H_i=log_2(4x_i+1), H=max_(0<=i<=N) H_i.
  Let s be the first date of this maximum, E_i the number of
  even departures before i and U_i=3^E_i. Let R_N be the least
  m for which (U_(j+i))_(0<=j<N-m,0<=i<=m) has a nonzero
  rational kernel vector. Put H_* = min_(0<=i<=s) H_i.
  If H>=555556 and H_*<=H/100 then R_N>=R_s>9H/20.
  If H>=500000 and s>=9H then R_N>=R_s>H/2.
  Along any family with H tending to infinity, H_0=o(H)
  and N-s>=H/log_2(3/2), R_N>=(1/log_2(3/2)-o(1))H.
  On a fixed escape, if the running maximum H is asymptotic
  to b N^u with b>0 and 0<u<1 then R_N~N/2. If instead it is
  asymptotic to b(log_2 N)^u with b,u>0 then R_N=N^(1-o(1)).
  If x is odd and log_2 x_j=o(j) on escape, with t_i the
  successive odd dates from zero, infinitely many p give
  nonsingular leading squares simultaneously on 2^(t_i-i)
  and U_i, of orders p+1 and t_p+2 respectively.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T02:57:51Z
updated: 2026-12-26T05:02:01Z
---

# theory/g2_divergence/L15340_rank_at_a_first_peak

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15340_rank_at_a_first_peak/_proof|_proof]]: Complementary minors at two radii and a divisible
integer evaluation constrain the same polynomial. A bound
on its circle values gives the first-peak estimate. A tilted
maximum gives a separate valuation formula.

[[theory/g2_divergence/L15340_rank_at_a_first_peak/evidence/_index|evidence/]]: Rational bounds for two tests at a first peak.
Additional small determinants check the exposure formula
and illustrate why the pivot must be chosen carefully.

***

**A first high peak forces a long recurrence for the powers
of three given by the even counts, already on the list ending
just before the peak.**

## Statement

Let $x_i=T^i x$ for a positive integer $x$, where
$T(2v)=v$, $T(2v+1)=3v+2$. Put
$$
 E_i=\#\{0\le j<i:x_j\text{ even}\},\qquad U_i=3^{E_i},
 \qquad H_i=\log_2(4x_i+1).
$$
Write $H=H(N)=\max_{0\le i\le N} H_i$ and let $s$ be the
**first** date of the maximum. Write $R_N$ for the least
$m\ge0$ admitting a nonzero polynomial $P$ of degree at most
$m$ over the rationals with
$$
 \sum_{i=0}^m P_i U_{j+i}=0\qquad(0\le j<N-m).
$$
Zero coefficients at either end are allowed. This is a
condition on $U_0,\ldots,U_{N-1}$. Real coefficients give
the same test. Set $\beta=\log_2(3/2)$.

1. Put $H_*=\min_{0\le i\le s}H_i$. There are two tests.
   $$
    \begin{aligned}
     H\ge555556,\ H_*\le H/100&\implies R_N\ge R_s>9H/20,\\
     H\ge500000,\ s\ge9H&\implies R_N\ge R_s>H/2.
    \end{aligned}
   $$
   Equivalently, for $m=\lfloor9H/20\rfloor$ or
   $\lfloor H/2\rfloor$, respectively, the first $m+1$
   Hankel columns are independent on $s-m$ rows.
2. Along every family with $H\to\infty$, $H_0=o(H)$
   and $N-s\ge H/\beta$ we have $R_N\ge(1/\beta-o(1))H$.
3. On a fixed escape the first conclusion always applies for
   large $N$. If $H(N)\sim bN^u$, $b>0$, $0<u<1$, then
   $R_N\sim N/2$. If $H(N)\sim b(\log_2 N)^u$, $b,u>0$,
   then $\log R_N/\log N\to1$.

### Simultaneous squares on an escape

Suppose also that $x$ is odd. Let $t_i$ be its successive
odd departure dates, starting at $t_0=0$, and put
$D_i=t_i-i$, $G_i=2^{D_i}$. On a fixed escape with
$\log_2 x_j=o(j)$ there are infinitely many $p$ at which
both leading determinants are nonzero. More precisely,
putting $k=t_p+2$, one has
$$
 \begin{aligned}
 v_2\!\left(\det(G_{i+j})_{0\le i,j\le p}\right)&=(p+1)D_p,\\
 v_3\!\left(\det(U_{i+j})_{0\le i,j<k}\right)&=kD_p .
 \end{aligned}
$$
The first valuation also holds on replacing $G_i$ by
$G_i x_{t_i}$, the second on replacing $U_j$ by $U_j x_j$.
These lists use the same odd departures as the expansion
in [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]] and the outgoing powers of
[[theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/_index|L15345]], now without a prescribed block pattern.

## What it says

The last matrix entry for either test is $U_{s-1}$, while
the proof also uses the actual state $x_s$. No continuation
past the peak is needed. The late test has no entry condition.
Parts 2 and 3 use room on both
sides of a maximum after subtracting a line. They exploit a
determinant with only one term of smallest valuation.

A first peak can be followed by repeated states. Distinctness
through the first peak is automatic. Replacing $U_i$ by
$3^{-J_i}$ for the number $J_i=i-E_i$ of odd departures
preserves the rank by row and column scaling.

## What it does not give

A large height alone does not suffice for part 1. From
$x=2^s-1$ the first $s$ departures are odd, the states grow
through $s$ and the list consists of ones. The proof gives no
upper bound conflicting with the required rank on an escape.
Neither growth law in part 3 is assumed to describe all escapes.

## What was on file and what is new

[[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_index|L14368]] bounds the rank from the initial height and
gives a nearly full square under regular local growth.
[[theory/g2_divergence/L14094_quadratic_gaps_between_nonzero_hankel_orders/_index|L14094]] uses gaps between nonsingular orders and
[[theory/g2_divergence/L1011_full_tape_primitive_seed_hankel/_index|L1011]] relates determinants to primitive seed forms.
The estimate here is on the prefix up to the first maximum,
regardless of the durations of its low and high parts.
The proof uses two radii for the same relation, a power of
three in a complementary minor and a polynomial multiplier
chosen after an exact divisibility test. The supporting-line
argument uses just one strictly exposed index. The bounds on
$R_N$ in part 3 require regularity only of the running maximum.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library and pending changes were searched for even
counts, first peaks, exposed indices, primitive determinants,
recurrence order and growth of the largest site. The comparison
is internal to this corpus. No outside priority is asserted.

## Standing

Recorded at tier 0. A working review of plateau recurrences
proposed a first-peak bound with constant $1/3$. Separate Astra
writers developed the complementary minor estimates, the
supporting line, the two finite tests and the simplification
to three circles. A further reader found the simultaneous
determinants on the two lists. Other Astra readers examined the arguments
independently of those writers and the card's author.
The author combined the proofs and adapted the rational
certificates. The program checks the numerical comparisons
and small determinant examples. No independent verification
record is filed.

**Dependency roles.** The argument is given in full. The listed
claims and [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|the companion proof for plateaus]] locate
related determinant methods.

## How to verify

In the [[theory/g2_divergence/L15340_rank_at_a_first_peak/_proof|proof]] check the earliest minimizing index in
the shifted minor, the two ends of the reversed relation and
the signs of the moment terms in (6). The
[[theory/g2_divergence/L15340_rank_at_a_first_peak/evidence/_index|rational calculation]]
covers all parameter intervals including the unbounded one.
Section 7 gives the supporting-line proof separately.

## Roadmap

A missing step for an exclusion by this method is an upper
bound for recurrence order along a sequence of large peaks.
A terminal peak is outside the fitted list. Earlier exposed
dates can still yield nontrivial squares. For instance from
$x=27$ the peak through date five is $71$ at date five,
while the fitted list $1,1,1,3,3$ has a leading determinant
of order three equal to $-4$. The all-odd example shows why
one cannot count on a growing order from this test alone.
