---
name: theory/g0_cycles/L15564_odd_spread_and_repeated_differences
desc: |
  For positive integer cycles of least odd period K, minimum
  m, and odd spread S, the product K max(4-S,0) is little o
  of (m/K)^0.4471629. A cubic ceiling on the minimum would
  force S above 4-K^(-0.105674) and many repeated differences
  near four. Neither conclusion excludes all cycles.
tags: []
sources: []
id: L15564
statement: |
  On positive odd integers take e(x)=v_2(3x+1) and
  F(x)=(3x+1)/2^e(x). Consider cycles of least period K
  tending to infinity, minimum m, maximum Sm, and A the
  sum of e over one lap. Order all dyadic lifts 2^l x of
  their sites, l integral, as Y_j with Y_0=4m. Write H_j
  for the factor 2^l in Y_j. (a) K max(4-S,0) is
  o((m/K)^0.4471629) and o(m^0.3089928). For S<=4 and K
  sufficiently large, Y_(j+2)-2Y_(j+1)+Y_j>0 at every j.
  (b) If m<<K^3.0001 then eventually S>4-K^(-.105629).
  If m<=K^(3+o(1)) then eventually S>4-K^(-.105674).
  (c) Suppose m<=K^(3+o(1)) and limsup S<=4. Take any
  integer j and any K^(1-o(1)) different integer offsets
  in [0,L], L=o(K). For t=ceil(log_3(100m)), eventually
  more than K^.186922 disjoint ordered pairs (a,b) of
  these offsets have the same nonzero Y_(j+iA+b)-Y_(j+iA+a)
  across pairs at each 0<=i<=t and the same H_(j+iA+b)
  minus H_(j+iA+a) across pairs at each 0<=i<t. For S<=4,
  more than (K^.186922-1)/3 distinct positive differences
  h of original offsets satisfy H_(k+h)=4H_k for some
  integer k depending on h. [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T12:13:58Z
updated: 2026-12-26T12:13:58Z
---

# theory/g0_cycles/L15564_odd_spread_and_repeated_differences

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/_proof|_proof]]: Order all dyadic lifts and prove convexity at spread at
most four. Encode groups of marks as ternary and binary
letters. A positive kernel on each Hamming sphere uses
both the changed positions and the signs at those positions.
Its distance bound forces repeated differences.

[[theory/g0_cycles/L15564_odd_spread_and_repeated_differences/evidence/_index|evidence/]]: Check both rational parameter rows. Compute the subset
polynomials by orthogonalization and test the support and
sign matrices on signed spheres through length twelve.
Enumerate the local cases of the convexity proof.

***

**The shortfall of the odd spread from four is bounded in
terms of the minimum and period alone. A separate ceiling on
the minimum turns this into a power of the period.**

## Statement

For positive odd integers put $e(x)=v_2(3x+1)$ and
$F(x)=(3x+1)/2^{e(x)}$. Take a sequence of cycles of
$F$ with least period $K\to\infty$, minimum $m$, maximum
$Sm$, and $A=\sum_x e(x)$ over one lap. Call $S$ the odd
spread. Order all $2^l x$, with $x$ a site of the cycle
and $l\in\mathbb Z$, in increasing order as $Y_j$, $j\in
\mathbb Z$, with $Y_0=4m$. The mark $H_j$ is $2^l$ in this
representation of $Y_j$.

**(a) Uniform estimate.** Without an upper bound on $m$,
$$
   K(4-S)_+=o\big((m/K)^{0.4471629}\big),\qquad
   K(4-S)_+=o\big(m^{0.3089928}\big).
$$
At $S\le4$ with $K$ sufficiently large the sequence $Y_j$
is strictly convex on all integer ranks.

**(b) Conditional estimates.** The two implications hold
eventually, with $m\le K^{3+o(1)}$ meaning
$\limsup \log_K m\le3$.
$$
 \begin{aligned}
   m\ll K^{3.0001}    &\quad\Longrightarrow\quad S>4-K^{-0.105629},\\
   m\le K^{3+o(1)}    &\quad\Longrightarrow\quad S>4-K^{-0.105674}.
 \end{aligned}
$$

**(c) Repeated differences.** Assume $m\le K^{3+o(1)}$ and
$\limsup S\le4$. At each $K$ choose any integer $j$ and any
set of $K^{1-o(1)}$ different integer offsets in $[0,L]$,
where $L=o(K)$. Put $t=\lceil\log_3(100m)\rceil$.
Eventually there are more than $K^{0.186922}$ disjoint ordered
pairs $(a,b)$ of these offsets such that
$$
 \begin{aligned}
  Y_{j+iA+b}-Y_{j+iA+a}&=d_i\ne0 &&(0\le i\le t),\\
  H_{j+iA+b}-H_{j+iA+a}&=c_i     &&(0\le i<t)
 \end{aligned}
$$
for values depending on the date $i$ but common to all the
pairs. At $S\le4$, more than $(K^{0.186922}-1)/3$ distinct
positive differences $h$ of the original offsets satisfy
$H_{k+h}=4H_k$ at some integer rank $k$ depending on $h$.

## What it says

A single odd step moves every lift ahead by $A$ ranks at
these spreads. On an arc of nearby ranks the changes of
mark can be recorded with two alphabets. Two consecutive
dates sometimes allow only three choices together. A single
date elsewhere allows two choices. A bound on codes with
these alphabets forces repeated differences. When the spread
is below four by a sufficient margin, every equality of
differences on the selected arc must propagate around the
cycle, which is impossible for two different representations.

## What it does not give

Neither ceiling in (b) is proved here. The first permits a
larger exponent and does not imply the second. The argument
gives no effective first period and does not exclude cycles
at spread four or above it. The repeated differences need
only agree between pairs at each date. Their values may
change from one date to the next. No statement about
escaping orbits follows.

## What was on file and what is new

[[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|L2643, the rank rotation below spread eight]]
and [[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A), the rotation without nested cells]]
supply related order descriptions. The strip entropy in
[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714(a), a count of permitted words]]
already exploits the two possible alphabets. Here the
multiplicity of an ordered difference matters. The argument
uses signs as well as supports inside the ternary sphere.

[[theory/g0_cycles/L15532_convexity_near_odd_spread_four/_index|L15532(a), convexity on a band extending above four]]
uses a bound for a linear form in logarithms. For $S\le4$
we give a direct proof from the two triples of ranks at
the end of the lap. The upper bound on representations for
general perturbed exponential labels in
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
has a different direction from the lower bound in (c).

**The search behind "new".** On 2026-12-26 I searched the
ledger, theory, research, and library Markdown for odd spread,
spread four, ordered lifts, signed differences, repeated
label differences, Hamming spheres, Krawtchouk, mixed
alphabets, and formulas involving $4-K^{-c}$. I found the
comparisons above and no matching bound on the shortfall or
on this common difference family. I made no external literature
search or priority assessment.

## Standing

Author-recorded at tier 0. An Astra writer proposed the
mixed alphabet estimate and its application to shorter
arcs. Three separate Astra readers checked that argument
and developed the use of supports and signs on a sphere.
A further Astra reader distinct from the writers and the
card author checked the signed kernel, supplied the direct
convexity proof at $S\le4$, and checked the uniform estimate.
The readers had the working arguments. These readings carry
no independent verification tier.

The Astra card author read the mixed alphabet argument in
full and the signed support constructions, numerical choices,
and rank comparisons used here. The card author derived
the proof through the restriction of the subset polynomials,
used that one calculation for both alphabets, and obtained
the uniform estimate by cutting the ranks at each wrap and
choosing the record length from $m(4-S)$. The card author
also derived the convexity and separation arguments and
checked both numerical rows with rational enclosures.

**Dependency roles.** The proof derives all the estimates
used here. The linked claims are comparisons. No external
logarithm estimate enters the proof.

## How to verify

Read the [proof](_proof.md), especially the last two triples
of ranks in Section 2, the tilt in (8), the normalization
in (11), and the two separate uses of the diameter bound.
The [finite checks](evidence/_index.md) cover the numerical
inequalities, small signed spheres, and mark cases.

## Roadmap

To reach [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of nontrivial cycles]],
one would need to exclude the permitted repeated differences
or find a different obstruction, and also handle cycles
outside the stated ranges. Part (c) only counts the pairs
and the required mark ratios.
