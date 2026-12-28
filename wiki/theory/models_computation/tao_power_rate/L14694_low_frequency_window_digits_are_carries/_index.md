---
name: theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries
desc: |
  The digits read by the low-frequency estimate behind the pair
  law are the carries of one 3-adic unit. Every finite prefix
  of the carries of any unit occurs.
  The one use of the Subspace Theorem in that estimate is a
  statement CD(P) on the density of nonzero carries. CD(P) is a
  hypothesis here and no premise is removed.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L14694
statement: |
  Put theta=log_2 3. For a 3-adic unit u let S_0=0 and for
  p>=1 let S_p be the integer with |S_p|<3^p/2 congruent to
  u 4^p mod 3^p. Its carries are c_p(u)=(S_(p+1)-4 S_p)/3^p,
  p>=0. For integers n>=1 and 0<|r|<2^(n-1) let q_p in
  [-1/2,1/2) have 2^n q_p integral and congruent to
  r 4^p 3^(-p) mod 2^n. The window digits of r are
  delta_p(r)=4 q_p-3 q_(p+1), p>=0. Call r low if
  |r|<=2^(theta n/2-n^(4/5)), and put j=v_3(r).
  (a) The c_p(u) are integers with |c_p(u)|<=3, c_0(u) is 1
  or -1, u is the sum over p>=0 of 3^p c_p(u)/4^(p+1) in Z_3,
  and for L>=1 the list c_0(u),...,c_(L-1)(u) and u mod 3^L
  determine each other.
  (b) Let r be low. Then delta_p(r)=0 for p<j and delta_j(r)
  is 1 or -1. Put u=2^(-n) 4^j r/3^j. If 4^L |q_j|<1/2, then
  delta_(j+p)(r)=c_p(u) for 0<=p<L. This holds whenever
  2L+1<(2/theta) n^(4/5), so for all 1<=L<=n^(4/5)/10.
  (c) Let L>=1, j>=0 and n satisfy
  3^(j+L)<=2^(1+theta n/2-n^(4/5)) and 4^(j+L) 3^L<=2^n. For a
  3-adic unit u let r' be the integer with |r'|<3^L/2 and
  r'=2^n 4^(-j) u mod 3^L. Then r=3^j r' is low, v_3(r)=j and
  delta_(j+p)(r)=c_p(u) for 0<=p<L.
  (d) For integers P,L>=1 cut the positions
  ceil(L/10000),...,L-1 from the left into cells of ceil(L/P)
  positions, the last possibly shorter. Fix integers P,L_0>=1
  and real 0<kappa<=1. These are equivalent. (i) For all
  L>=L_0 and all 3-adic units u at least the proportion kappa
  of the cells contain a p with c_p(u) nonzero. (ii) For all
  even n, all low r and all integers L_0<=L<=n^(4/5)/10 at
  least the proportion kappa of the cells contain a p with
  delta_(j+p)(r) nonzero. In both inequalities the number
  of occupied cells must be at least kappa times the total
  number of cells, including when the latter is zero.
  (e) Hypothesis CD(P): (i) holds with kappa=1/12000 for some
  L_0. Fix real c>0, an integer l>=2 and odd positive integers
  alpha_1,...,alpha_l. There is P_0(c,l) such that if CD(P)
  holds for one P>=P_0(c,l), then for even n
  the sum of |G^(r)|^2 over low r is O(n^(-c)) uniformly in
  integers 0<=e_i<=n^0.65, integers I_i and complex psi with
  |psi|<=1, where G(y)=psi((J_n(alpha_i 3^(e_i) y+I_i))_i),
  J_n(x) counts the odd T^i x for 0<=i<n with T(2x)=x,
  T(2x+1)=3x+2, and G^(r) is the mean of G(y) e(-ry/2^n) over
  y mod 2^n, with e(t)=exp(2 pi i t). If the finite-place
  rational Subspace Theorem is assumed, CD(P) holds for every
  P>=10^5, with a threshold L_0 that the proof does not
  compute.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T10:37:05Z
updated: 2026-12-26T02:29:55Z
---

# theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_proof|_proof]]: Telescoping turns the window digits into the balanced residues
of one unit times powers of four. A size bound identifies them
with its carries, and every unit is realized by a frequency.
The paper's low-frequency argument then uses carries alone.

[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence/_index|evidence/]]: Integer arithmetic checks the carries of every unit modulo
3^10, the window digits of every low frequency through n = 35
and of seeded ones through n = 400, and the converse for every
unit at five settings.

***

**The digits that the pair law reads in a window of a low
frequency are the carries of one 3-adic unit, so the use of the
Subspace Theorem there is a statement about carries alone.**

## Statement

Put $\theta=\log_2 3$.

**Carries of a unit.** For a 3-adic unit $u$ let $S_0(u)=0$, and
for $p\ge1$ let $S_p(u)$ be the integer with $|S_p(u)|<3^p/2$ and
$S_p(u)\equiv u4^p\pmod{3^p}$. The *carries* of $u$ are
$$
 c_p(u)=\frac{S_{p+1}(u)-4S_p(u)}{3^p}\qquad(p\ge0).           \tag{1}
$$

**Window digits of a frequency.** Let $n\ge1$ and let $r$ be an
integer with $0<|r|<2^{n-1}$. For $p\ge0$ let $q_p\in[-1/2,1/2)$
be the number for which $2^nq_p$ is an integer congruent to
$r4^p3^{-p}$ modulo $2^n$. The *window digits* of $r$ are
$$
 \delta_p(r)=4q_p-3q_{p+1}\qquad(p\ge0).                       \tag{2}
$$
Call $r$ *low* if $|r|\le2^{\theta n/2-n^{4/5}}$, and put
$j=\nu_3(r)$.

* **(a)** The $c_p(u)$ are integers with $|c_p(u)|\le3$, and
  $c_0(u)=\pm1$. In $\mathbb Z_3$,
  $u=\sum_{p\ge0}3^pc_p(u)/4^{p+1}$. For $L\ge1$ the list
  $c_0(u),\ldots,c_{L-1}(u)$ and the residue $u\bmod3^L$
  determine each other.
* **(b)** Let $r$ be low. Then $\delta_p(r)=0$ for $p<j$ and
  $\delta_j(r)=\pm1$. Put $u=2^{-n}4^jr/3^j$. If
  $4^L|q_j|<1/2$, then $\delta_{j+p}(r)=c_p(u)$ for $0\le p<L$.
  This holds whenever $2L+1<(2/\theta)n^{4/5}$, so for all
  integers $1\le L\le n^{4/5}/10$.
* **(c)** Let $L\ge1$, $j\ge0$ and $n$ satisfy
  $3^{j+L}\le2^{1+\theta n/2-n^{4/5}}$ and $4^{j+L}3^L\le2^n$. For
  a 3-adic unit $u$ let $r'$ be the integer with $|r'|<3^L/2$ and
  $r'\equiv2^n4^{-j}u\pmod{3^L}$. Then $r=3^jr'$ is low,
  $\nu_3(r)=j$ and $\delta_{j+p}(r)=c_p(u)$ for $0\le p<L$.
* **(d)** For integers $P,L\ge1$ cut the positions
  $\lceil L/10000\rceil,\ldots,L-1$ from the left into cells of
  $\lceil L/P\rceil$ positions, the last possibly shorter. Fix
  integers $P,L_0\ge1$ and real $0<\kappa\le1$. The following
  are equivalent. In both statements the count of occupied cells
  must be at least $\kappa$ times the number of cells. This holds
  vacuously for $L=1$.
  (i) For all $L\ge L_0$ and all 3-adic units $u$ at least the
  proportion $\kappa$ of the cells contain a $p$ with
  $c_p(u)\ne0$.
  (ii) For all even $n$, all low $r$ and all integers
  $L_0\le L\le n^{4/5}/10$ at least the proportion $\kappa$ of
  the cells contain a $p$ with $\delta_{j+p}(r)\ne0$.
* **(e)** Let **CD(P)**, *carry density at $P$*, be the
  **hypothesis** that (i) holds with $\kappa=1/12000$ for some
  $L_0$. Fix real $c>0$, an integer $\ell\ge2$ and odd positive
  integers $\alpha_1,\ldots,\alpha_\ell$. There is $P_0(c,\ell)$
  such that CD(P) for one $P\ge P_0(c,\ell)$ gives, for even $n$,
$$
 \sum_{r\ \mathrm{low}}|\widehat G(r)|^2=O(n^{-c}),\qquad
 \widehat G(r)=\mathbb E_{y\bmod2^n}G(y)e^{-2\pi\mathrm iry/2^n},  \tag{3}
$$
  uniformly in integers $0\le e_i\le n^{0.65}$, integers $I_i$ and
  complex $\psi$ with $|\psi|\le1$. Here
  $G(y)=\psi((J_n(\alpha_i3^{e_i}y+I_i))_{i\le\ell})$, and $J_n(x)$
  counts the odd $T^ix$ for $0\le i<n$ with $T(2x)=x$,
  $T(2x+1)=3x+2$. If the
  [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
  is assumed, then CD(P) holds for every $P\ge10^5$, with a
  threshold $L_0$ that the proof does not compute.

## What it says

The estimate (3) is **Low frequencies of joint counts**,
`prop_low_frequency_mass` in
`paper/parts/p02_two_starts/shifts_and_residues.tex`. It says that
the counts of odd steps on several related paths have little
Fourier mass at low frequencies. Its proof reads, for each low
$r$, the integers $\delta_{j+p}(r)$ in windows of length at most
$n^{4/5}/10$. It needs a fixed proportion of short cells in
the window to contain a nonzero digit. The lemma **Occupied cells**,
`lem_occupied_cells` in the same file, supplies this from the
Subspace Theorem.

By (b) the digits in such a window depend only on the unit
$u=2^{-n}4^jr/3^j$. By (c) every finite prefix of the carries of
any unit occurs, even with $j=0$. Thus (d) says that **Occupied cells**,
as applied to low frequencies, is the statement (i) about all
3-adic units, with the same threshold. The expansion in (a)
writes $u$ in powers of $3/4$, and CD(P) says that no unit has an
expansion whose nonzero digits crowd into few short blocks.

The estimate (3) is used in the restart
`prop_real_interval_restart`, and through it in **Separated scales**,
`lem_separated_scales`, on which the pair law of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311 (3)]]
rests. The Subspace Theorem enters the proof of (3) only through
**Occupied cells**. So the use of the theorem that reaches
L14311 (3) through **Separated scales** comes down to CD(P) for one
large $P$. L14311 also uses the theorem through L14125, as the next
section says, and the clauses
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559 (b) to (e)]]
take both uses from L14311.

The size bound behind the first position in (b) is critical. For
$p\le\nu_3(r)$ it gives $(4/3)^p|r|\le2^{n-(2/\theta)n^{4/5}}$, and the
argument needs a value below $2^{n-1}$. Without the term
$n^{4/5}$ in the definition of low, no room would be left.

## What it does not give

**No premise is removed.** CD(P) is not proved here without the
Subspace Theorem. Every claim that assumes that theorem keeps its
hypothesis. Under the theorem CD(P) is true, and what is missing
is a proof that gives a computable $L_0$ or avoids the theorem.

The equivalence is with the lemma as this proof uses it. It does not
show that (3) needs CD(P). A proof of (3) by other translations or
other cells is not excluded. The lemma in the paper allows any
integers $c_j,\ldots,c_{j+L-1}$ that satisfy its size bound. That
form is a little wider than (ii), and no equivalence with it is
claimed.

L14311 uses the Subspace Theorem in a second place, the comparison
of progressions in
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]].
Nothing here bears on that use, nor on the other uses that the
paper lists after its separation theorem.

A computable $L_0$ in CD(P) would remove the one ineffective
threshold that the paper names in the proof of (3). Whether the
other constants there, and the limits in the claims that use (3),
are computable is not examined. The identities (a) to (d) do not
involve the map $T$ and hold in the same form beside the map
$3x-1$. They say nothing about which orbits reach one.

## What was on file and what is new

The digits (2), their bound by three, the first nonzero digit and
the bound on their weighted sum are in the paper's proof of (3).
The same digits appear in Section 2 of the proof of
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]],
with the proportion $1/12000$, and in the proof of
`late_parities_sparse_spectrum` in
`paper/parts/p02_two_starts/late_parities.tex`, which counts the
frequencies with few nonzero digits. None of these places relates
the digits to a 3-adic number or shows which digit lists occur.
The additional statements here are the value $\nu_3(r)$ of the
first position, the identity with the carries of $u$, its converse
and the resulting form of the premise.

The proof of
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
makes a similar use of the Subspace Theorem, in the lemma **Entropy
at small inputs**, `ph_zero_carries` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`. There the
integers $e_i=3^{r_i}x_{i+1}-Px_i$, with $P=2^t$, random counts $r_i$
and balanced representatives $x_i$ of phases with powers of three as
denominators, have for $t=2$ and $r_i=1$ the form of the digits (2)
up to sign, with ternary phases in place of the dyadic $q_p$. The
proof finds a fixed number of short intervals at each
dyadic scale that contain a nonzero $e_i$. It relates these integers
to no 3-adic unit. Since it rests on the same theorem, it adds
nothing to the last sentence of (e).

The expansion in (a) is close to the rational base numeration of
[[../library/akiyama_frougny_sakarovitch_2008/_index|Akiyama, Frougny and Sakarovitch]],
which writes integers with nonnegative digits, here with
symmetric digits and 3-adic units. The identity is new to this
corpus only. [[theory/g2_divergence/L15088_finite_prediction_from_rational_paths/_index|L15088]], [[theory/g2_divergence/L15089_factors_of_rational_paths_up_to_complement/_index|L15089]] and [[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]] treat paths of positive integers
$h_i$ in a rational base. In base $4/3$ these satisfy
$3h_{i+1}=4h_i+s_i$ with digits $s_i\in\{0,1\}$. The numbers
$S_p(u)/3^p$ satisfy the same recursion with $c_p(u)$ as the digit, but
they are not integers for $p\ge1$, and the carries take values up to
three in absolute value. L15089 and L15090
assume the Subspace Theorem and bound from below the number of factors
of the digit word and the number of errors of a predictor with finitely
many states. They place no nonzero digit in a prescribed cell, so they
do not give CD(P) even for integral paths. A
[[research/models_computation/tao_power_rate/arithmetic_limits|page on the ternary side]]
meets a similar problem for triangles of small phases: there an
explicit bound for linear forms in logarithms handles one pair of
entries, and a growing number of entries is left open.

**The search behind "new".** The search was made on 2026-12-24 with
`git grep` over the ledger `wiki/lemmas.md`, the theory pages, the
research pages, the library's pages and `paper/parts`. Its terms
were: carries of, 3-adic unit, three-adic unit, balanced residue,
rational base, base 4/3, powers of 4/3, `(4/3)^p`, signed digit,
balanced digit, nonzero digit, window digit, occupied cell,
`lem_occupied_cells`, `prop_low_frequency_mass`, low frequency,
1/12000, carry density, CD(P), and the digit formula (2) as `4q_p`
and `3q_{p+1}`. It found the places named above. It found no
statement that relates these digits to a 3-adic number, no converse
and no form of the premise in terms of carries. The comparison with the
ledger covers the claims through L15093 (2026-12-25). No search of the
literature outside the repository was made.

## Standing

Proved, tier 0, as a reduction. The hypothesis CD(P) is not
proved, except under the Subspace Theorem.

The statement and its argument come from a working text on
Diophantine approximation, written by Claude Opus. A second reader,
a separate fresh-context session of Claude Opus charged to refute
that text, rederived clauses (a) to (c) and tested them with
separate exact programs. The card's author, a separate session of
Claude Opus that took no part in the working text or in its check,
derived all clauses for the card, with the size condition in (b) at
the end of the window. The proof of (e) follows the paper's proof of
(3) and changes only its arithmetic input: the paper's proofs of (3)
and of **Occupied cells** were read and not derived again. A further
separate fresh-context session of Claude Opus rederived each step
of the card's proof and ran its evidence before the card was filed.
These four sessions ran Claude Opus (versions 5.5 and 5.6).

Every reader is a language model in its own context, and none is a
human reader. The writer, the readers and the card's author are of
one model family in separate contexts. None of these readings is a
review under `docs/verification.md`, and none confers a tier. No
independent verification record is filed.

**Dependency roles.** No claim of the corpus is used as an input.
Clause (e) rests on the author-recorded proof of
`prop_low_frequency_mass` in the paper, which uses the paper's pair
estimate `eng_pair_lemma` and its binomial bounds
`lem_binomial_estimates`. The last sentence of (e) rests on
`lem_occupied_cells`, and through it on the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at the places infinity, two and three, with fixed rational forms
and at most $P+1$ variables. The library holds that theorem with its
statement checked and its proof imported. Clauses (a) to (d) are
elementary.

## How to verify

In the [proof](_proof.md) check the two size bounds behind (b): the
one that makes the digits before position $\nu_3(r)$ vanish, and
the one at the end of the window. Check in (c) that both hypotheses
are used, and in (d) that $j=0$ suffices. For (e) read the paper's
proof and confirm the single place where **Occupied cells** is
quoted. Then run the
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence/_index|evidence program]].

## Roadmap

- [ ] Prove CD(P), for one large $P$, with a computable $L_0$ or
  without the Subspace Theorem. Either result would carry over to
  (3) by (e).
- [ ] Find a proof of (3) that does not need CD(P), for example with
  translations other than the powers of $4/3$.

[[theory/models_computation/tao_power_rate/L14695_gap_principle_for_carries_of_a_unit/_index|L14695]]
gives the elementary bound on runs of zero carries. It is
far weaker than CD(P).
