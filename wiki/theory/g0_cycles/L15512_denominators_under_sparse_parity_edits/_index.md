---
name: theory/g0_cycles/L15512_denominators_under_sparse_parity_edits
desc: |
  In a least parity word of length n with a diverging but
  sublinear minority count d, the log denominator divided by
  n/d tends to infinity. For sparse edits to a fixed word the
  same conclusion holds under a one-sided tiling condition.
  At small denominators there are restrictions on the odd count
  and an exact expression along a subsequence.
tags: []
sources: []
id: L15512
statement: |
  Write k(W) for the number of ones in a binary word. Take primitive
  departure words W (no proper power) of length n tending to infinity
  for T on rationals of odd denominator, either sign. Put k=k(W),
  x_W=(sum_(i:W_i=1) 2^i 3^(number of later ones))/(2^n-3^k)
  with indices from zero and b its reduced positive denominator.
  Use natural logs. Fix any nonempty binary B. Minimize unit-cost
  single-letter insertions, deletions, and substitutions from a
  rotation of W to B^j, j>=0, calling the minimum d_B. For d_B=o(n)
  one has log b >>_B n/(1+d_B).
  Assume for the remaining claims the finite-place rational Subspace
  Theorem in dimension at least two, Levin Theorem 3.2 outside S,
  and Evertse-Schlickewei-Schmidt Theorem 1.1. For d=min(k,n-k)
  tending to infinity with d=o(n), d log b/n tends to infinity.
  For all primitive W, (d+log b)/sqrt(n) tends to infinity.
  Suppose d_B tends to infinity with d_B=o(n), N*=n/d_B and
  log b=O(N*). Put Delta=|B|k-k(B)n. Along indices with Delta
  nonzero, |Delta|/N* tends to infinity. No infinite subsequence
  has circular tilings by B and O(d_B) other tiles from a fixed
  finite list of nonempty words all of odd fraction strictly above
  that of B or all strictly below. Put r=3^(k(B))/2^|B| and
  q=min(r,1/r)^(1/gcd(|B|,k(B))). On some subsequence rotations W'
  give x_(W')-x_B=sum_i c_i q^(s_i) + sum_j c'_j q^(s'_j)/(1-q^(V_j))
  with fixed term counts and nonzero rational coefficients, integral
  s_i,s'_j=O(N*), positive integers V_j comparable with N*, and at
  least two distinct V_j in the constructed decomposition.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15512_denominators_under_sparse_parity_edits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|_proof]]: Use a tiling to put both signs under one contracting
recurrence. The two counting bounds give exact translation
relations. Comparing their poles at distant cuts forces
zero transverse slope and excludes one-sided changes.

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|directions]]: A rational Laurent series with linearly growing support
splits into finitely many shifted univariate series. On
an extreme ray every layer with a pole has a positive
lower density independent of the pole orders.

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence/_index|evidence/]]: Exact orbit, orientation, and constant-term tests for
every circular tile interval of five finite families.
Cases with cancellation test the need to choose the tiling.

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|poles]]: At cuts separated by order sN², comparison modulo a pole
reduces the logarithmic heights to order N for fixed s.
A finite-rank unit equation makes the error in comparing
slopes independent of s.

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|returns]]: Control coefficient heights to remove multiple poles.
A common step then repeats a state inside one lap. Zero
transverse slopes constrain both the exceptional tiles
and the discrepancy over a full lap.

[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations|translations]]: A common denominator makes a gap in a finite linear
combination of translated defect sums propagate in both
directions. A dimension count then yields a rational series
on a lattice of finite rank.

***

**A rational cycle with few steps of one parity needs a large
denominator. When that count grows, a single long constant run
underestimates the necessary logarithmic size by an unbounded factor.**

## Statement

Use natural logarithms and the shortcut map on rationals of odd
denominator. On a reduced fraction $x$ it acts by $x/2$ for even
numerator and $(3x+1)/2$ for odd numerator. A nonempty binary word
$W$ records the departure parities. Write $n=|W|$, $k=k(W)$ for
its number of ones, and
$$
 C(W)=\sum_{i:W_i=1}2^i3^{\sum_{j>i} W_j},\qquad
 x_W=\frac{C(W)}{2^n-3^k},\qquad
 b(W)=\operatorname{den}(x_W)
$$
with indices starting at zero and positive reduced denominator.
Write $b=b(W)$. Take primitive words, meaning words that are no
proper power, with $n\to\infty$. This makes $n$ the least period
of $x_W$. Allow either sign.

Assume the finite-place rational Subspace Theorem, the finite-rank
unit equation theorem of Evertse, Schlickewei, and Schmidt, and
Levin's gcd theorem outside a finite set of places, as specified
under Standing. The elementary lower bound below for all edit
distances $o(n)$ needs none of these inputs.

### Minority parity

Put $d=\min(k,n-k)$. For each fixed bound on $d$ we have
$\log b\gg n$ with a constant depending on that bound. Also
$$
 \frac{d\log b}{n}\longrightarrow\infty
       \quad(d\to\infty,\ d=o(n)),\qquad
 \frac{d+\log b}{\sqrt n}\longrightarrow\infty
       \quad\text{without restrictions on }d.
$$

### Comparison with any fixed periodic word

Fix a nonempty binary word $B$. Write $d_B=d_B(W)$ for the
least cost of turning a rotation of $W$ into $B^j$ for any
integer $j\ge0$, charging one per substitution, insertion, or
deletion of one letter. Put
$$
 \Delta_B=|B|k-k(B)n,\qquad g=\gcd(|B|,k(B)),\qquad
 r_B=\frac{3^{k(B)}}{2^{|B|}},\qquad
 q=\min(r_B,r_B^{-1})^{1/g}.
$$
In particular $q$ is rational and $0<q<1$. If $d_B=o(n)$ then
$\log b\gg_B n/(1+d_B)$.

Suppose now $d_B\to\infty$, $d_B=o(n)$, and for $N_*=n/d_B$
we have $\log b=O(N_*)$.

1. On the indices where $\Delta_B\ne0$ we have
   $|\Delta_B|/N_*\to\infty$.
2. No infinite subsequence admits circular tilings by copies of
   $B$ and $O(d_B)$ other tiles from a fixed finite list of nonempty
   words, with all other tiles having proportion of ones strictly
   above $k(B)/|B|$ or all strictly below it.
3. Along a subsequence there are rotations $W'$ giving
$$
 x_{W'}-x_B
   =\sum_i c_i q^{s_i}
    +\sum_j\frac{c'_j q^{s'_j}}{1-q^{V_j}}.                    \tag{1}
$$
The numbers of terms and the nonzero rational coefficients are
fixed on this subsequence. The exponents are integers with
$|s_i|,|s'_j|=O(N_*)$ and $V_j\asymp N_*$ positive. At least
two of the steps $V_j$ in the construction are distinct for all
sufficiently large indices.

## What it says

A single edit changes $\Delta_B$ by at most $|B|$. In the
diverging sparse regime, if $0<|\Delta_B|=O(N_*)$ then
$\log b/N_*\to\infty$, by applying part 1 to any putative bounded
subsequence. In particular this holds at every unequal odd
proportion if $d_B=O(\sqrt n)$ and $d_B\to\infty$. The one-sided
hypothesis in part 2 allows any sublinear distance tending to
infinity. Taking $B=0$ or $B=1$ there gives the minority result.

## What it does not give

The proof gives no rate for the diverging ratio. It leaves
unrestricted large discrepancies outside part 2 untreated.
The [[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|examples with two independent changes]]
show why one cannot drop the condition on the discrepancy in
the first consequence above. Part 3 makes no claim about every
numerical expression of the chosen rational. No result here
excludes long positive integer cycles with odd proportion near
$\log_3 2$.

## What was on file and what is new

[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]]
bounds a fraction of the logarithm of the whole determinant at
fixed count of maximal odd runs, with sharper coefficients at
four runs in
[[theory/g0_cycles/L14096_sharp_denominators_for_four_primitive_circuits/_index|L14096]].
This covers bounded minority counts. The growing counts here
require control independent of the number of runs.
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
and [[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703]]
use repeat lengths and discrepancies of positions, including
perturbations of balanced words.
[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
compares positive rational paths with different states at
aligned cuts. Here the reference word is fixed and the
conclusion concerns the entire reduced denominator.

**The search behind "new".** The search on 2026-12-26 covered
the ledger, theory, research, and library for minority parity,
$\min(k,n-k)$, sparse edits, edit distance, fixed odd runs,
periodic comparisons, $d\log b/n$, $\Delta_B$, Laurent series,
and linear growth of the support. I found no matching assertion
for diverging sparse distances. There was no outside literature
search or priority check.

## Standing

Author-recorded at tier 0. An Astra writer gave the statement
and argument in a working text. Two Astra readers read the
whole text independently of the writer and the Astra card author.
One reconstructed the minority case and its application. The
other reconstructed the general comparison and the comparison
of poles. The card author read and derived the full proof,
including the elementary bound for all sublinear distances.
The card author checked the statements of the published inputs
against the library result pages. No independent verification
record is filed.

**Dependency roles.** All three external inputs are held with
claims checked and proofs unverified.
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The rational Subspace Theorem]]
in fixed dimension at least two bounds the contribution at each
fixed prime and gives a height bound for minimal vanishing sums.
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin's Theorem 3.2]]
applies to fixed coprime polynomials at units over a number field.
It forces a common factor after comparing distant cuts and
controls the two gcd tests on the full lap.
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|Theorem 1.1 of Evertse, Schlickewei, and Schmidt]]
gives a finite list of ratios of terms in minimal sums of bounded
length in one fixed finite-rank group, first for the poles and
then for repeated cuts. The proof derives its own parity formula,
also recorded in
[[../library/lagarias_1990_rational_cycles/theorem_2_1|Lagarias's Theorem 2.1]].

## How to verify

Start with the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|tilings and the two choices of cut]].
Check which labels survive collection, the uniformity in the
distance between cuts, and the order of choosing the finitely
many translates before returning to the orbit. The
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence/_index|finite controls]]
test the tile identities and the cancellation condition.

## Roadmap

An effective rate would require quantitative control of the
translation argument and the exceptional sets in the arithmetic
steps. The [[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_index|primitive partition sum]]
uses only the divergent factor.
