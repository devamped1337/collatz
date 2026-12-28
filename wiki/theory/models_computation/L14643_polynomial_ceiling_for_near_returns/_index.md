---
name: theory/models_computation/L14643_polynomial_ceiling_for_near_returns
desc: |
  A ceiling for near-returns: if the coefficient stopping time chi(m) = k
  has a odd steps and T^k(m) >= m, then m < (2^53/3) a^(31/6). So
  sigma(m) = chi(m) whenever m is at least that size. It bounds m by a
  power of a, not a by m, so the coefficient stopping time conjecture
  stays open.
tags: []
sources: []
id: L14643
statement: |
  Use the shortcut map T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x on the positive integers.
  For m >= 1 let a_j be the number of odd elements among
  m, T(m), ..., T^(j-1)(m), and let chi(m) be the least k >= 1 with
  3^(a_k) < 2^k, if there is one. Suppose chi(m) = k is finite and put
  a = a_k.
  (a) If T^k(m) >= m, then a >= 1 and m < (2^53/3) a^(31/6).
  (b) If m >= (2^53/3) a^(31/6), then T^k(m) < m and the stopping time
  sigma(m), the least j >= 1 with T^j(m) < m, equals chi(m).
  (c) If m is the least element of its forward orbit, then
  a > (3m/2^53)^(6/31).
  The proof uses L13505 (b), which rests on Dusart's published bound
  theta(x) - x < x/36260 for the sum of ln p over the primes p <= x and
  on Khinchin's Theorems 13 and 19 on continued fractions, each used as
  stated.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13505
created: 2026-12-24T10:01:13Z
updated: 2026-12-24T10:17:23Z
---

# theory/models_computation/L14643_polynomial_ceiling_for_near_returns

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/_proof|_proof]]: Before chi(m) the coefficient exceeds 1, so the orbit stays above m. The
product identity for x then puts k ln 2 - a ln 3 below a/(3m), and
L13505 (b) bounds m.

[[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/evidence/_index|evidence/]]: A scan showing that 3x + 1 has no near-return with 2 <= m < 10^6, and
exact tests of the steps of the ceiling on the near-returns of 3x + q.

***

**A polynomial ceiling on any start whose coefficient stopping time is
not a stopping time.**

## Statement

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. For
$m\ge1$ let $a_j$ count the odd elements among
$m,T(m),\dots,T^{j-1}(m)$, and let the coefficient stopping time
$\chi(m)$ be the least $k\ge1$ with $3^{a_k}<2^k$, if there is one.
Suppose $\chi(m)=k$ is finite and put $a=a_k$.

(a) If $T^k(m)\ge m$, then $a\ge1$ and
$$
 m<\frac{2^{53}}{3}\,a^{31/6}.
$$

(b) If $m\ge(2^{53}/3)a^{31/6}$, then $T^k(m)<m$, and the stopping time
$\sigma(m)$, the least $j\ge1$ with $T^j(m)<m$, equals $\chi(m)$.

(c) If $m$ is the least element of its forward orbit, then
$a>(3m/2^{53})^{6/31}$.

The proof uses
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]],
which rests on Dusart's published bound for the sum of $\ln p$ over the
primes and on Khinchin's Theorems 13 and 19 on continued fractions.

## What it says

A start $m$ with $T^{\chi(m)}(m)\ge m$ is a near-return: the linear
coefficient has dropped below 1 but the orbit has not dropped below
$m$. Terras's coefficient stopping time conjecture, Conjecture 2.9 of
[[../library/terras_1976_stopping_time_problem/_index|Terras's 1976 paper]],
says that no start $m\ge2$ is a near-return. Clause (a) bounds a
near-return polynomially in its number of odd steps: at a fixed level
of odd steps, only starts below a fixed bound can fail the conjecture.
Clause (c) says that a start which is never undercut, such as a record
minimum of a divergent orbit, needs more than $(3m/2^{53})^{6/31}$ odd
steps before its coefficient falls below 1.

## What it does not give

The ceiling bounds $m$ by a power of $a$, not $a$ by a function of $m$.
A near-return with many odd steps is not excluded, so the conjecture
stays open. For $\chi(m)\le5754$ the conjecture is settled on file,
and there the ceiling is far weaker than that result. Nothing here
concerns the cycle case, which L13505 (b) states.

## What was on file and what is new

[[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|L13350]]
states the product identity
$x_t/m=(3^{a_t}/2^t)\prod_{j<t,\ x_j\ \mathrm{odd}}(1+1/(3x_j))$ for
$x_j=T^j(m)$ and every $t\ge0$, which the proof uses.
[[theory/models_computation/L8428_first_crossing_size_bound/_index|L8428]]
bounds a start whose first crossing does not lower it by
$K3^K/(3(2^N-3^K))$, with $K$ odd steps among $N$. Since
$2^N/3^K-1\ge\ln(2^N/3^K)$, that bound and L13505 (b) give clause (a)
in one line; the proof here takes the route through the product
identity instead.
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]
proves $\sigma=\chi$ for every start with $\chi\le30$, and
[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003]]
for $\chi\le5754$. The research page
[[research/models_computation/sigma_chi_agreement_l22/doors/beyond_level_30/_index|beyond level 30]]
records the near-return inequality $1-3^a/2^k<k/(2m)$, a slightly
weaker form of the first step of the proof, with only a computed floor
for $m$.

In print,
[[../library/rozier_terracol_2026_paradoxical_behavior/_index|Rozier and Terracol (2026)]]
study every segment whose coefficient is below 1 and whose last term is
not below its first. Their Corollary 4.3 and display (19) give
$k\ln2-a\ln3<a/(3h)$ for such a segment, with $h$ the harmonic mean of
its odd terms. A near-return has $h\ge m$ by section 2 of the proof, so
their inequality and L13505 (b) also give clause (a). With the bound
$|k\ln2-a\ln3|\ge k^{-13.3}$ of Rhin that they quote it gives
$m<(a/3)k^{13.3}$, a ceiling of larger degree. The paper does not state
a ceiling of this kind: it uses the two bounds for a finiteness
statement under a conjecture of its own. These passages were read for
this comparison and are not used in the proof; the library's card does
not list them as checked claims.

What is new to the corpus is the polynomial ceiling for near-returns
with these constants, from the substitution of L13505 (b) into the
product identity, and its two consequences; it is a one-line
consequence of L8428 and L13505 (b), and no claim on file states it.

**The search behind "new".** Run on 2026-12-24 over the ledger, the
research pages, the theory pages and the library, by fixed strings:
`near-return`, `coefficient stopping`, `first crossing`,
`Conjecture 2.9`, `a^(31/6)`, `(2^53/3)`, `sigma(m) = chi(m)`,
`sigma(n) = chi(n)`, `sigma=chi` and `paradoxical`. `a^(31/6)` is on no
row but this claim's, and `(2^53/3)` only on the rows and pages that
use or quote the bound of L13505. `sigma(n) = chi(n)` leads to L22 and
to a
[[research/consequences_of_joined_claims|page of consequences]]
that derives the agreement for $\chi\le1538$ from L8428, inside the
range of L6003. `paradoxical` leads to the paper of Rozier and Terracol,
above, to pages that use its segments for other questions, and to
pages on paradoxical decompositions. The
other ledger rows with `near-return` (L221, L239, L240, L4583, L9436)
concern returns of cycle words or rotations, not the coefficient
stopping time, and the only research page with `near-return` that
treats the coefficient stopping time is the page beyond level 30,
above. The first crossings of L8428, read above, are those of the
coefficient stopping time. No row or page bounds a near-return by a
power of its odd count. No search of the literature outside the
repository was made. This comparison makes no priority claim.

## Standing

Author-recorded, tier 0. No independent verification record is filed.
The ceiling and its argument come from a working text written in a
session of Claude Fable 5.2. A second reader, a separate fresh-context
session of Claude Opus charged to refute the text, checked the product
identity exactly and the derivation of the ceiling, and found that both
hold. The card's author, a separate session of Claude Opus that took no
part in the working text or its check, derived the [proof](_proof.md)
and wrote the evidence program. A further separate fresh-context
session of Claude Opus rederived each step of the proof and ran its
evidence before the card was filed; that reading is not a review under
the verification rules and confers no tier. The sessions of Claude Opus
ran versions 5.5 and 5.6. Every reader is a language model
in its own context, and none is a human reader. The readers are a
different model from the writer of the working text; the card's author
and the readers are one model family, in separate contexts.

The proof of L13505 (b) and its certificates were not derived for this
card; the proof uses that bound as stated.

**Dependency roles.**
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b) bounds k ln 2 - a ln 3 below by 2^(-53) a^(-25/6)]],
used in clause (a), from which clauses (b) and (c) follow. It is tier 0
and rests on
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1]],
used in its Lemma 4.1, and on
[[../library/khinchin_continued_fractions/theorem_13|Khinchin's Theorem 13]]
and
[[../library/khinchin_continued_fractions/theorem_19|Khinchin's Theorem 19]],
used in its Lemma 6.1. The library holds these at read status *claims
checked*. The product identity, which L13350 states, is derived again in
section 1 of the proof, so L13350 is cited for context and is not a
dependency.

## How to verify

Check the product identity in section 1 of the proof, then the three
steps of section 2. The
[[theory/models_computation/L14643_polynomial_ceiling_for_near_returns/evidence/_index|exact checks]]
confirm that $3x+1$ has no near-return with $2\le m<10^6$ and test the
steps of the proof on the near-returns of $3x+q$.

## Roadmap

The statement is complete. A proof of the conjecture along this line
would need a lower bound on $m$ in terms of $a$ for near-returns that
beats the ceiling, which the corpus does not have.
