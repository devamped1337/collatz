---
name: theory/g0_cycles/L14700_two_sided_log_bound
desc: |
  For all integers n and K >= 1, |n ln 2 - K ln 3| exceeds
  2^(-53) K^(-79/19), hence 2^(-53) K^(-25/6), on both sides.
  The integrals behind the one-sided bound of L13505 work at
  either sign once the ratio n/K is split at 19/12.
tags: []
sources: []
id: L14700
statement: |
  Let alpha = log2 3 and, for integers n and K >= 1,
  Lambda = n ln 2 - K ln 3.
  (a) |Lambda| > 2^(-53) K^(-79/19) for all integers n and all
  K >= 1.
  (b) Consequently |Lambda| > 2^(-53) K^(-25/6) and
  |alpha - n/K| > 2^(-53) K^(-31/6)/ln 2 for all integers n and
  K >= 1. The second bound exceeds 1/(360 K^(143/10)), the bound
  of L328, for every K >= 29.
  The proof uses the published results that L13505 uses as
  stated: Schoenfeld's bound theta(y) < 1.000081 y for the sum
  theta(y) of ln p over the primes p <= y, which Dusart's bound
  theta(x) - x < x/36260 implies, and Khinchin's Theorems 13 and
  19 on continued fractions. It also uses the finite
  computations of L13505, among them its certificate on
  lcm(1, ..., h).
  [map: none; pure diophantine approximation]
status: proved
tier: 0
depends_on: [L13505]
created: 2026-12-24T10:50:53Z
updated: 2026-12-27T03:20:49Z
---

# theory/g0_cycles/L14700_two_sided_log_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14700_two_sided_log_bound/_proof|_proof]]: Split n/K at 19/12 and at 2. In between, the integrals of
L13505 give a positive quantity at either sign of Lambda,
and the case of a vanishing integer puts the residue on the
side of Lambda. Sharper size bounds give the exponent 79/19.

[[theory/g0_cycles/L14700_two_sided_log_bound/evidence/_index|evidence/]]: Exact checks of the split at 19/12, the arithmetic of the
large range, the least common multiples up to 2^18 behind
the exponent 79/19, the comparison with L328 at K = 29, and
the bound at both neighbours of K log2 3 for small K.

***

**The linear form $n\ln2-K\ln3$ is bounded away from zero by a power
of $K$ on both sides, with exponent $79/19$ and an explicit constant.**

## Statement

Put $\alpha=\log_2 3$ and, for integers $n$ and $K\ge1$,
$$
 \Lambda=n\ln2-K\ln3 .
$$

* **(a)** For all integers $n$ and all $K\ge1$,
  $|\Lambda|>2^{-53}K^{-79/19}$.
* **(b)** Consequently, for all integers $n$ and $K\ge1$,
  $$
   |\Lambda|>2^{-53}K^{-25/6},\qquad
   \left|\alpha-\frac nK\right|>\frac{2^{-53}}{\ln2}\,K^{-31/6}.
  $$
  The second bound exceeds $1/(360K^{143/10})$, the bound of
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  for every $K\ge29$, and not at $K=28$.

The proof uses the published results that
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
uses, as stated: Schoenfeld's bound $\vartheta(y)<1.000081\,y$ for
the sum $\vartheta(y)$ of $\ln p$ over the primes $p\le y$, which
Dusart's bound $\vartheta(x)-x<x/36260$ implies, and Khinchin's
Theorems 13 and 19 on continued fractions. It also uses the finite
computations of L13505, among them its certificate on
$\operatorname{lcm}(1,\dots,h)$, which the evidence recomputes.

## What it says

L13505 (b) bounds $\Lambda$ from below only when $\Lambda>0$. Here
the same bound, and a slightly better exponent, hold at both signs.
The case $n/K\le19/12$ is elementary since $19/12<\alpha$ by a
margin, and $n/K\ge2$ is trivial. In between, $n=2a+3b$ and
$K=a+2b$ with $a>K/6$ and $0<b<K$, and the two signed integrals of
L13505 give a positive quantity $a J_1-bJ_2$ below one half after
scaling. When the scaled integer $I$ vanishes, $r\Lambda$ equals
that positive quantity, so the residue $r$ takes the sign of
$\Lambda$ and $|r||\Lambda|>aJ_1$ at either sign. For $K\le2^{8192}$
the continued fraction bound of L13505, Corollary 6.2, is already
two-sided.

The exponent $79/19\approx4.158$ comes from reading the bound on
$\operatorname{lcm}(1,\dots,2m)$ at the certified rate $2^{93/64}$ per
unit, in place of $(15/2)^{1/2}$, and the residue at its exact circle
bound $f(-25)^m/45$ in place of $8192^m/45$. Clause (b) is the weaker
exponent of L13505 (b), at both signs.

## What it does not give

The constant $2^{-53}$ is not optimized and the exponent is not
claimed to be the best that the integrals give. The exponent $79/19$
is not the smallest known: the bounds named in the next section have
smaller exponents, without an explicit constant. The bound
restricts the growth of later partial quotients but computes
no new digits of $\alpha$. It does not decide which side is closer.
$K\le2^{8192}$ it is much weaker than Corollary 6.2 of the proof of
L13505, which gives $|\Lambda|>\ln2/(8230K)$ there.

## What was on file and what is new

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b) gives $\Lambda>2^{-53}K^{-25/6}$ when $\Lambda>0$. Corollary
6.2 of its proof gives both sides for $K\le2^{8192}$.
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919]]
and
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
give one-sided bounds with exponent $14/3$.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
both sides with exponent $14.3$ for $|\alpha-p/q|$, with an explicit
constant. Smaller exponents on both sides are on file without an
explicit constant. The lemma `lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex` proves
$|j-h\log_3 2|\ge c|h|^{-4.12}$ for all integers $h\ne0$ and $j$,
with an absolute constant $c$ that is effectively computable and not
computed, and
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_index|L14152]]
takes that bound as a hypothesis.
[[theory/g0_cycles/L15019_mixed_christoffel_words/_index|L15019]]
uses it for its bound $q\gg2^r/L^{5.12}$; the explicit bound here,
with the larger exponent $79/19$, does not enter that card.
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu and Wang's Theorem 1]]
gives the exponent $4.1163051+\varepsilon$ and
[[../library/bondareva_luchin_salikhov_2018_symmetrized_polynomials_ln3/_index|Bondareva, Luchin and Salikhov]]
the exponent $4.116201$, each above a threshold that is not printed.
The improvement here is the exponent $79/19$ with an explicit
constant and no threshold, on both sides. L328 already supplies a
two-sided bound for all $K$ with a larger exponent.

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for two-sided bounds on $n\ln2-K\ln3$,
irrationality measures of $\log_2 3$, $\log_3 2$ and $\ln3$, the
exponents $25/6$, $31/6$, $79/19$, $4.12$, $4.1163$ and $14.3$, and
the constant $2^{-53}$ found L13505, L2919, L2921, L328, L14152, the
lemma of the paper and the library's cards on Rhin, on Wu and Wang
and on Bondareva, Luchin and Salikhov, and no two-sided bound with an
explicit constant and an exponent below $14.3$ for $K>2^{8192}$. No
search of the literature outside the repository was made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. The statement and its argument, with
exponent $25/6$ and the sharper exponent, come from a working text by
Claude Opus (versions 5.5 and 5.6). A second reader, a separate
fresh-context session of Claude Opus (versions 5.5 and 5.6) charged
to refute that text, found it to hold with corrections, which are
applied here, among them that the comparison with L328 starts at
$K=29$. The card's author, a separate session of Claude Opus
(versions 5.5 and 5.6) that took no part in the working text or its
check, derived the proof on this card step by step. The published
theorems and the lemmas of the proof of L13505 named below are used
as stated there; the evidence recomputes the certificate on least
common multiples. Before the card was filed, a further separate
fresh-context session of Claude Opus (versions 5.5 and 5.6)
rederived each step of the proof and ran the evidence; that reading
is not a review under the verification rules and confers no tier.
Every reader is a language model in its own context and none is a
human reader; the author and the readers are one model family in
separate contexts.

**Dependency roles.** The tier 0
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
supplies the integrals, their signs and denominators (Lemmas 3.1 and
3.2 of its proof), the size bounds (Lemmas 4.1 to 4.3), and
Corollary 6.2. Corollary 6.2 is proved inside that proof and is not
part of the L13505 statement. Through L13505 the proof uses the
published bounds of Schoenfeld and Dusart on primes and Khinchin's
Theorems 13 and 19, as stated. The tier 1 L328 enters only in the
comparison of clause (b), not in the proof.

## How to verify

Read the [proof](_proof.md) beside sections 3 to 6 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]].
Check that the split at $19/12$ leaves $a>K/6$ and $0<b<K$, that
$\delta>0$ uses only $a,b>0$, and that the case $I=0$ gives
$|r||\Lambda|>aJ_1$ at either sign. Then check the two exponent
comparisons for $79/19$ and run the
[[theory/g0_cycles/L14700_two_sided_log_bound/evidence/_index|evidence program]],
which recomputes the bound on least common multiples and tests the
statement at small $K$.

## Roadmap

[[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701]]
applies the bound to rational cycles of either sign and to the maps
$3x+c$, and
[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702]]
to the map $3x-1$.
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703]]
and
[[theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/_index|L14704]]
use it where L328 was used at either sign.
[[theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/_index|L14722]]
uses clause (b) for the cycles of $3x+q$ of spread at most $5/2$.
