---
name: theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class
desc: |
  For words with sublinear prefix discrepancy the conditional
  entropy bound holds in every ternary class. It gives the
  binary prefix dimension at each unit root through the
  solution of p 3^p = 1. The proof assumes the rational
  Subspace Theorem.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), Subspace Theorem, p. 741."
id: L15468
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Let 0<p<=p_0 with p_0 3^(p_0)=1 and f(p)=H_2(p)-p log_2(3)
  in bits. A random forward binary word W of length n has
  fixed count k and ones at 0<=i_1<...<i_k<n. Write
  R=sum_{j=1}^k 2^(i_j) 3^(k-j) mod 3^k. For every sequence
  of laws with max_{0<=j<=n} abs(K_j-pj)=o(n) uniformly on
  the support, where K_j counts ones through j bits,
  H(W given R)<=n f(p)+o(n).
  Thus each residue class under this restriction has size at
  most 2^(n f(p)+o(n)), uniformly in the residue. In inverse
  order use 0:z->2z and 1:z->(2z-1)/3, staying in Z_3.
  For k/n->p and C_n->infinity with C_n=o(n), at every ternary
  unit root the number of length n words with k ones and
  prefix counts J_j within C_n of j k/n for 0<=j<=n is
  2^(n f(p)+o(n)), uniformly in the root. At each unit root
  the infinite words with J_j/j->p have Hausdorff and packing
  dimensions f(p) for distance 2^(-j) at common prefix length
  j. Both conclusions hold also with unit states and real
  offset sum_i 3^(i-1)2^(-S_i)<=eta for any fixed eta>0,
  where S_i are the inverse one positions counted from one,
  and with last bit one in the finite case. The upper
  bounds hold for all roots in Z_3. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14302, L15041]
created: 2026-12-26T08:04:20Z
updated: 2026-12-26T08:52:31Z
---

# theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_proof|_proof]]: Penalize dependence between blocks by giving the trits
weight less than one. A binary entropy inequality then
permits replacement by independent integers. The Subspace
Theorem separates their marked sums at fixed block count.

[[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence/_index|evidence/]]: Exact tests of the slope bracket, the entropy inequality
for independent bits, and the ternary root and binary
subtraction formulas for short words.

***

**A bound for every input law controls even the largest
class of words near a given slope.**

## Statement

Use the shortcut map $T(2z)=z$, $T(2z+1)=3z+2$. Put
$$
 \theta=\log_2 3,\qquad f(p)=H_2(p)-\theta p,\qquad
 p_0 3^{p_0}=1,\quad 0<p_0<1,
$$
where $H_2$ is binary entropy in bits. The root is unique by
monotonicity and $0.5478<p_0<0.5479$. Assume the rational
Subspace Theorem at $\infty,2,3$. Fix $0<p\le p_0$.

For a binary word $W$ write $K_j$ for the count of ones among
its first $j$ bits, $k=K_n$ for the total, and
$$
 \Delta_p(W)=\max_{0\le j\le n}|K_j-pj|.
$$
Write $[x]_m$ for the least nonnegative residue modulo $m$.
In forward order, with ones at $0\le i_1<\cdots<i_k<n$, set
$$
 P(W)=\sum_{j=1}^k 2^{i_j}3^{k-j},\qquad R_W=[P(W)]_{3^k}.
$$
For any prescribed $b_n=o(n)$, take any input law with
fixed count $k$ and $\Delta_p(W)\le b_n$ throughout its
support. Uniformly in the count and the law,
$$
                     H(W\mid R_W)\le n f(p)+o(n).
$$
Equivalently, under this count and discrepancy restriction
each class of $R_W$ has at most $2^{n f(p)+o(n)}$ words,
uniformly in the class.

From a root $y\in\mathbb Z_3$ read in inverse order with
moves $0:z\mapsto2z$ and $1:z\mapsto(2z-1)/3$. Require the
successive states to be ternary integers. Write $J_j$ for
the count of ones through inverse time $j$, $S_i$ for the
time of the $i$th one starting at one, and
$$
                         U=\sum_i 3^{i-1}2^{-S_i}
$$
for the real offset over all the ones in the word.

* For $k/n\to p$, $C_n\to\infty$, and $C_n=o(n)$, count the
  length $n$ words with $J_n=k$ and $|J_j-jk/n|\le C_n$
  for $0\le j\le n$. The count is $2^{n f(p)+o(n)}$
  uniformly over ternary unit roots.
* At each ternary unit root the infinite words with
  $J_j/j\to p$ have Hausdorff and packing dimensions $f(p)$
  for distance $2^{-j}$ at common prefix length $j$.

Both conclusions allow the additional requirements of unit
states and $U\le\eta$ for any fixed $\eta>0$, with the last
bit one in the finite case. The upper bounds hold at every
ternary root without these requirements.

## What it says

The upper bound allows rare residues and low entropy input.
With a growing sublinear allowance, the largest and
smallest counts over unit roots have the same exponential
rate. In the dimension formula, the errors $J_j-pj$ can be
unbounded and no common rate of convergence is required.

## What it does not give

A count at time $n$ alone does not impose the prefix condition.
For example, take $n=4m$, $k=2m$, and append $m$ ones to
each forward word of length $3m$ with $m$ ones. At least
$\binom{3m}{m}/3^m$ prefixes share a residue modulo $3^m$.
They give a single final residue modulo $3^{2m}$ by the
concatenation formula. By the binomial estimate their
lower rate per site is at least
$\tfrac34 f(1/3)=\tfrac12\log_2(3/2)>f(1/2)$.
Their discrepancy from slope $1/2$ is at least $m/2$.

The entropy inequality need not be sharp for an individual
law. The dimension conclusion gives no frequency bound for
a particular path and no descent result on positive starts.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_index|L15051]]
gives an entropy formula for input of asymptotically full
entropy at the prescribed count. It allows additional trits
and observed intervals of bits. Its tail estimate for a
sampled class can leave exceptional classes. Here the
observation is just the $k$ trits. The support follows a
line up to sublinear error. Any law on the allowed words
is permitted.

[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
already bounds the entropy at one target sharply through
$1/3$. Its counterexamples above $1/3$ concern marginal
probabilities. [[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
gives the Hausdorff dimension at every unit root on the
subset with bounded discrepancy, and at almost every root
for the full frequency set. Here both dimensions hold for
the full frequency set at each unit root through $p_0$.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown pages were searched
for L14302, L15041, L15051, bounded discrepancy, inverse
frequencies, limiting frequency, binary prefix dimension,
packing dimension, upper box dimension, maximum class size,
conditional entropy with ternary digits, forms of
$H_2(p)-\theta p$ and $p3^p=1$, and the digits
$0.54780$. The comparison is with the corpus only. No
outside literature search was made.

## Standing

Author-recorded at tier 0 on the stated hypothesis.
An Astra author supplied the arbitrary-law argument and
the Hausdorff dimension application in a working text.
Another Astra author used the upper box bound on each
part of a countable cover for packing dimension. A second
Astra reader, independent of the writers and the card's
author, read the entropy argument in full and checked the
endpoint, replacement, separation, and covering steps.
The card's author (Astra) read that text and the packing
argument, derived the proof here, conditioned directly on
a fixed number of block counts, and used the one-target
bound for the small slopes. The cited inputs are used at
their recorded standing. No independent verification
record is filed.

**Dependency roles.** The concave bound in
[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
at tier 0 gives the upper estimate through $1/3$ after
lifting a class to a common positive target.
[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
at tier 0 gives the finite minimum and the dimension lower
bound with the unit and offset restrictions. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
has read status **claims checked**. It is assumed for the
separation of the marked sums with a fixed number of blocks at
$\infty,2,3$. The separation argument of L15051, at tier 0
under the same theorem, is derived here with a different
mark probability. Its sampled class estimate is not used.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_proof|proof]]
check the cost of replacing the conditional bit laws in
Section 2 and the factor $1-\tau$ in Section 3. Keep the
number of blocks fixed during separation. In Section 7
take the union over starting depths only after bounding the
dimension for each depth threshold. The
[[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence/_index|finite checks]]
test the binary comparison, the residue and carry identities,
and the bracket on the slope.

## Roadmap

[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_index|L15471]]
gives an elementary proof of the conditional entropy upper bound
for $1/2\le p\le p_0$ by taking the constant prediction $p$.
It also gives an upper bound beyond $p_0$ that exceeds $f(p)$.

The pointwise bit inequality forces its coefficient on a
deterministic input. Extending this argument past $p_0$
would require taking more of the word structure into account
or changing the comparison.
