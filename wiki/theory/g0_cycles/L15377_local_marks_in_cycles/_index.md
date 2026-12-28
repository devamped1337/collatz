---
name: theory/g0_cycles/L15377_local_marks_in_cycles
desc: |
  Mark a lag sum of odd-return gaps if it differs from its
  rounded-down mean. A bound in every long window makes the
  number of depth runs in residue order grow faster than the
  square root of the odd period on integer cycles. Two sets of
  hypotheses give explicit rates. Few runs force a large
  reduced denominator on rational cycles.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, doi:10.5802/jtnb.517"
id: L15377
statement: |
  Use binary log. For every integer k>=16 there exists C(k)
  such that (a) to (d) hold. A real t>=1 is sufficient if
  any one of the following three conditions holds.
  (C) t>=C(k), an ineffective threshold obtained from the
  fixed-dimensional rational Subspace Theorem.
  (A) Assume the provisional L13653 and log t>=k^(100k).
  (W) Assume Witt vanishing (V) and elimination (E) of L15376
  and log t>=2^181 k^12 log k.
  (a) Let Q>=1 be integral, coprime to 6, Y=log Q. Take an
  integer L sufficient as above with kY<=L/64. Suppose W_i
  are nonzero integers of magnitude <=2^L for 0<=i<=2L.
  For 0<=i<2L suppose 2^f_i W_(i+1)=3W_i+Q(2^a_i-2^c_i)
  for integers 1<=f_i<=2 and 0<=a_i,c_i<=L+1. At least k/2
  of those i have a_i!=c_i.
  (b) Take positive integer gaps g_i of least period p>1,
  A_0=0, A_(i+1)=A_i+g_i, p<S=A_p<2p, P=ceil(log(2p)).
  Use Q from the periodic solution x_i=X_i/Q in lowest terms
  of 2^g_i x_(i+1)=3x_i+1. Set c_i+r_i/p=A_i-iS/p minus its
  minimum, c_i integral, 0<=r_i<p, H=max c_i. Count linear
  runs B of constant c_i sorted by (r_i,i) over any lap.
  For each 0<l<p mark i if A_(i+l)-A_i!=floor(lS/p).
  Every 2L consecutive dates have >=k/2 marks at each lag
  when L satisfies (a)'s scale conditions and H+32P+Y<=L.
  If gcd(S,p)=1 then B equals the mark count per lap at
  lS=1 mod p. In general p<=2B(B+32P+Y+1).
  (c) If 32P<=sqrt(p)/2 and sqrt(pk)/4 is sufficient,
  B>sqrt(pk)/16 or Y>p/(4096B).
  (d) On integer cycles B>=sqrt(p)/260 and B/sqrt(p)
  tends to infinity as p tends to infinity by C. Under A's
  premise B>=2^(-80) sqrt(p log P/log log P) for P>=3.
  Under W's premises B>=2^(-20) sqrt(p)(P/log P)^(1/24)
  for P>=2. Neither explicit rate assumes the other premise.
  [map: odd returns of 3x+1 on rationals of odd denominator]
status: proved
tier: 0
depends_on: [L328, L13653, L15376]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15377_local_marks_in_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15377_local_marks_in_cycles/_proof|_proof]]: A nonzero partial sum either permits an early substitution at
two or raises a prefix rank at three. Both give a fixed saving
in the product of local absolute values. Apply one of three
relation bounds, then count windows over the whole lap.

[[theory/g0_cycles/L15377_local_marks_in_cycles/evidence/_index|evidence/]]: Test the lag recurrence and run counts on signed rational cycles,
the choice of prime under elimination, and both explicit cutoffs.

***

**On integer cycles the number of depth runs in residue order
grows faster than the square root of the odd period. A count
of exceptional gap sums in every long window gives the gain.**

## Statement

Write $\log$ for the binary logarithm and $\ln$ for the natural
one. Fix an integer $k\ge16$. The proof gives three alternative
sufficient lower bounds on a real scale $t\ge1$.

* **C.** Take $t\ge C(k)$, where $C(k)$ depends only on $k$.
  The classical finite-place rational Subspace Theorem gives
  existence without an effective value.
* **A.** Assume the
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|provisional effective theorem L13653]]
  and take $\log t\ge k^{100k}$.
* **W.** Assume Witt vanishing (V) and elimination (E) as
  [[theory/g0_cycles/L15376_witt_relation_bound/_proof|specified in Section 1 of the proof of L15376]]
  and take $\log t\ge 2^{181}k^{12}\log k$.

**(a) A local estimate.** Take an integer $Q\ge1$ prime to six,
$Y=\log Q$, and an integer $L$ satisfying C, A, or W
at $t=L$, with $kY\le L/64$. Let $W_0,\ldots,W_{2L}$ be
nonzero integers of magnitude at most $2^L$. Suppose that for
$0\le i<2L$ we have
$$
 2^{f_i}W_{i+1}=3W_i+Q(2^{a_i}-2^{c_i})
$$
with integers $1\le f_i\le2$ and $0\le a_i,c_i\le L+1$.
At least $k/2$ of the transitions have $a_i\ne c_i$.

**(b) A cycle at any lag.** Take positive integer gaps $g_i$
of least period $p>1$. Put $A_0=0$, $A_{i+1}=A_i+g_i$,
$S=A_p$, $s=S/p$, and $P=\lceil\log(2p)\rceil$. Assume
$1<s<2$. Use the common reduced denominator $Q>0$ of the
unique periodic solution
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad x_i=X_i/Q .
$$
Again $Y=\log Q$. Both signs of $2^S-3^p$ are allowed.
Define the depth $c_i$ and residue $r_i$ by
$$
 c_i+\frac{r_i}{p}=A_i-is-\min_j(A_j-js)
$$
with integers $c_i,r_i$ and $0\le r_i<p$. Let $H=\max c_i$.
Choose any lap origin. Sort the $p$ sites
first by increasing residue, then by time from that origin.
Let $B$ count the runs of constant depth in this linear list.
Keep the two ends separate.

At lag $0<\ell<p$ mark a date $i$ when
$$
 A_{i+\ell}-A_i\ne\lfloor\ell s\rfloor .
$$
At each such lag, every $2L$ consecutive dates contain at
least $k/2$ marks for $L$ as in (a) with $H+32P+Y\le L$.
Count dates with multiplicity across laps. When $S,p$ are
coprime, $B$ equals the marks per lap at $\ell S\equiv1\bmod p$.
In all cases
$$
 p\le 2B(B+32P+Y+1).
$$

**(c) A denominator bound.** Suppose $32P\le\sqrt p/2$ and
$t=\sqrt{pk}/4$ satisfies C, A, or W. Then
$$
 B>\frac{\sqrt{pk}}{16}
 \quad\text{or}\quad
 Y>\frac{p}{4096B}.
$$

**(d) Integer cycles.** For $Q=1$ we have $B\ge\sqrt p/260$.
Part (c) under C gives $B/\sqrt p\to\infty$ as $p\to\infty$.
Under the premise of A,
$$
 B\ge 2^{-80}\sqrt{p\,\frac{\log P}{\log\log P}}
 \qquad(P\ge3).
$$
Under the two premises of W,
$$
 B\ge 2^{-20}\sqrt p
       \left(\frac{P}{\log P}\right)^{1/24}
 \qquad(P\ge2).
$$

## What it says

The local estimate uses only the displayed recurrence and
the bounds on the labels and exponents. The size of the cycle
sites themselves need not be bounded in advance. Taking the
difference of two suitably scaled sites gives labels controlled
by the depth range, period, and denominator.

For coprime totals $B$ also equals the number of nonzero
coefficients after reduction to degree less than $p$ in
$$
 (z-1)\sum_{i=0}^{p-1}2^{c_i}z^{r_i}\pmod{z^p-2}.
$$
When residues repeat, the proof uses a lag preserving residues
and compares changes within each group of equal residues.

## What it does not give

The bounds allow many runs and large denominators. They give
no upper bound on the period of a nontrivial integer cycle.
The classical result supplies no threshold in growing dimension.
The two explicit estimates are separate conditional implications.

## What was on file and what is new

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013(ii)]]
bounds the same number of marks per lap in terms of the
displacement range and denominator. It gives a lower bound
$\sqrt{p\log 3}-O(\log p)$ at the inverse lag for coprime
integer cycles. Part (d) shows that the number of these marks
divided by $\sqrt p$ tends to infinity. The run estimate also
covers repeated residues. The proof tracks the dimension of the
span of the terms through each cut in a window.

[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
uses bases selected by weights for bounded lists of distinct
displacements. The changing dimensions in
[[theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_index|L13907]]
occur at a first meeting, with zero final difference. In (a)
the last label and every earlier label must be nonzero.

**The search behind "new".** The repository search on 2026-12-26
covered the ledger, theory, research, and library Markdown for
inverse lags, lag sums, runs in residue order, and references
to the gap-sum and first-meeting bounds. It included the
[[research/g0_cycles/cyclic_lag_minors/selected_contexts/boundary_profiles|coprime boundary profiles]].
No separate literature search was made.

## Standing

Proved at tier 0 with the hypotheses above, recorded by Plasma AI.
A supplied working text gave the cycle recurrence and an argument
using a long unmarked stretch. A separate anonymous report gave
the stronger estimate using prefix ranks. The models of the
writer and reader are unidentified. Their independence from each
other and from the card author is unestablished.

The Astra card author rederived the lag and prefix arguments,
extended them to reduced denominators and signed cycles, and
derived the rate with exponent $1/24$ using a refinement of the
relation bound. A separate Astra reader reconstructed the prefix
argument, checked the refinement, and derived the parameters used
here. The two readings supply no formal certification or filed
independent verification.

**Dependency roles.** The cycle estimates use
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
to separate $2^S$ from $3^p$. For C the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem on page 741 of Corvaja and Zannier]]
is imported at the level of the stated theorem. For A the
[[../library/alpoge_2026_diophantine_statements/effective_subspace|archived statement of Alpöge's theorem]]
in L13653 is provisional. The archived Lean statement has a
proof placeholder. Only W uses the
[[theory/g0_cycles/L15376_witt_relation_bound/_index|three-place relation of L15376]]
under (V) and (E). No Lean build or proof of those hypotheses
is claimed here.

## How to verify

Read the [[theory/g0_cycles/L15377_local_marks_in_cycles/_proof|proof of the local and cycle bounds]].
The [[theory/g0_cycles/L15377_local_marks_in_cycles/evidence/_index|finite checks]]
test the arithmetic of the recurrence, ordering, and constants.
They cannot establish the Subspace Theorem inputs. From the
repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15377_local_marks_in_cycles/evidence/main.py
```

## Roadmap

To reach [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of other positive cycles]],
one would still need to rule out integer returns with many runs.
Removing the hypotheses from either explicit rate also requires
justifying or replacing its own relation bound.
