---
name: theory/g0_cycles/L14603_unconditional_profile_exclusions
desc: |
  The interval-profile sources of L2979 (up to three intervals) and
  L2972 (one interval) are never ordinary 3x+1 cycles, with no
  height premise and no theorem of Rhin: the cycle bound of L2921
  supplies it. Gap-free counts and the profile shape stay hypotheses.
tags: []
sources: []
id: L14603
statement: |
  (a) Let K>1 and A be coprime positive integers with 1<A/K<2 and
  Lambda=A log 2-K log 3>0, and assume no 0<j<K and integer b have
  0<b log 2-j log 3<Lambda. Let I be a subset of {1,...,K-1} with at
  most three interval components, and let
  B_t=floor(At/K)-1_I(At mod K), B_K=A. If every exponent
  B_(t+1)-B_t is positive, the resulting positive closed unit source
  is not ordinary: D=2^A-3^K does not divide
  C=sum_(t<K) 3^(K-1-t) 2^(B_t).
  (b) Let K>1 and A=ceil(K log_2 3), with no integers 0<l<K and b
  such that 0<b log 2-l log 3<A log 2-K log 3. Let 1<=a<=b'<K and
  B_t=floor(At/K)-1_[a,b'](At mod K), B_0=0, B_K=A. If every
  exponent B_(t+1)-B_t is positive, the source is not ordinary.
  These are L2979 and L2972 with their height premise
  m<(2^18433/3)K^(17/3) removed; L2921 supplies it. No published
  theorem is used beyond those the cited claims use, and no theorem of
  Rhin. Through Rhin's 1987 Proposition as published, L15013 (ii) at
  the length h with hA=1 mod K already excludes every profile of both
  clauses once K>=636, and below K=262144 and K=65536 L2979 and L2972
  need no height premise; what this claim adds is the exclusion at
  every K with no theorem of Rhin.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L2979, L2972, L2921]
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:49:42Z
---

# theory/g0_cycles/L14603_unconditional_profile_exclusions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14603_unconditional_profile_exclusions/_proof|_proof]]: An ordinary source of either kind is a positive integer 3x+1 cycle
with A<2K, hence nontrivial, so L2921 bounds its minimum by
(2^18433/3)K^(17/3). The gap-free hypothesis puts that minimum at
the root. That is the height premise of L2979 and L2972, which then
exclude it.

[[theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence/_index|evidence/]]: Finds every gap-free coprime count pair with K <= 29 and checks
exactly that no positive profile with at most three intervals at
those counts gives an ordinary source.

***

**A source whose exponents follow the lower mechanical word with up
to three intervals of residues lowered is never a $3x+1$ cycle, at
gap-free counts and every length.**

## Statement

**(a)** Let $K>1$ and $A$ be coprime positive integers with
$1<A/K<2$ and $\Lambda=A\ln2-K\ln3>0$, and assume that no $0<j<K$ and
integer $b$ have $0<b\ln2-j\ln3<\Lambda$. Let
$I\subseteq\{1,\dots,K-1\}$ have at most three interval components,
and put $B_t=\lfloor At/K\rfloor-\mathbf 1_I(At\bmod K)$, $B_K=A$. If
every exponent $B_{t+1}-B_t$ is positive, the resulting positive
closed unit source is not ordinary: $D=2^A-3^K$ does not divide
$C=\sum_{t<K}3^{K-1-t}2^{B_t}$.

**(b)** Let $K>1$ and $A=\lceil K\log_23\rceil$, with no integers
$0<l<K$ and $b$ such that $0<b\ln2-l\ln3<A\ln2-K\ln3$. Let
$1\le a\le b'<K$ and
$B_t=\lfloor At/K\rfloor-\mathbf 1_{[a,b']}(At\bmod K)$, $B_0=0$,
$B_K=A$. If every exponent $B_{t+1}-B_t$ is positive, the source is
not ordinary.

No theorem of Rhin is used.

## What it says

[[theory/g0_cycles/L2979_three_component_profile_exclusion/_index|L2979]]
and
[[theory/g0_cycles/L2972_single_interval_profile_exclusion/_index|L2972]]
prove these exclusions for a source rooted at its minimum $m$ under
the premise $m<(2^{18433}/3)K^{17/3}$, and with no premise below
$K=262144$ and $K=65536$. The second assertion of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
gives that premise for every nontrivial positive integer cycle, and
the gap-free hypothesis makes the root of every such source its
strict minimum, so an ordinary source of either kind would satisfy
the premise and be excluded. The premise therefore never restricts
the conclusion.

## What it does not give

The gap-free hypothesis on $(K,A)$ and the interval shape of $I$
remain. Gap-free counts are rare: the evidence finds four pairs with
$K\le29$. Sources with four or more intervals, or at counts that are
not gap-free, are not covered.

## What was on file and what is new

L2979 and L2972 hold the exclusions under the height premise, and
L2921 holds the premise for every nontrivial cycle; no card joins
them.
[[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093]] and
[[theory/g0_cycles/L1094_two_arc_coprime_shell/_index|L1094]]
exclude the profiles with one and with two interval components at
every coprime count pair with $1<A/K<2$, gap-free or not and with no
premise on the root, through Rhin's 1987 Proposition as published,
which their standing names and their statements do not. So clause
(b) is the case of L1093 at gap-free counts, and clause (a) with one
or two components is a case of L1094, each given there under Rhin's
Proposition. With $I$ empty the word is the lower mechanical word,
which [[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]] excludes.
[[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|L11003]]
excludes the profiles whose set lies in $\{1,\dots,A-K-1\}$ and has
$m$ interval components, at every coprime count pair with
$1<A/K<2$ and $D>0$, once $3^G>1046(2m+1)K^{13.3}$, where
$G\ge K/(2m+1)$ is the largest cyclic gap that its card defines; it
rests on L328, hence on Rhin's Proposition. For $m=3$ the bound on $G$
gives the condition at every $K\ge596$. Below $K=262144$ for clause
(a) and $K=65536$ for clause (b), L2979 and L2972 need no height
premise themselves.
[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013 (ii)]]
covers every profile of both clauses, wherever the intervals lie,
at every coprime count pair with $1<A/K<2$ once $K\ge636$. Take the
length $h$ with $hA\equiv1\pmod K$, so $\nu=1$, and
$d_t=-\mathbf 1_I(At\bmod K)$, so $R\le1$. A sum of $h$
consecutive exponents differs from $b$ only at the one window that
$\nu=1$ raises and at the at most six boundary points of $I$, so
$J_h\le7$, and with $q=1$ the bound of L15013 (ii) fails from
$K=636$ on. L15013 rests on Rhin's Proposition as published. So with
that theorem every case of both clauses was on file. New here: both
clauses from $K=262144$ and $K=65536$ on with no theorem of Rhin.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the library's cards and the paper's parts were
searched for `L2972`, `L2979`, `L2921` and `18433`, and the ledger for
`gap-free`, `interval component`, `cyclic interval`, `maximal
intervals`, `lower mechanical`, `floor(At/K)`, `floor(jA/r)` and
`floor(t l/k)`. The research map lists L2978 and
L2979 as conditional on an explicit global minimum bound, and two
research pages name L2921 as the source of that premise, but no claim
card joins L2921 with either. The ledger rows found are L1093, L1094,
L2551, L11003 and L15013, described above, and rows on other profile
statistics, among them the refuted L2973, L2974, L2980 and L2981. No
search of the literature outside the repository was made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The joins of L2972 and L2979 with
  L2921 come from a working text written by Claude Opus 5.5 or 5.6, which matched the hypotheses of
  conditional cycle claims with claims on file.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked both joins and found that they hold. Both the
  text and the reader asserted, without proof, that an ordinary source
  of either kind is rooted at its minimum.
- **Derived here.** The card's author, a separate session of Claude Opus 5.5 or 5.6 that took no part in
  the working text or its check, derived the proof on this page.
- **Read before filing.** A further separate fresh-context session of
  Claude Opus 5.5 or 5.6 rederived
  each step of the proof and ran its evidence before the card was filed.
  That session also supplied the step of the proof showing that the
  gap-free hypothesis makes the root the strict minimum, and the two
  checks of it in the evidence. That reading is not a review under the
  verification rules and confers no tier.
- **Independence.** Every reader named here is a language model in its
  own context, and none is a human reader. The writer of the working
  text, its second reader, the card's author and the reader before
  filing are one model family, Claude Opus, in separate contexts. No
  step of the card was read once without being derived.

**Dependency roles.**
[[theory/g0_cycles/L2979_three_component_profile_exclusion/_index|L2979 (tier 0)]]
supplies clause (a) under the height premise, and
[[theory/g0_cycles/L2972_single_interval_profile_exclusion/_index|L2972 (tier 0)]]
supplies clause (b) under it; their inputs L2968 and L2976 enter
only through their statements.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 (tier 0)]]
supplies the premise through its cycle consequence; it carries a Lean
declaration without a fidelity audit, and rests on L2919 and L2920.

## How to verify

Read the [proof](_proof.md). Then run the
[[theory/g0_cycles/L14603_unconditional_profile_exclusions/evidence/_index|evidence program]],
which finds every gap-free coprime pair with $K\le29$ and checks that
no positive profile of up to three intervals at those counts is
ordinary.

## Roadmap

Nothing is open for the stated clauses. Profiles with more intervals
remain open in the
[[research/g0_cycles/cyclic_lag_minors/height_rotation/_index|height-rotation sketch]].
