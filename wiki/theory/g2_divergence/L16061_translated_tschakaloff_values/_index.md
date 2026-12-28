---
name: theory/g2_divergence/L16061_translated_tschakaloff_values
desc: |
  A determinant with repeated homogeneous columns gives polynomial
  measures for translated Tschakaloff values. It excludes rational
  starts on ramps with up to seven phases of arbitrary periodic
  spacers, and with more phases for some repeated words.
tags: []
sources: []
id: L16061
statement: |
  Fix a prime p with v_p(p)=1, nonzero rationals q,z with M=-v_p(q)>0,
  and an integer L>=1. Put lambda=log_p H(q)/M, where rational height
  is the larger absolute reduced numerator or denominator. Write
  T_Q(t)=sum_(j>=0) t^j Q^(-j(j+1)/2) and Y_r=T_(q^L)(z/q^r)
  in Q_p for 0<=r<L. Under any row below, 1 and the Y_r are
  Q-linearly independent. For every nonzero integer vector of
  sufficiently large maximum absolute entry H, its linear form in
  that list has v_p less than J log_p H. In the same sense use
  F log_p H for forms in 1 and any fixed rational affine combination
  of the Y_r with at least one nonzero Y coefficient.
  (i) If lambda<=1+16/(8 sqrt(L)+11), use J=10(L+1)^2 and F=J/sqrt(L).
  (ii) At L=2,3,4,5,6,7 respectively and lambda<=8/5 use
  J=15,27,47,86,201,4761 respectively and F=J. If lambda<=4701/2966,
  one may use F=10,15,23,36,67,241 respectively.
  On Z_2 take the shortcut with even step x/2 and odd step (3x+c)/2
  for any odd integer c. Fix a nonempty binary U and finite binary V_j,
  possibly empty, with V_(j+L)=V_j. Take positive integer d_j with
  d_(j+L)=d_j+k for all j>=0 and a fixed positive integer k.
  Prepend any finite parity word to the concatenation of U^d_j V_j.
  Apply either row with lambda=max(1,number of ones in U times
  log_2(3)/length of U). Unless all V_j are powers of the shortest
  root of U, the unique parity start is irrational and matching
  l initial parities by a rational of odd denominator requires
  height greater than 2^(l/F) for all sufficiently large l.
  In the exception the start is rational. Thresholds may depend
  on all fixed data. [map: shortcut with odd offset]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16061_translated_tschakaloff_values

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16061_translated_tschakaloff_values/_proof|_proof]]: Duplicate homogeneous columns at the upper end of a mixed
determinant. An exposed minimum gives the exact order.
Filtering and divisibility at roots of unity reduce the
degree available for a nonzero integer evaluation.

[[theory/g2_divergence/L16061_translated_tschakaloff_values/evidence/_index|evidence/]]: Integrate quadratic costs exactly, compare the least product
with direct rational determinants, and invert two periods of
parity blocks with signed offsets.

***

**No rational orbit can follow odd runs whose lengths increase
by a fixed amount every seven runs and whose intervening positive
gaps repeat every seven runs.**

## Statement

Fix a prime $p$ with $v_p(p)=1$, nonzero rationals $q,z$ with
$M=-v_p(q)>0$, and an integer $L\ge1$. For a rational, $H$ denotes
the larger absolute reduced numerator or denominator. Put
$$
 \lambda=\frac{\log_p H(q)}M,\qquad
 T_Q(t)=\sum_{j\ge0}t^jQ^{-j(j+1)/2},\qquad
 Y_r=T_{q^L}(z/q^r)\quad(0\le r<L).
$$
These series converge in $\mathbb Q_p$. In either range below,
$1,Y_0,\ldots,Y_{L-1}$ are linearly independent over $\mathbb Q$.
For any nonzero integer vector of sufficiently large maximum
absolute entry $H$, its linear form in the list has order
strictly below $J\log_p H$. Use the bound $F\log_p H$ for
forms in $1$ and a fixed rational affine combination of the $Y_r$
with at least one nonzero $Y_r$ coefficient.

**(i)** For every $L$ one can take
$$
 \lambda\le1+\frac{16}{8\sqrt L+11},\qquad
 J=10(L+1)^2,\qquad F=J/\sqrt L.
$$

**(ii)** For $\lambda\le8/5$ use the first row of bounds below
with $F=J$. For $\lambda\le4701/2966$ the second row gives
smaller $F$.
$$
\begin{array}{c|rrrrrr}
 L&2&3&4&5&6&7\\ \hline
 J&15&27&47&86&201&4761\\
 F\ \text{at the smaller endpoint}&10&15&23&36&67&241
\end{array}
$$

**Parity words.** Take any odd integer $c$. On $\mathbb Z_2$
use $x/2$ on even $x$ and $(3x+c)/2$ on odd $x$. Fix a nonempty
binary word $U$. Let the finite words $V_j$, possibly empty, and
positive integers $d_j$ satisfy
$$
 V_{j+L}=V_j,\qquad d_{j+L}=d_j+k\qquad(j\ge0)
$$
for a fixed integer $k\ge1$. After any fixed finite prefix take
the infinite word
$$
             U^{d_0} V_0\, U^{d_1} V_1\, U^{d_2} V_2\cdots .
$$
Write $o(U)$ for the number of ones. Use either range with
$\lambda=\max(1,o(U)\log_2(3)/|U|)$. If at least one $V_j$ is
outside the powers of the shortest word whose power is $U$, the
unique start is irrational. For all sufficiently large $\ell$,
a rational of odd denominator matching $\ell$ initial parities
has height greater than $2^{\ell/F}$. If every spacer is such
a power, including power zero, the start is rational. All
thresholds may depend on the fixed data.

## What it says

For $U=1$, $\lambda=\log_2 3<4701/2966$.
Taking $V_j=0^{g_j}$ with arbitrary positive periodic gaps
gives the run result for every $L$ through seven. The lengths
may decrease within each period. With $U=110$ and $V_j=101$,
(i) works through $L=1151$. The same holds on exchanging the
two words. This gives a family of exclusions in
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|the two-word problem L9960]].

## What it does not give

The ranges are sufficient. They do not cover $L=8$ for $U=1$.
No claim is made for arbitrary growth of the run lengths, arbitrary
spacer sequences, or all words in L9960.

## What was on file and what is new

[[theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_index|L14482]]
gives a stronger measure for one ordinary ramp.
[[theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/_index|L14515]]
covers more general sets of arguments and gives the two-phase
application.
[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541]]
handles periodic perturbations of one fast ramp through period
three, with explicit finite bounds.
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593]]
treats the single quadratic progression of exceptional blocks.
Here the arguments lie on consecutive translates by $q^{-1}$.
The determinant uses this restriction to duplicate selected
homogeneous columns and reduce its degree at both ends.

The comparison covered the claim ledger under Tschakaloff,
periodic ramps, and two-block exclusions, the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/_index|mixed determinant estimates for slow ramps]],
and the library statement of
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Rochev's Theorem 1.1]].
For example, its condition (1.13) at $P(y)=y$, base $q^L$,
$m=s=L$, and all multiplicities one, requires
$\lambda<1+O(1/L)$ as $L$ grows. Indeed both corrections
$\alpha,\gamma$ to $2/3$ there are $O(1/L)$ by (1.9)–(1.11).
The range in (i) allows an excess of order $1/\sqrt L$.
This is a comparison of sufficient conditions.

## Standing

The statement and determinant method come from project working
arguments on translated series. The card author (GPT-6) read those
arguments and derived the proof here, including the joint cost
at roots of unity, uniformity in the coefficients, and transfer
to parity words. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof establishes the determinant
bounds and the parity expansion directly. The comparisons above
supply no premise.

## How to verify

In [the proof](_proof.md), check that all minima giving the exact
order occur together. Check the opposite row assignments for the
upper and lower degrees, then the count of distinct row and column
patterns in the particular minor. In the last step only the
unduplicated columns can contribute a variable denominator.
[The finite checks](evidence/_index.md) test the constants,
determinant orders, and parity formula.

## Roadmap

The stated ranges are closed. Extending the odd-run exclusion to
all fixed periods would require an estimate valid at $\log_2 3$
independently of $L$.
