---
name: theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles
desc: |
  For positive shortcut cycles of odd spread at most 8.08
  asymptotically, every nonidentity cyclic shift changes a
  positive fraction of the parity word. An additional height
  bound raises the cap to 8.16.
tags: []
sources: []
id: L15651
statement: |
  Use T(x)=x/2 at even integers and T(x)=(3x+1)/2 at odd
  integers. Take any sequence of positive integer cycles with
  least shortcut periods A and numbers K of odd departures
  per least period tending to infinity. Let m,X be the least
  and greatest odd sites and S=X/m. Let H(c) count the
  disagreements between the length A parity word and its
  cyclic shift by c. Use L14700(a,b) on their stated inputs.
  (a) If limsup S<=8.08, then liminf min_(0<c<A) H(c)/A>0.
  (b) The same conclusion holds if limsup S<=8.16 and
  limsup log_K m<=5.12.
  (c) If X<=9m eventually, liminf min_(0<c<A,2c!=A) H(c)/A>0.
  If also A is even and H(A/2)=o(A), then liminf log_K m
  >=2theta/C_9>3.015, where logs are binary, theta=log 3,
  r=2-theta, s=2theta-3 and
  C_9=r theta+s+r s+(3theta/2-2-s)log(5/3).
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on: [L14700, L15649, L15650]
created: 2026-12-26T23:08:19Z
updated: 2026-12-26T23:08:19Z
---

# theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/_proof|_proof]]: Compare the information in synchronized odd departures with
that needed to recover a difference of lifted sites. For the
half-turn compare multiplicities of signed sums of marks.

[[theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/evidence/_index|evidence/]]: Exact rate comparisons and finite phase partitions testing
the conversion of marks into integer letters.

***

**At odd spread at most $8.08$ asymptotically, every
nonidentity cyclic shift changes a positive fraction of
the shortcut parity word.**

## Statement

Take $T(x)=x/2$ at even integers and $T(x)=(3x+1)/2$
at odd integers. Consider a sequence of positive integer
cycles with least shortcut period $A$ and $K$ odd
departures per least period, with $K\to\infty$. Let
$m,X$ be the least and greatest odd sites and put $S=X/m$.
For the parity word $(w_j)_{j\bmod A}$ write
$$
 H(c)=\#\{0\le j<A:w_j\ne w_{j+c}\}.
$$
Use [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700]]
on its stated inputs.

* **(a)** If $\limsup S\le8.08$, then
  $\liminf\min_{0<c<A}H(c)/A>0$.
* **(b)** The same conclusion holds if $\limsup S\le8.16$
  and $\limsup\log_K m\le5.12$.
* **(c)** If $X\le9m$ eventually, then
  $\liminf\min_{0<c<A,\ 2c\ne A}H(c)/A>0$.
  If also $A$ is even and $H(A/2)=o(A)$, then
  $\liminf\log_K m\ge2\theta/C_9>3.015$.

Here $\theta=\log_2 3$, $r=2-\theta$, $s=2\theta-3$ and
$C_9=r\theta+s+rs+(3\theta/2-2-s)\log_2(5/3)$.

## What it says

The lag may depend on the cycle. At a lag with few
disagreements, long runs of odd sites would be paired
with the same odd gaps. The [proof](_proof.md) bounds
how many choices remain for the powers of two taking
those sites into a common range. A half-turn uses fewer
such choices, so it needs a second argument. The paired
sites would give more representations of one difference
than a short arc of the ranked labels permits.

## What it does not give

The stronger spread cap in (b) assumes an extra bound on
the minimum. The height estimate from L14700 gives the
exponent $98/19>5.12$. Part (c) uses the actual inequality
$X\le9m$. The proof supplies no numerical distance fraction
or starting period. It neither bounds the spread of every
cycle nor settles
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

## What was on file and what is new

[[theory/g0_cycles/L2572_native_cyclic_edit_support/_index|L2572]]
bounds shared parity blocks by the range of the sites.
For a shift of a cycle with polynomial height this gives
a lower bound of order $A/\log K$ using that range.
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
identifies the pair $u,8u+1$ at a crossing and the odd
successor $9u+2$ two departures later. The proof rederives
that restriction. The linear bound here applies to every
permitted lag in the stated spread ranges.

**The search behind "new".** On 2026-12-26 I searched the
claim ledger, cycle theory and research, frontiers,
library indexes and pending claim guides for Hamming
distance, nonidentity shifts, parity shifts, cyclic edits,
half-turns and odd spread. I found work on aligned words,
edits relative to fixed templates and multiplicities of
label differences. I found no matching linear estimate
over these lags. This was an internal comparison.

## Standing

Author-recorded at tier 0. GPT-6 research writers developed
the local gap argument, the extension through spread nine
and the coding of half-turns by blocks. The GPT-6 card
author developed the scalar letters and unequal probabilities
of changes, derived the complete proof here and wrote the
[checks](evidence/_index.md). A separate GPT-6 reader working
on periods, independent of these writers and the card author,
read the source arguments and checked the phase and lag cases,
the mark conversion and the multiplicity comparisons.
The reader had used related rank and entropy arguments
on sums of labels. No independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
bounds $m$ in terms of $K$ in Section 1. Part (b) of that
lemma separates the phases in Section 4. Its published
and finite inputs are used through that lemma alone.
[[theory/g0_cycles/L15649_repeated_differences_above_cubic_height/_index|L15649]]
bounds the representations of a nonzero difference on a
short arc in Section 8.
[[theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/_index|L15650]]
gives the conflicting lower bounds for a signed record.
These last two inputs are used only for (a) and (b).

## How to verify

In Sections 2–4 keep the recording offset fixed even
when the actual matched offset changes. Check the lengths
of the blocks used for separating gaps and the mean costs
over the full lap. In Sections 6–8 distinguish a common
signed record from a common list of mark differences.
The [finite checks](evidence/_index.md) cover the rate
comparisons and two rational clock examples.

## Roadmap

Above the caps in (a) and (b) the remaining lag in (c)
is the half-turn. Its height restriction specifies where
the estimates on repeated differences would need to improve.
