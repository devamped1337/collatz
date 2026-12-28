---
name: theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip
desc: |
  Classify the real and 2-adic limits of positive rational
  cycle minima returning at the first coefficient dip. Every
  finite limit occurs even at full reduced denominator. Count
  completions with and without cancellation at a fixed prefix.
tags: []
sources: []
id: L15536
statement: |
  Use shortcut T on rationals of odd denominator, with parity
  of the numerator. For a binary departure word index from
  zero. Put theta=log_2 3, a_i the number of ones before i,
  A_i=3^a_i/2^i, d_i=sum_j 2^s_j/3^j over one positions s_j<i
  numbered from j=1. Take positive rational cycles of least
  period N whose minimum r has A_i>1 for 0<i<N and A_N<1.
  Put Delta=2^N-3^a_N. Full means reduced denominator Delta.
  The accumulation points of distinct (r,r) in Z_2 x R are
  exactly (z(w),v) for infinite binary w with A_i>1 for all
  i>0, z(w)=lim(-d_i) in Z_2 and lim d_i<=v in R. Even
  requiring full denominator gives the same set. For each
  such limit one can match the first k bits of w at periods
  N=theta a_k+O(sqrt k) with full denominator and r tending
  to v from above as k tends to infinity. A positive integer
  diagonal point occurs iff some positive integer orbit escapes.
  Fix 0<rho<1/theta and epsilon>0. Prescribe any prefix through
  k with A_i>1 for 1<=i<=k. Put h=log_2 A_k, t>=1 an integer,
  N=ceil(theta(a_k+t)), L=N-k. As h tends to infinity with
  t/L>=rho, the count at this N and weight a_k+t extending
  the prefix is comparable to (h/L) binom(L-1,t), also under
  d_N-d_k<=epsilon. If L/(ln N)^4 tends to infinity, the full
  proportion in the entire row is phi(Delta)/Delta+O_rho(N^-3).
  The proportion satisfying both fullness and the carry test
  is comparable to phi(Delta)/Delta. Comparison constants depend
  only on rho and, for the carry test, epsilon. [map: shortcut T]
status: proved
tier: 0
depends_on: [L6000]
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof|_proof]]: Realize the returning parity word, count positive bridges, and
choose the closing phase. Extra zeros keep the period near its
minimum while leaving room for the sieve.

[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges|bridges]]: Count positive paths with a prescribed weight and control their
occupation near zero. The probability of a forced order in a
mixed pair pays for the loss of that pair in a Fourier bound.

[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence/_index|evidence/]]: Enumerate first dips and good rotations. Compare the exact set
of surviving carries with the independent switches predicted
by the heights at pair boundaries.

***

**At one fixed 2-adic address the possible finite real limits
form a half-line whenever they exist. Requiring full reduced
denominator leaves the same limits.**

## Statement

On odd-denominator rationals use $T(u)=u/2$ for even numerator
and $T(u)=(3u+1)/2$ for odd numerator. Index a binary word of
departure parities from zero. Put $\theta=\log_2 3$ and
$\beta=1/\theta$. If the positions of ones before $i$ are
$s_1<\cdots<s_{a_i}$, write
$$
 A_i=3^{a_i}/2^i,\qquad
 d_i=\sum_{j=1}^{a_i}2^{s_j}/3^j,\qquad C_i=3^{a_i}d_i .
$$
Call a prefix **rising** if $A_i>1$ at each nonempty date
through its end. At a first dip of positive weight the prefix
through $N-1$ is rising and $A_N<1$. The returning point
$$
 r=C_N/\Delta,\qquad \Delta=2^N-3^{a_N}
$$
is the unique minimum of a positive cycle of least period $N$.
Count such cycles once each. A minimum is **full** if its
reduced denominator equals $\Delta$.

### Limits

For an infinite binary word $w$ define
$$
 z(w)=\lim_i(-d_i)\quad\text{in }\mathbb Z_2,\qquad
 D(w)=\lim_i d_i\quad\text{in }[0,\infty].
$$
In $\mathbb Z_2\times\mathbb R$ the accumulation set of
distinct pairs $(r,r)$ is exactly
$$
 \{(z(w),v): A_i(w)>1\text{ for every }i\ge1,\quad D(w)\le v<\infty\}.
 \tag{1}
$$
This holds also for full minima alone. At each such limit one
can realize the first $k$ parities of $w$ with full minima
tending to $v$ from strictly above and
$N=\theta a_k+O(\sqrt k)$ as $k\to\infty$.
The set contains a pair $(m,m)$ for some positive integer $m$
if and only if a positive integer orbit tends to infinity.

### Counts

Fix $0<\rho<\beta$ and $\varepsilon>0$. Prescribe any rising
prefix of length $k$. Set
$$
 h=\log_2 A_k,\qquad N=\lceil\theta(a_k+t)\rceil,\qquad L=N-k
$$
for a positive integer $t$. Let $\mathcal B$ consist of the
cycles above whose minimum has this prefix, least period $N$,
and weight $a_k+t$. Write $S$ for $d_N-d_k\le\varepsilon$
and $F$ for full denominator. Uniformly as $h\to\infty$ with
$t/L\ge\rho$,
$$
 |\mathcal B|\asymp_\rho\frac hL\binom{L-1}t,\qquad
 \Pr_{\mathcal B}(S)\gg_{\rho,\varepsilon}1.
 \tag{2}
$$
Use the uniform probability on $\mathcal B$. If also
$L/(\ln N)^4\to\infty$, then with $\varphi$ Euler's totient
$$
 \Pr_{\mathcal B}(F)=\frac{\varphi(\Delta)}{\Delta}
                    +O_\rho(N^{-3}),\qquad
 \Pr_{\mathcal B}(F\cap S)\asymp_{\rho,\varepsilon}
                     \frac{\varphi(\Delta)}{\Delta}.
 \tag{3}
$$

## What it says

For each rising infinite path with $D<\infty$, any open
interval meeting $(D,\infty)$ contains full minima matching
its first $k$ parities. For every sufficiently large $k$ and
a positive proportion of the integers $k\le t\le2k$ the
number in that interval has
order $(h/L)\binom{L-1}t\varphi(\Delta)/\Delta$.
The whole-row error in (3) is $O_\rho(N^{-2})$ relative.
The count in the real interval has only two-sided bounds.

## What it does not give

Finite $D$ alone is insufficient. The word starting with zero
and continuing with ones has finite $D$ and fails the first
slope test. Cycles returning after an earlier dip need the
different test in [[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|L15537]].
The integer diagonal criterion leaves escape undecided.

## What was on file and what is new

[[theory/models_computation/pair_trace/L6002_maximal_first_dip_carry/_index|L6002]]
bounds the integer starts that survive a first dip.
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001]]
relates escape to an infinite rising suffix. Here the first-dip
threshold is itself a rational minimum, and we take simultaneous
limits of these minima at one address.

[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
gives a moment rate for cancellation among primitive words.
The [[research/models_computation/tao_power_rate/exact_cycle_denominators|two-period sieve]]
studies the gcd after a forced divisor. Here one prescribes
the prefix and keeps positivity at every intermediate date.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for first dips, first
contractions, rational cycle minima, accumulation sets,
prescribed prefixes, $2^N-3^K$, $\gcd(C_N,\Delta)$, full
denominators, and $\varphi(\Delta)/\Delta$. This is an internal
comparison. There was no outside literature search or priority claim.

## Standing

Proved at tier 0. An Astra working text gave the first-dip
description, counts, and approximation by appending ones and
zeros. A second Astra reader examined the full argument
independently of the writer and the card author. The Astra card
author read the whole text, derived the estimates, and combined
the count with extra initial zeros to get the short period
bound with full denominator. No independent verification record
is filed.

**Dependency roles.** Only the implication from escape uses
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 at tier 0]],
for the reciprocal sum on distinct integer segments.
The [[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|centered positive walk estimates]]
and the pair argument credited to Hong in
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof|Lemma 2 of L14507]]
supply methods. The proof derives both variations, including
the cost of forced orientations, without importing a sieve
or a conditioned limit theorem.

## How to verify

Check the [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof|proof]]
at the endpoint $v=D$ and distinguish the two counting events.
In the [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges|bridge estimates]]
check the drift bound, the forward pair boundaries, and the
placement of the indicator in the character average.
The [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/evidence/_index|finite checks]]
test the word and pair identities by exact arithmetic.

## Roadmap

The characterization is complete at author standing.
The [[research/spine_potential/no_divergent_orbit_l529/leads/chi_finiteness_reformulation/_index|coefficient stopping problem]]
still requires excluding an exceptional integer path.
