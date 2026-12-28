---
name: theory/models_computation/L15363_two_confined_power_counts
desc: |
  Every interval of length X>=2 has O(X^0.483463) possible Mahler
  floors and O(X^0.277801) positive starts in the shortcut blocks
  101 and 110, at explicit finite deadlines. The same bounds
  hold for infinite followers. Neither bound gives exclusion.
tags: []
sources: []
id: L15363
statement: |
  Let I be any real interval of length X>=2. All bounds are
  uniform in I, with ineffective implied constants.
  (a) Put h=ceil(log_2 X), N=h+floor(5h(log_2 3)/21).
  The number of distinct floors of positive reals xi in I
  with fractional part of xi (3/2)^i below 1/2 at all integers
  0<=i<=N is O(X^0.483463). With the test for all integers i>=0
  the bound counts the reals themselves. The reciprocals of all
  infinite solutions, with zero adjoined, have upper box dimension at
  most 483463/1483463.
  (b) Fix any odd integer c. On integers let T_c(x)=x/2 for
  even x and (3x+c)/2 for odd x. Put lambda=105664167/10^8,
  D=70/(27 lambda)+(1+lambda+lambda^2+lambda^3)/
  (lambda+lambda^2+lambda^3), h=ceil(log_8 X),
  N=h+floor(h/(D-1)). Count positive integers x in I whose
  first 3N departure parities (1 odd) are N blocks from
  {101,110} and with T_c^(3N)(x) odd. Their number is
  O_c(X^0.277801). This also bounds the count for N+1 blocks
  without the endpoint condition, and for infinite words.
  The finite bound with odd endpoint is not uniform in c.
  [map: powers of 3/2 and shortcut T_c, ordinary T at c=1]
status: proved
tier: 0
depends_on:
  - L14499
  - L15362
created: 2026-12-26T09:42:14Z
updated: 2026-12-26T20:17:45Z
---

# theory/models_computation/L15363_two_confined_power_counts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15363_two_confined_power_counts/_proof|_proof]]: Separate integer differences of disjoint blocks. For Mahler
words combine three early moments with the strict terminal
count. For the binary alphabet sum Fourier weights in two
different residue systems.

[[theory/models_computation/L15363_two_confined_power_counts/evidence/_index|evidence/]]: Check five folded norm inequalities, the two exponents and
finite coding examples by integer and rational arithmetic.

[[theory/models_computation/L15363_two_confined_power_counts/separation|separation]]: Separation of a fixed number of modular block phases. A congruence
lattice supplies a hyperplane with a small integer normal. The proof
uses an auxiliary polynomial and gives no effective cutoff.

***

**Upper bounds in translated intervals have exponents $0.483463$
for Mahler's test and $0.277801$ for the shortcut blocks $101,110$.**

## Statement

Let $I$ be any real interval of length $X\ge2$. The implied
constants are uniform in its location and ineffective.

**(a) Mahler's test.** Write $h=\lceil\log_2 X\rceil$ and
$N=h+\lfloor5h(\log_2 3)/21\rfloor$. For positive $\xi\in I$
require
$$
 \{\xi(3/2)^i\}<1/2\qquad(0\le i\le N),
$$
where $i$ is integral and braces denote fractional part.
Only $O(X^{0.483463})$ distinct values of $\lfloor\xi\rfloor$
occur. If $Z$ is the set of positive reals passing the test
for every integer $i\ge0$, then
$$
 \#(Z\cap I)\ll X^{0.483463},\qquad
 \overline{\dim}_{\rm B}(\{0\}\cup Z^{-1})
 \le \frac{483463}{1483463}<0.325902
$$
with $Z^{-1}=\{1/\xi:\xi\in Z\}$.

**(b) Two shortcut blocks.** Fix an odd integer $c$. On the
integers let $T_c$ halve an even input and send an odd $x$
to $(3x+c)/2$. The ordinary shortcut is $T_1$. Put
$$
 \lambda=\frac{105664167}{10^8},\qquad
 D=\frac{70}{27\lambda}
    +\frac{1+\lambda+\lambda^2+\lambda^3}
           {\lambda+\lambda^2+\lambda^3},
$$
$$
 h=\lceil\log_8 X\rceil,\qquad N=h+\lfloor h/(D-1)\rfloor .
$$
There are $O_c(X^{0.277801})$ positive integer starts in $I$
whose parities at dates $0,\ldots,3N-1$ form $N$ successive
blocks from $\{101,110\}$ and whose state at $3N$ is odd.
Here 1 denotes odd. This bounds the count for $N+1$ blocks
with no endpoint condition and hence for infinite words.
The finite estimate with the endpoint condition fails with
a common constant for all odd $c$.

## What it says

Write $q=2$ in (a) and $q=8$ in (b). Each word of length
$N$ specifies one initial residue modulo $q^N$, for the
floor in (a) or for $(x+7c)/2$ in (b). An interval of $q^h$
consecutive integers occupies just a fraction $q^{h-N}$
of this period. The proof bounds how many of the words
can fall there, even in the most favorable translate.
Both deadlines satisfy $N<7h/5$.

## What it does not give

In (a) the finite test can admit intervals of reals.
In (b) the endpoint parity matters in coding the last triple.
For instance $x=1$ under $T_1$ starts with $101$ and reaches
2 at date three. Neither power bound excludes a single
infinite solution or gives a matching lower bound.

## What was on file and what is new

[[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
gives exponent $0.485938$ at the deadline in (a) under the
finite-place rational Subspace Theorem. We keep its estimate
for the early blocks and use the exact strict language in
the final block.
[[theory/models_computation/L14479_mahler_three_halves_count/_index|L14479]]
gives $0.498914$ at an asymptotically shorter deadline.

For $c=1$,
[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722(b)(i)]]
gives exponent $0.277809$ for infinite words up to $X$
under a finite-place theorem. We retain the two middle
blocks, their cyclic projections, and the four unequal
terminal weights. The new estimates sum Fourier weights
modulo powers of nine in the middle and powers of eight at
the end. The same bounds apply to all translates at the
finite deadline. Both parts use a
[[theory/models_computation/L15363_two_confined_power_counts/separation|separation argument for these fixed systems of forms]].

The box argument also bounds the number of widely separated
exceptional scales in fixed dimension.
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_index|L15386 uses that count to compute a cutoff for polynomial sampling]].
A failure on the selected observations would require too many
exceptional scales in one sample. The count does not locate
the last exceptional scale or make the constants in (a) and
(b) effective.

**The search behind "new".** The repository search on
2026-12-26 covered the ledger, theory, research, and library
Markdown for the counts at $9/8$, confined rational bases,
the exponents $0.485938$, $0.48349$, $0.48346$, and $0.27780$
as decimal prefixes, and the collision rate prefix $2.57222225$.
The comparison is local. No literature survey was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The two counts and
the separation argument come from a supplied working text.
An anonymous reader reported on both counts and identified
a column-count error in the polynomial argument. The model
and independence of that reader are unestablished. Separate
Astra readers reconstructed the two counts with the stronger
early estimate, checked the moment and projection steps,
and derived the separation argument with the corrected sum
over columns. One recomputed the five finite norm bounds
and the logarithms and supplied the example with
varying $c$. The card authors derived the counts, including
the transfer to odd $c$, and the fixed-form separation proof.
The two numerical inputs for (a) are taken at their recorded
standing. No independence from the writers or card authors
is presumed for the readings. No verification record or
formal proof is claimed.

**Dependency roles.**
[[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
supplies only the left inequality in (1) of its proof, from
its integer certificate (4). Its separate Diophantine
hypothesis occurs later in that proof and is unused here.
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(d)]]
bounds the modular fourth moment on strict words in (a).
Both inputs are tier 0. Part (b) uses the five finite
inequalities proved here. The other links are comparisons.

## How to verify

Read the [[theory/models_computation/L15363_two_confined_power_counts/_proof|counting proof]]
and the [[theory/models_computation/L15363_two_confined_power_counts/separation|separation lemma (S)]].
For (a) check the
[[theory/models_computation/L14499_coupled_mahler_count/evidence/_index|early witness at depth five]]
and the
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|terminal graph bounds]]
with their own full replays. For the
[[theory/models_computation/L15363_two_confined_power_counts/evidence/_index|five binary norm certificates and scalar bounds]]
run from the repository root

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15363_two_confined_power_counts/evidence/main.py
~~~

## Roadmap

[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_index|L15574]]
uses the same separation lemma and terminal rate as (a).
Controlling the differences of pairs as well as their first
members gives exponent $0.473610$ through
$\lfloor847h/625\rfloor$, hence also at the deadline in (a).

[[theory/models_computation/L15576_weighted_counts_for_two_parity_blocks/_index|L15576]]
uses the same separation for the blocks in (b). It gives
$0.264721$ at the deadline of (b) without an endpoint
test and $0.262768$ at a longer deadline.

The counts leave
[[problems/diophantine/mahler_three_halves_problem/_index|Mahler's existence question]]
and the
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|positive integer exclusion in L9960]]
undecided. In the latter case the least positive start
passing $n$ blocks would have to tend to infinity to give
exclusion. An upper bound on how many starts pass in each
interval does not give that lower bound.
