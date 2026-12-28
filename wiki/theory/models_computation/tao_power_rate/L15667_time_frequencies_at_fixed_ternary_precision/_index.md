---
name: theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision
desc: |
  Escape forces energy on every arc about zero in the time
  frequencies of a ternary residue test. A real interval
  in the same finite sum detects cycles of each specified
  odd frequency. Neither energy is shown to vanish.
tags: []
sources: []
id: L15667
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. For N>=0 take independent
  bits b_i of mean 9/10, J_i=sum_(j<=i) b_j, J_0=0,
  Y_N=sum_(1<=i<=N,b_i=1) 3^(J_i-1)/2^i. Let A_N be the least
  positive representative of Y_N mod 3^J_N. For integer k>=1
  test all classes C mod 3^k except those containing 1 or 2.
  Set R_N(C)=(5/2)^N E[A_N^(-2) [A_N in C]]. For rational
  1/2<r<log_3 2 and bounded open I with positive rational
  endpoints form R_N^(r,I) by inserting a^(-2N)
  [(A_N-Y_N)/a^N in I] in the expectation, a=3^r/2.
  For F either sequence write D_i(C)=F_(i+1)(C)-F_i(C).
  E_(k,d)(F,J) integrates over [-d,d] the sum over tested C of
  |sum_(i in J) D_i(C) exp(2 pi sqrt(-1) i t)|^2 dt.
  A cycle’s odd frequency is its fraction of odd departure sites.
  No positive start escapes to infinity iff D_i(C) for R tends
  to zero for each fixed k,C. On escape, for every 0<d<1/2
  some fixed k gives E_(k,d)(R,[n,2n))>>1 and
  E_(k,d)(R,[0,n))>>ln n for all sufficiently large integers n.
  At each r, absence of a positive cycle of odd frequency r is
  equivalent to D_i(C) tending to zero for R^(r,I) at all fixed
  k,C,I. In this case E_(k,1/4)(R^(r,I),[n,2n))=o(n) for all
  fixed k,I. Otherwise it is comparable to n for some fixed
  k,I. Both families of differences tend to zero at all their
  fixed tests iff every positive start reaches one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14150]
created: 2026-12-26T23:18:03Z
updated: 2026-12-26T23:18:03Z
---

# theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/_proof|_proof]]: Reverse the finite word and use the least positive lift.
Repeated trit residues recover a bounded rational path.
At a cycle's odd frequency, a shrinking interval isolates
the phases with integral exponents.

[[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence/_index|evidence/]]: Enumerate short words and check the grid, both weights,
and the real interval by exact arithmetic. Recover rational
cycles from repeated residues of positive starts.

***

**One escaping start forces time oscillations visible at
a fixed number of trits, even on an arbitrarily short arc
about zero.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Escape means $T^i x\to\infty$. The odd frequency of a
cycle is the proportion of its departures that are odd.

Let $b_1,b_2,\ldots$ be independent bits with
$\Pr(b_i=1)=9/10$. For $N\ge0$ put
$$
 J_i=\sum_{j=1}^i b_j,\qquad
 Y_N=\sum_{\substack{1\le i\le N\\b_i=1}}3^{J_i-1}2^{-i},
 \qquad
 1\le A_N\le3^{J_N},\qquad A_N\equiv Y_N\pmod{3^{J_N}} .
$$
Use inverses of two in the congruence, with $A_N=1$ for
$J_N=0$. For each integer $k\ge1$ let $\mathcal C_k$
consist of the residue classes modulo $3^k$ excluding
those containing 1 or 2. Test $A_N$ itself even when
$J_N<k$. For $C\in\mathcal C_k$ take
$$
 \begin{aligned}
 R_N(C)&=(5/2)^N\mathbb E\big(A_N^{-2}[A_N\in C]\big),\\
 R_N^{r,I}(C)&=(5/2)^N a^{-2N}
       \mathbb E\big(A_N^{-2}[A_N\in C][(A_N-Y_N)/a^N\in I]\big).
 \end{aligned}
$$
Here $1/2<r<\log_3 2$ is rational, $a=3^r/2$, and $I$
is a bounded open interval with positive rational endpoints.
The interval test uses ordinary real values.

For either sequence $F$ let $\Delta F_i=F_{i+1}-F_i$.
For a finite interval $J$ of nonnegative integers and
$0<\delta<1/2$ put
$$
 E_{k,\delta}(F,J)=\int_{-\delta}^{\delta}
  \sum_{C\in\mathcal C_k}
   \left|\sum_{i\in J}\Delta F_i(C)\exp(2\pi\mathrm{i}\,i t)\right|^2dt .
$$

**Escape.** There is no escaping start if and only if
$\Delta R_i(C)\to0$ at every fixed $k,C$. If a start
escapes, for every $\delta$ as above some fixed $k$
satisfies, for all sufficiently large integers $n$,
$$
 E_{k,\delta}(R,[n,2n))\gg1,\qquad
 E_{k,\delta}(R,[0,n))\gg\ln n .
$$
The constants and $k$ may depend on the start and $\delta$.

**Cycles.** Fix $r$. There is no positive cycle of odd
frequency $r$ if and only if $\Delta R_i^{r,I}(C)\to0$
for every fixed $k,C,I$. In this case
$$
             E_{k,1/4}(R^{r,I},[n,2n))=o(n)
$$
for all fixed $k,I$. If there is such a cycle, this energy
is comparable to $n$ for some fixed $k,I$, even if other
starts escape.

Every positive start reaches one if and only if both
families of differences tend to zero at all their fixed
tests.

## What it says

For the escape test it suffices to have zero lower limit
of the block energy at each fixed $k$ on one common arc.
A lower limit of zero for the prefix energy divided by
$\ln n$ at each $k$ also suffices. The scale in the
interval test can target each rational cycle frequency
separately. Both tests use only finite words.

## What it does not give

The proof gives no upper bound that rules out escape
or an extra cycle. Pointwise decay of the differences
does not by itself imply that their block energy tends
to zero. No universal trit precision is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15319_two_ternary_cutoffs_for_misses/_proof|L15319, Section 1]]
identifies the same least positive residue and the initial
integer grid.
[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|L15320]]
studies a lower tail on uniform words.
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|L13865]]
uses the two values of an infinite series at odd returns.
[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_index|L15483]]
uses the endpoint as the Fourier index. Here the Fourier
index is the number of shortcut steps. The residue classes
stay fixed while the word length grows.

**The search behind this comparison.** On 2026-12-26 a
targeted search of the ledger, the relevant theory and
research pages, and library cards covered least positive
lifts, ternary offsets, adjacent differences, time frequencies,
low frequency arcs, $9/10$, and $(5/2)^N$. The comparison
concerns this corpus. No outside literature search was made.

## Standing

Proved, tier 0. Working notes supplied the tilted word
law, the escape argument on a short arc, and a cycle test
using the real value of an infinite series. The card
author (GPT-6) read those arguments, derived the finite
formulas and the escape proof, and derived the interval
test for each cycle frequency using the finite offset alone.
A second reader (GPT-6), independent of the writer and
the card author, read the source arguments and Sections 1–4
of the proof, including the mark at counts below $k$ and
the phase separation for a single interval. This reading
carries no independent verification record.

**Dependency roles.**
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
at tier 0 supplies the finite reciprocal sum along an
escaping orbit, so the limiting product is positive.
The card author read the statement and the elementary
argument for this bound and took the bound as input.
The stronger exponent using the Subspace Theorem is
unused. Section 1 derives the grid identity directly.

## How to verify

In the [proof](_proof.md) check that the recovered
rationals have odd denominators after division by a
power of three, and that the same unrestricted mass
bound works at every precision. Check that the Fourier
coefficients selected on disjoint blocks survive in
the full prefix. For cycles, first fix a phase and
then shrink the interval about a cycle site.
The [[theory/models_computation/tao_power_rate/L15667_time_frequencies_at_fixed_ternary_precision/evidence/_index|finite checks]]
test both weights and the recovery of short paths.

## Roadmap

An upper bound on one common arc as in the escape
test would imply
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
Sublinear block energy for all the interval tests on
$[-1/4,1/4]$ would imply
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
