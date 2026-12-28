---
name: theory/g0_cycles/L15424_parity_distance_and_block_edits
desc: |
  Under the hyperplane hypothesis of L15422, every nontrivial shift
  of a long integer cycle changes at least a constant times
  (ln P)^(8/7)/(ln ln P)^(1/7) letters. There are separate bounds
  for edit distance and for block replacements against a word
  of low factor complexity. No numerical threshold is given.
tags: []
sources: []
id: L15424
statement: |
  Assume the hyperplane nonvanishing hypothesis (H) of L15422.
  Use T(z)=z/2 on even and (3z+1)/2 on odd numerators of
  rationals with odd denominator, reading parity before each step.
  Write log for log_2, h for log max of absolute numerator and
  positive denominator in lowest terms, f(r)=1+r^(7/8) (ln(2+r))^(1/8),
  G(A)=(ln A)^(8/7)/(ln ln A)^(1/7) for A>=3.
  (a) Align two finite words from X/b,Y/b with odd b>0.
  Charge one for a substitution, insertion or deletion. If the
  departing states differ at each match, the column count at
  cost r is at most log(max(2,b,abs(X),abs(Y))) exp(O(f(r))).
  A length-L word from x partitioned into r>=1 nonempty pieces,
  each followed from a different rational state with initial
  and final h<=B, satisfies L<=(1+h(x)+B) exp(O(f(r))).
  (b) For one full lap each of two nonzero rational cycles over
  a common odd denominator b, let P be the larger least period
  and A=P/(1+log b). For large A, in any rotations, distinct
  cycles have edit distance >=c G(A) with c>0 absolute. For
  rotations at shorter separation d>0 of one cycle, Hamming
  distance is >=c G(A) and edit distance lies between
  min(2d,c G(A)) and 2d. A single cycle of least period P has
  >=c G(A)/2 maximal cyclic odd runs for large A. If its lap
  consists of r powers of words of lengths 1 through q<P
  then P<=(q+log b) exp(O(f(r))).
  (c) Fix integer u>=2. For integers K>=2 and M,J>=1 take a
  finite binary V. At each l=u^i<=P, i>=0, require at most K l
  distinct length-l factors, or at each such l require a tiling
  by at most K distinct words of lengths in [l,2l] allowing
  one fragment shorter than l at either end. Let E be the
  minimum number of aligned error pairs between W and V,
  each taking 0 to M letters per side and at least one in
  total. Match equal letters individually elsewhere. For W of
  length P>=1 from P distinct positive integer departures
  starting at x, set H=log(2x). Alternatively for any primitive
  W of length P with a>=1 ones set H=log(2P)+log b, where b
  is the reduced denominator of the ratio with numerator
  sum_(i:W_i=1) 2^i 3^(number of later ones), indexed from
  zero, and denominator 2^P-3^a. Then
  log(P/(H+M)) <= exp(O_u(K))(J+2)^15 + O_u(E/J).
  In the tiling case replace exp(O_u(K)) by (K+2)^O_(u,k,t)(1)
  if at each scale all complete tile pairs (length,ones) are
  integer combinations of k common integer vectors with
  coefficients of magnitude <=K^t, for fixed k>=1,t>=0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15339, L15422]
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g0_cycles/L15424_parity_distance_and_block_edits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_proof|_proof]]: Compare two cleared orbit equations across each cut in an
alignment. A match whose carry is charged to the first basis
contributes a second independent equation. Count disjoint
windows on different scales, then compare the cycle minima.

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/comparison|comparison]]: At each power of the base, a long interval contains either
a high segment with few distinct words or two disjoint low
segments reading the same factor up to edits. Count the
intervals that must use more than the allowed number of edits.

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/dictionary|dictionary]]: Compare a high segment with a short list of repeated words.
Propagate each cut to every copy of its word. Only the
original word starts determine the number of monomials in
the separation test.

[[theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence/_index|evidence/]]: Finite controls for the two prefix equations, signed rational
cycles and two copies of a comparison factor after clipping
block errors.

***

**Under (H), rotating a long integer cycle by any nonzero
number of places modulo its least period changes at least
a constant times $(\ln P)^{8/7}/(\ln\ln P)^{1/7}$ letters. Even edits
of whole blocks have a growing cost against words of low
factor complexity.**

## Statement

Assume the hyperplane nonvanishing hypothesis (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422, which bounds exceptional scales]].
On rationals with odd denominator the shortcut map sends $z$
to $z/2$ for even numerator and $(3z+1)/2$ for odd numerator.
Read a zero or one according to parity **before** each step.
Write $\log$ for $\log_2$ and use
$$
 \begin{aligned}
 h(a/b)&=\log\max(|a|,b)
       &&\text{in lowest terms with } b>0,\\
 f(r)&=1+r^{7/8}(\ln(2+r))^{1/8},\\
 G(A)&=\frac{(\ln A)^{8/7}}{(\ln\ln A)^{1/7}}
       &&(A\ge3).
 \end{aligned}
$$
Constants are absolute unless a dependence is indicated.

### (a) Alignments and reference orbits

A column of an alignment takes one letter from either word or
one from each, preserving order and using each letter once.
A match takes two equal letters. Every other column costs
one. The least cost is edit distance, allowing substitutions,
insertions, and deletions. Hamming distance allows only
substitutions.

* Align two finite departure words from $X/b,Y/b$ with a common
  odd $b>0$, possibly unreduced. Suppose the departing states
  differ at every match. At cost $r$ the column count is at most
  $\log(\max(2,b,|X|,|Y|))\exp(O(f(r)))$.
* Partition a length-$L$ departure word from $x$ into $r\ge1$
  nonempty pieces. For each piece suppose a rational trajectory
  of odd denominator reads the same letters from a state
  different from the actual state at the start of that piece.
  Its initial and final heights must both be at most $B$.
  Then $L\le(1+h(x)+B)\exp(O(f(r)))$. Intermediate reference
  heights are unrestricted.

### (b) Least periods

Read one lap of each of two nonzero rational cycles, possibly
the same cycle. Allow either sign. Let $P$ be the larger least
period, $b$ any common positive odd denominator, and
$A=P/(1+\log b)$. For all sufficiently large $A$, in arbitrary
rotations, distinct cycles have edit distance at least $cG(A)$
for an absolute $c>0$. For two rotations of one cycle with
shorter separation $d>0$,
$$
 d_{\rm Ham}\ge cG(A),\qquad
 \min(2d,cG(A))\le d_{\rm edit}\le 2d .
$$
Thus the edit distance is exactly $2d$ for $2d\le cG(A)$.
For one cycle of least period $P$ and large $A$ there are
at least $cG(A)/2$ maximal cyclic odd runs.

If a single lap of least period $P$ is a concatenation of
$r$ positive powers of nonempty words of lengths at most
$q<P$, then
$$
                   P\le(q+\log b)\exp(O(f(r))).
$$
For integer cycles $b=1$. In particular $q\le P^{1-\rho}$
for fixed $0<\rho<1$ forces $r\gg_\rho G(P)$ in this case.

### (c) Block replacements

Take integers $u,K\ge2$, $P,M,J\ge1$. A block error consumes
a substring of length from zero through $M$ on each side,
at least one nonempty. Between errors match equal letters
in order. Write $E_M(W,V)$ for the least number of errors
in such an alignment. Then $E_1$ is edit distance.

The finite binary word $V$ must meet one of two conditions at
all lengths $\ell=u^i\le P$, $i\ge0$.

1. At most $K\ell$ distinct length-$\ell$ factors occur wholly
   inside $V$.
2. There is a tiling of $V$ by at most $K$ distinct words of
   lengths in $[\ell,2\ell]$, with optional fragments of length
   less than $\ell$ at the two ends. Each type may be repeated
   in any order. Tilings may change with the scale.

Use either of the following choices of $W,H$.

* Take the word of $P$ pairwise distinct positive integer
  departures starting from $x$. Set $H=\log(2x)$.
* Take any primitive binary word of length $P$ with $a\ge1$
  ones. Primitive means it is no proper power. With indices
  starting at zero, put
  $$
    D=2^P-3^a,\qquad
    B_W=\sum_{i:W_i=1}2^i3^{\#\{j>i:W_j=1\}},\qquad
    b=\frac{|D|}{\gcd(B_W,|D|)}.
  $$
  Set $H=\log(2P)+\log b$. Both signs of $D$ are allowed.

Uniformly in these data,
$$
 \log\frac{P}{H+M}
 \le \exp(O_u(K))(J+2)^{15}+O_u(E_M(W,V)/J).             \tag{1}
$$
In case 2 replace $\exp(O_u(K))$ by $(K+2)^{O_{u,k,t}(1)}$
if, at each scale, the pairs (length, number of ones) of all
complete tiles are integer combinations of a common list of
$k$ integer vectors with coefficients of magnitude at most
$K^t$. Here $k\ge1$ and $t\ge0$ are fixed. The list can change
with the scale.

## What it says

For two fixed integer starts never equal at the same date,
part (a) gives Hamming distance $\gg G(L)$ on length-$L$
prefixes for sufficiently large $L$. If their forward orbits
are disjoint this also holds for edit distance. Inverting the
reference inequality with references $0,-1$ on constant pieces
gives $\gg G(L/(1+h(x)))$ runs on every positive integer
segment when this ratio is large.

Let $W$ be any rotation of a least positive integer cycle word
of length $P$, or the first $P$ letters on an escaping orbit
from a fixed positive integer. For fixed $0<\rho<1$ and
$1\le M\le P^{1-\rho}$, (1) gives
$$
 E_M(W,V)\gg_{u,\rho}(\ln P)^{1+1/16}
 \quad\text{if}\quad K\le c_u\ln\ln P .
$$
Here $c_u>0$ is sufficiently small and $P$ sufficiently large.
With the extra hypothesis on tile pairs, one may take
$K\le(\ln P)^{c_{u,k,t}}$ for sufficiently small positive
$c_{u,k,t}$, with constants also depending on $k,t$.
For fixed $u,K,\rho$ the exponent can be $1+1/15$.
The threshold for an escaping orbit may depend on its start.

For primitive words, fixed $u,K$, and bounded $E_M$,
(1) implies $\log b\ge c'P-\log(2P)-M$ with $c'>0$
depending on those bounds. Thus even $M\le c'P/2$
forces linear denominator bit length for large $P$.

## What it does not give

The constants give no practical period exclusion. Neither
large distances nor many runs rule out a second integer cycle
or an escaping orbit. An error of length $P$ already permits
any length-$P$ word in a single replacement of $0^P$.

The initial reference bound matters. For $x=1$ a single
reference starting at $1+(4/3)^j$ reads $(10)^j$ and ends
at $2$ for every $j\ge1$, since each pair of steps decreases
the exponent by one. A bound only on its terminal height
would give a false constant bound on $2j$.

## What was on file and what is new

[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026]]
gives the positive rational edit comparison at order
$\log A\log\log A$, requiring distinct states at every cut
in its segment bound. Here the power of $\ln A$ increases
under (H), the segment test needs distinct states only at
matches, and the cycle comparison allows either sign.
[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627(c3)]]
gives the circuit bound of order $\ln a\ln\ln a$ for $a$
odd departures, with explicit constants. On positive integer
cycles $a\le P\le2a$ by multiplying the step ratios.
The stronger order here is asymptotic and conditional.
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]]
gives stronger estimates in some periodic comparisons requiring
a common proportion of ones. Part (a) allows different
references on every piece.

[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
gives the sharper $\log x\ge P-o(P)$ at fixed linear
complexity through all lengths on the actual unedited
integer word, using the finite-place rational Subspace
Theorem. [[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575(2)]]
gives an explicit linear denominator bound for low cyclic
complexity under an additional restriction on discrepancy
of the odd positions. Its part (3) treats perturbations
of balanced words. Part (c) here requires no discrepancy
condition. [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023]]
gives explicit proportions of the log determinant under
a fixed circuit count. Part (c) permits errors on long blocks,
growing complexity, and tilings with no fixed run count.
The first occurrences and repeated summands come from
`paper/parts/p05_non_reaching_orbits/factor_complexity.tex`
and `paper/parts/p07_machinery/separation_lemmas.tex`.
The partition below keeps the number of pieces linear in
the length ratio and uses the original word starts even
after edits.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for
Hamming and Levenshtein distance, rotations, shift mismatches,
circuits, odd runs, powers of words, periodic pieces, block
errors, factor complexity, the powers $8/7$ and $7/8$, and
the logarithmic bounds. The comparisons concern this corpus.
No outside literature search was made.

## Standing

Author-recorded at tier 0, conditional on (H). An Astra
working text supplied the two alignment arguments, the
cycle application for positive integers, and the comparison
with a repeated list of words. Separate Astra readers
examined the alignment, monomial, dictionary, and factor
arguments independently of their writers and of the card's
author, taking their stated inputs as premises. Some had
prior exposure to related work. One reader supplied the
example about reference endpoints. The Astra card author
read and rederived the application arguments in full,
used the single-congruence bound for reference pieces,
extended the cycle comparison to either sign, and obtained
the power 15 by separating the number of original positions
from the number of errors. The working readings do not
cover these extensions. No independent verification record
is filed.

**Dependency roles.** The tier 0
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]]
supplies the scale count for two forms in (a), the single
congruence with a prefix penalty in (b), and the changing
matrices and basis inequality in (c). We use these results
under their common hypothesis (H). The two-sided estimate
from [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339, tier 0]]
bounds the least magnitude on a cycle. Both inputs are used
as stated. Their proofs are separate from this derivation.

## How to verify

In the [proof](_proof.md), check the two ranks at a match
even with zero carry, both reference endpoints, and the
direction of the comparison for a pair of negative cycles.
In the [dictionary argument](dictionary.md), check which
positions enter the grid and which bases remain after
elimination. In the [block comparison](comparison.md),
check disjointness after clipping and the cost of the
discarded scales. The [finite checks](evidence/_index.md)
test the identities and cuts on short words.

## Roadmap

The implications under (H) are proved at the stated standing.
The [[research/kills_and_linear_floor/open_statements|question about squared logarithms for the number of gaps]]
asks for more than the power $8/7$ here. The argument controls
how many scales are exceptional and gives no location of the
last one.
