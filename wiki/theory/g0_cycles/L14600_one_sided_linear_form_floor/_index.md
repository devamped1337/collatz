---
name: theory/g0_cycles/L14600_one_sided_linear_form_floor
desc: |
  Whenever n ln 2 > K ln 3 the difference exceeds K/100 for 5n >= 8K
  and ln 2/((2^32+2)K) for 5n < 8K up to the digit-certificate cap.
  For K >= 4 it exceeds 2^(-9) K^(-14) and n^(-13.3) without Rhin's
  bound. No two-sided bound is given.
tags: []
sources:
- "A. Ya. Khinchin, Continued Fractions, University of Chicago Press (1964), Theorem 13"
- "A. Ya. Khinchin, Continued Fractions, University of Chicago Press (1964), Theorem 19"
id: L14600
statement: |
  Let n and K be positive integers with
  Lambda=n ln 2-K ln 3>0, natural logarithms, and put
  cap=(5/2)2^327680.
  (a) If 5n>=8K, then Lambda>K/100.
  (b) If 5n<8K and K<=cap, then
  Lambda>ln 2/((2^32+2)K)>2^(-33)/K.
  (c) If K>=4, then Lambda>2^(-9) K^(-14) and
  Lambda>n^(-133/10), where n^(-133/10) is the positive t with
  t^10=n^(-133).
  Clause (b) uses two published theorems of Khinchin's book on
  continued fractions as stated, Theorem 13 (the lower bound for the
  error of a convergent) and Theorem 19 (a reduced fraction within
  1/(2q^2) is a convergent), together with the digit clause of L2920.
  Clause (c) uses in addition the first assertion of L2921. No other
  published theorem is used.
  [map: none; a bound on n ln 2-K ln 3]
status: proved
tier: 0
depends_on: [L2920, L2921]
created: 2026-12-24T10:07:46Z
updated: 2026-12-26T04:14:58Z
---

# theory/g0_cycles/L14600_one_sided_linear_form_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_proof|_proof]]: Split at the slope 8/5. Above it the gap is linear in K. Below it,
reduce n/K and use Khinchin's two theorems with the digit clause of
L2920 up to the cap, and the sector bound of L2921 in the coordinates
2K-n, 2n-3K beyond it. Compare the three bounds with the two targets.

[[theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence/_index|evidence/]]: Exact checks of every constant of the proof, and tests of the three
clauses at every K up to 3000 and at the upper convergents of
log_2 3 below 2^400, with integer enclosures of ln 2 and ln 3.

***

**A positive value of $n\ln2-K\ln3$ is bounded below by an explicit
power of $K$ and of $n$ at every size, from the continued-fraction
digit certificate of L2920 and the sector bound of L2921, with no
bound of Rhin.**

## Statement

Let $n,K$ be positive integers with $\Lambda=n\ln2-K\ln3>0$, and put
$\mathrm{cap}=\tfrac52\,2^{327680}$.

* **(a)** If $5n\ge8K$, then $\Lambda>K/100$.
* **(b)** If $5n<8K$ and $K\le\mathrm{cap}$, then
  $\Lambda>\ln2/((2^{32}+2)K)>2^{-33}/K$.
* **(c)** If $K\ge4$, then $\Lambda>2^{-9}K^{-14}$ and
  $\Lambda>n^{-133/10}$.

Clause (b) uses Theorems 13 and 19 of Khinchin's book on continued
fractions as published, and the digit clause of L2920. Clause (c)
uses in addition the first assertion of L2921.

## What it says

Clause (c) has the shape of the bound that Rhin's 1987 Proposition
gives at the integer triple $(0,n,-K)$, namely
$|n\ln2-K\ln3|\ge n^{-13.3}$, restricted to the positive side. Many
cycle claims assume that bound, or the weaker
$\Lambda>2^{-9}K^{-14}$, as an explicit hypothesis. For the positive
side, which is the side every positive $3x+1$ cycle lives on, clause
(c) supplies both forms from claims of this corpus and two textbook
theorems on continued fractions.

Clause (b) carries the content below the cap. There the bound
$2^{-33}/K$ is nearly the truth: at an upper convergent $p/q$ of
$\log_23$ the gap is about $\ln2/(a\,q)$, with $a$ the next partial
quotient, and L2920 certifies $a<2^{32}$ up to the cap. Beyond the
cap the proof of clause (c) uses the sector bound of L2921, of
exponent $14/3$.

## What it does not give

It bounds only the positive side $n\ln2>K\ln3$. It says nothing
about $K\ln3-n\ln2$, so it does not replace a two-sided measure
such as [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
for the cycles of $3x-1$ or for any use that needs both signs. Beyond
the cap it rests on the exponent $14/3$ of L2921, far from the exponent $25/6$ of
L13505(b), and below the cap it is a bound of order $1/K$, not an
improvement on the digit certificate it rests on.

## What was on file and what is new

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
states the bound $2^{-18433}N^{-14/3}$ in the coordinates
$N=2K-n$, $c=2n-3K$ with $0<c<N/2$. In the coordinates $n,K$ it
gives $\Lambda>2^{-18433}K^{-14/3}$ whenever $5n<8K$, so this card
does not state that bound again; the proof of clause (c) uses it
beyond the cap. The proof of L2921 derives a bound of order $1/N$
below $2^{65536}$ but does not state it.
The proof of
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|L13505]]
has the argument of clause (b) as its Lemma 6.1, a bound
$1/((B+2)K^2)$ for $|\log_23-n/K|$ below a denominator cap, and
applies it with its own digit certificate below $2^{8192}$; it does
not state the result at the cap of L2920.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
gives $\Lambda>2^{-53}K^{-25/6}$ for all $n,K$, using in addition
Dusart's bound on primes; since $n>\tfrac{79}{50}K$ it implies
$\Lambda>n^{-13.3}$ once $K\ge29$, and it rests on that published
bound. The
[[research/consequences_of_joined_claims|page on statements that follow by joining claims]]
derives $\Lambda>A^{-13.3}$ for $A\ge K\ge64$ in the same way.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$\Lambda>\ln2/(360K^{13.3})$ at every $K$, which implies the first
bound of clause (c) for every $K\ge2$ but not the second; it rests on
Rhin's 1987 Proposition as published. The lemma
`lem_irrationality_log3_2` of the paper, in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`, gives
$|j-h\log_32|\ge c|h|^{-4.12}$ on both sides with an absolute $c>0$
that it does not evaluate, so it gives no bound at a stated $K$ and
implies none of the clauses. The cycle cards that assume
$\Lambda\ge A^{-13.3}$ read it as Rhin's Proposition. New here:
clause (a); clause (b) as a statement at the cap of L2920; and
clause (c) from L2920, L2921, and Khinchin's two theorems alone,
without Rhin's theorem or a prime bound. For $4\le K\le28$,
Corollary 6.2 of the proof of L13505 also gives the second
bound since $\ln2/(57K)>K^{-13.3}>n^{-13.3}$ for $\Lambda>0$.

**The search behind "new".** On 2026-12-24 the ledger, the theory
and research pages, the library's cards and the paper's parts were
searched for the fixed strings `2^32+2`, `327680`, `18433`, `14/3`,
`25/6`, `13.3`, `133/10`, `512 K^14`, `(2K)^(-14)`, `one-sided`,
`Rhin-free` and `without Rhin`, and the ledger for bounds of the form
$n\ln2-K\ln3>\dots$ in its notations. The hits are the sector bounds
of L2919 and L2921, clause (b) of L13505, the measure of L328, the
proofs of L2367, L2431, L2438, L2439, L2920, L2921 and L9728, which
use the constant $2^{32}+2$ inside an argument, the page on joined
claims named above, and cycle claims that assume one of these bounds
as a hypothesis or use Rhin's measure, among them L15010 and
L15013 to L15015. No claim states a
bound of order $1/K$ for the positive gap, or a form of
$\Lambda>n^{-13.3}$ at every $K\ge4$ without Rhin's Proposition or
Dusart's bound. No search of the literature outside the repository
was made.

## Standing

Proved, tier 0, author-recorded by Plasma AI. No verification record
under the verification rules is filed.

- **Where the statement came from.** The case split behind clauses (b)
  and (c) comes from a working text written by Claude Opus 5.5 or 5.6, which removed with it the
  logarithmic hypotheses of L11672, L12662 and L11666.
- **Who read it.** A second reader, a separate fresh-context session of
  Claude Opus 5.5 or 5.6 charged to
  refute the text, checked the case split in those three joins and found
  that it holds.
- **Derived here.** The card's author, a separate session of Claude Opus 5.5 or 5.6 that took no part in
  the working text or its check, derived the proof on this page from the
  cited cards, stated the three clauses, and extended clause (c) to
  every $K\ge4$. That extension was not part of the second reader's
  check.
- **Read before filing.** A further separate fresh-context session of
  Claude Opus 5.5 or 5.6 rederived
  each step of the proof and ran the evidence before the card was filed.
  That reading is not a review under the verification rules and confers
  no tier.
- **Independence.** Every reader named here is a language model in its
  own context, and none is a human reader. The writer of the working
  text, its second reader, the card's author and the reader before
  filing are one model family, Claude Opus, in separate contexts. No
  step of the card was read once without being derived.

**Dependency roles.**
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920 (tier 0)]]
supplies, in its digit clause, that every partial quotient of
$\log_23$ after a convergent of denominator at most the cap is below
$2^{32}$; clause (b) uses it at the reduced fraction of $n/K$. Its
cycle-exclusion clause is not used.
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 (tier 0)]]
supplies its first assertion, the sector bound, for clause (c); its
cycle consequence is not used. Both carry Lean declarations without
a fidelity audit, so both are tier 0 inputs.
[[../library/khinchin_continued_fractions/theorem_13|Khinchin's Theorem 13]]
supplies $|\alpha-p_k/q_k|>1/(q_k(q_{k+1}+q_k))$ at a convergent and
[[../library/khinchin_continued_fractions/theorem_19|Khinchin's Theorem 19]]
supplies that a reduced fraction $p/q$ with
$|\alpha-p/q|<1/(2q^2)$ is a convergent, both for
$\alpha=\log_23$ in clause (b). The library holds both at read status
claims checked, with their proofs not read.

## How to verify

Read the [proof](_proof.md): check the identity that brings the
sector bound of L2921 to the coordinates $n,K$, the two cases of
clause (b) and the comparisons in clause (c). Then
run the [[theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence/_index|evidence program]],
which checks every constant and tests the three clauses at every
$K\le3000$ and at the upper convergents below $2^{400}$.

## Roadmap

Nothing is open for the stated clauses. A one-sided bound of
exponent below $14/3$ beyond the cap, without Dusart's bound, would
sharpen the bound that clause (c) uses there.
[[theory/g0_cycles/L14602_unconditional_balanced_state_exclusion/_index|L14602]]
and
[[theory/g0_cycles/L14605_unconditional_two_block_singleton/_index|L14605]]
to
[[theory/g0_cycles/L14607_antiperiod_and_interval_families_are_not_cycles/_index|L14607]]
use clause (c) to remove the logarithmic hypotheses of several cycle
exclusions.
