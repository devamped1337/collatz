---
name: theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant
desc: |
  The pair constant L(a,I) is, up to a bounded error, the mean absolute
  value of a simple walk from a, stopped after the moves of the count gap
  made before the normalized intercept is at most five. The number of these
  moves is not determined for a given pair.
tags: []
sources: []
id: L14664
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 and let J_j count the odd
  inputs before step j. Fix integers a>=0 and I, not both
  zero, and let L(a,I) be the constant of L14311 for the
  pair u, v=3^a u+I. Take u with independent fair binary
  digits, put D_j=a+J_j(v)-J_j(u) and a_j=|D_j|. Let X_j
  be T^j v if D_j>=0 and T^j u if D_j<0, let Y_j be the
  other of these two sites, and put rho_j=|X_j-3^(a_j) Y_j|/3^(a_j). Let chi
  be the first j with rho_j<=5, M the number of j<chi with
  D_(j+1) different from D_j, and N the number of j<chi
  with D_j=0 and D_(j+1) different from 0. Let
  gamma=1-(log_2 3)/2.
  (a) There are C and, for each delta>0, C_delta, such that
  E chi<=C(1+h) and Pr(chi>(1+delta)h/gamma)<=C_delta/h for
  all real h>=1 and all (a,I) with |I|<=2^h 3^a.
  (b) On the same experiment, extended by independent fair
  signs, there is a simple symmetric walk S from 0 for
  which M is a stopping time with E M<=E chi and
  D_chi=a+S_M. Moreover E|a+S_M|=a+E N and
  0<=L(a,I)-E|a+S_M|<=C with C absolute.
  (c) For every simple symmetric walk S from 0, every
  stopping time M of finite mean of a filtration for which
  the next step is independent of the past, and all
  integers a>=0, n>=1, with Delta=E|M-n|, the difference of
  E|a+S_M| and E|a+S_n| is at most
  C(1+Delta^(2/3) n^(-1/6)) in absolute value, C absolute.
  For even n>=4 and even b with 2<=b<=sqrt(n) some stopping
  time M>=n has Delta<=b^3/sqrt(n) and
  E|S_M|-E|S_n|>=b^2/(8 sqrt(n)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14311, L14558]
created: 2026-12-24T10:28:23Z
updated: 2026-12-26T03:08:32Z
---

# theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_proof|_proof]]: A random walk with independent multipliers bounds the
normalized intercept and gives the collapse time. Optional
stopping at the moves counts the departures from a tie. A
bound for the walk near zero compares two stopping times.

[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence/_index|evidence/]]: Exact enumeration checks the one-step relations of a pair,
the two mean identities at the collapse date cut at a fixed
date, and the example for two stopping times. The bound on
departures after the collapse date is not checked.

***

**The constant for permanent failure of an affine pair is the
mean absolute value of a simple walk at one stopping time, up to
a bounded error.**

## Statement

On the integers and on $\mathbb Z_2$ let $T(2x)=x$,
$T(2x+1)=3x+2$, and let $J_j(x)$ count the odd inputs $T^ix$ for
$0\le i<j$. Fix integers $a\ge0$ and $I$ with $(a,I)\ne(0,0)$.
Let $L(a,I)$ be the constant of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
for the pair $u$, $v=3^au+I$. Take $u$ with independent fair
binary digits and put
$$
 D_j=a+J_j(v)-J_j(u),\qquad a_j=|D_j|,\qquad
 \gamma=1-\tfrac12\log_23 .
$$
The *adjusted counts* are $a+J_j(v)$ and $J_j(u)$. Let $X_j$ be
the site at date $j$ on the path with the larger adjusted count
and $Y_j$ the site on the other path, with $X_j=T^jv$ at a tie.
The *normalized intercept* is $\rho_j=|X_j-3^{a_j}Y_j|/3^{a_j}$.
Let $\chi$ be the first date with $\rho_j\le5$, the *collapse
date*. A *move* is a date $j$ with $D_{j+1}\ne D_j$, and a
*departure from a tie* is a move with $D_j=0$. Let $M$ and $N$
count the moves and the departures from a tie at dates $j<\chi$.

* **(a)** There are $C$ and, for each $\delta>0$, $C_\delta$ with
  $\mathbb E\chi\le C(1+h)$ and
  $\Pr(\chi>(1+\delta)h/\gamma)\le C_\delta/h$
  for every real $h\ge1$ and all $(a,I)$ with $|I|\le2^h3^a$.
* **(b)** On the same experiment, extended by independent fair
  signs, there is a simple symmetric walk $S$ from $0$ and a
  filtration for which $S$ has independent fair increments and
  $M$ is a stopping time, with $\mathbb EM\le\mathbb E\chi$ and
  $D_\chi=a+S_M$. Moreover
  $$
   \mathbb E|a+S_M|=a+\mathbb EN,\qquad
   0\le L(a,I)-\mathbb E|a+S_M|\le C                             \tag{1}
  $$
  with $C$ absolute.
* **(c)** Let $S$ be any simple symmetric walk from $0$ and $M$
  any stopping time of finite mean, for a filtration in which the
  next step is independent of the past. For integers $a\ge0$ and
  $n\ge1$ put $\Delta=\mathbb E|M-n|$. Then
  $$
   \bigl|\mathbb E|a+S_M|-\mathbb E|a+S_n|\bigr|
       \le C\bigl(1+\Delta^{2/3}n^{-1/6}\bigr)                   \tag{2}
  $$
  with $C$ absolute. For even $n\ge4$ and even $b$ with
  $2\le b\le\sqrt n$ some stopping time $M\ge n$ has
  $\Delta\le b^3/\sqrt n$ and
  $\mathbb E|S_M|-\mathbb E|S_n|\ge b^2/(8\sqrt n)$.

## What it says

The gap between the two adjusted counts changes only at moves,
and at the moves it is a simple walk. By L14311 the constant
$L(a,I)$ is $a$ plus the mean number of departures from a tie
over all dates. Clause (b) cuts this count at the collapse date.
What comes later is bounded, and what comes earlier is the mean
time that the walk spends at zero before the random number $M$ of
steps, its local time. For the shift by $k\ne0$ this reads
$$
 L(0,k)=\mathbb E|S_M|+O(1),\qquad
 \mathbb E|S_M|=\mathbb E\,\#\{0\le i<M:\ S_i=0\}.
$$
So the size of $L(0,k)$ is decided by the law of the number of
moves made while the normalized intercept is still large.

Clause (a) bounds the time this takes. In the comparison chain
the multiplier has expected binary logarithm $-\gamma$. Controlling
the additive term gives collapse from height $2^h$ by time
$(1+\delta)h/\gamma$ with probability tending to one for each
fixed $\delta>0$.

Clause (c) replaces the random number of moves by a fixed number.
If the moves before collapse for the shift $k$ have mean $\tau\ge1$
and $\mathbb E|M-\tau|\ll\sqrt\tau$, it gives
$L(0,k)=\sqrt{2\tau/\pi}+O(\tau^{1/6})$. The second half of (c)
shows that $\Delta\asymp\sqrt n$ alone cannot give an error
smaller than $n^{1/6}$ for general stopping times.

## What it does not give

The law of $M$ is not found for any given pair. Clause (b) does
not say that $M$ is close to its mean. The sharp example in (c) is
a stopping time of a simple walk and is not the number of moves of
a pair. Whether $L(0,k)-\sqrt{2\tau/\pi}$ stays bounded over all
$k$ remains open. The constant $5$ in the collapse date is one
convenient choice. No bound here is optimized. The statement
concerns fair digits only and says nothing about which orbits
reach 1.

## What was on file and what is new

L14311 gives $L(a,I)$ as a limit of fair means and as the full
series of departures. The theorem **The expected number of
departures from a tie**, `pair_absolute_gap` in
`paper/parts/p02_two_starts/pair_law.tex`, bounds $L(a,I)-a$ by a
constant times $\sqrt{\ln(2+|I|/(1+3^a))}$. Its proof compares
$L$ with the mean absolute gap at a fixed date $j$. The error is
of the order of the probability that the pair has not coalesced
plus the mean square root of the normalized intercept. The display
`two_paths_common_bits_walks` in
`paper/parts/p07_machinery/two_paths_common_bits.tex` already
writes the gap as a simple walk run at its moves.

Here the comparison is made at the collapse date. The error is
then bounded for every pair, and the main term depends only on a
simple walk and one stopping time. Clause (c) concerns simple
walks alone.

[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
finds the size of $L(0,k)$ for typical shifts from the mean square
change of a mark, under the Subspace Theorem. It does not write
$L(a,I)$ through a stopped walk, and nothing here is taken from it.

**The search behind "new".** On 2026-12-24 the ledger, the theory
and research pages, the library cards and the manuscript were
searched for local time, Tanaka, Anscombe, departures from a tie,
collapse date, normalized intercept, time at zero, the notations
$L(0,k)$, $L(0,1)$, $L_{0,k}$ and $b(p)$, and for stopping time,
clock and count gap on the pages that speak of coalescence. No page
gives $L(a,I)$ as the mean of a walk at one stopping time with a
bounded error, and none compares two stopping times of a simple walk
as in (c). No literature search was made.

## Standing

Proved, tier 0. No verification record is filed, and no reading
named below is a review under the verification rules.

**Origin and readers.** The statement and its argument come from a
working text written by a language model, Claude Opus. A second
reader, a separate session that started without the writer's context
and was charged to refute the text, read it. The card's author,
another separate session, took no part in the working text or in its
check and derived the [proof](_proof.md) for this card. A further
separate session, also without earlier context, rederived each step
of that proof and ran the evidence program before the card was filed.
All of them are Claude Opus (versions 5.5 and 5.6). Every reader is a
language model in its own context, and none is a human reader. The
writer, the readers and the card's author are one model family in
separate contexts.

**Derived and read.** The card's author derived the one-step
relations for the normalized intercept, the drift at the threshold
$5$, the mean and the tail of the collapse date, the walk of the
moves with its stopping time, the identities for the time at zero,
the comparison (2) and its example. The manuscript lemmas
`eng_pair_chain` and `pair_absolute_gap` are taken as stated. The
proof of `pair_absolute_gap` was read once by the reader of the
card's proof and was not derived again.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
supplies the constant $L(a,I)$ on fair digits, its formula as $a$
plus the mean number of departures from a tie, and the restart of
a pair at a date. Its clauses on positive integers are not used.
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
supplies the five cases of one fair step behind its clause (e),
from which the recursion for the normalized intercept follows.
Two lemmas of the manuscript are used. The pair chain
`eng_pair_chain` in
`paper/parts/p07_machinery/two_paths_common_bits.tex` gives that a
move is announced by the bits already read and has a fair sign.
The theorem `pair_absolute_gap` bounds the mean number of
departures after the collapse date. All these inputs are at tier 0.
No published theorem beyond textbook probability is used, and the
Subspace Theorem is not used.

## How to verify

In the [proof](_proof.md) check that $M$ is a stopping time of
the walk: whether move $i+1$ happens before collapse is decided
before its sign is read. Check the drift of the logarithm at the
constant $5$, and in (c) the bound for the probability that the
walk stops inside the strip. Then run the
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/evidence/_index|evidence program]],
which checks the one-step bounds and the stopped identities by
complete enumeration.

## Roadmap

Decide whether $L(0,k)=\sqrt{2\,\mathbb EM/\pi}+O(1)$ for every
$k\ne0$. Find the law of $M$ for shifts with a large power of two,
such as $2^r$ and $2^r+1$, where the moves are not spread evenly
over the dates.
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]]
finds $M$ to first order for almost every shift, and
[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_index|L14665]]
bounds it for every shift.
