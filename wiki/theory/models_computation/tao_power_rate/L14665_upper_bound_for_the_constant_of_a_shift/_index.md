---
name: theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift
desc: |
  For every shift k different from 0 the constant L(0,k) is at most
  (1+epsilon) sqrt(2H/(gamma pi)) plus a constant, with H the binary
  logarithm of |k| less gamma for each factor of two. Halving the shift
  averages the constant over powers of three. L15406 removes the
  factor sqrt(2) from the leading term.
tags: []
sources: []
id: L14665
statement: |
  Use T(2x)=x, T(2x+1)=3x+2. For an integer k different from
  0 let L(0,k) be the constant of L14311 for the pair u, u+k,
  the limit of the fair mean of |J_m(u+k)-J_m(u)| with J_m
  the number of odd inputs before step m. Let
  gamma=1-(log_2 3)/2, let v_2 be the exponent of two and put
  H(k)=log_2|k|-gamma v_2(k), which is nonnegative.
  (a) For all integers q different from 0 and v>=0,
  L(0,2^v q) is the mean of L(0,3^B q) for B binomial with
  parameters v and 1/2.
  (b) For every epsilon>0 there is C_epsilon with
  L(0,k)<=(1+epsilon) sqrt(2 H(k)/(gamma pi))+C_epsilon for
  every integer k different from 0.
  (c) For every epsilon in (0,1) there is rho_epsilon such
  that for real rho>=rho_epsilon every integer k with
  0<|k|<=2^((1-epsilon) gamma pi rho^2/2) has L(0,k)<=rho.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14558, L14664]
created: 2026-12-24T10:30:51Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/_proof|_proof]]: Iterate the halving relation. Bound the time a simple walk
spends at zero before the collapse date by its value at one
fixed date, then average the bound over the powers of three.

[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence/_index|evidence/]]: The halving identity is checked through 12 steps after the
halvings on a grid of 36 shifts. The program also checks
the mean logarithm and the comparison chain. It estimates
the mean gap from tie departures for four 512-bit shifts.

***

**The constant of the shift by $k$ is at most a fixed multiple of
the square root of $1+\log_2|k|$, with an explicit leading factor,
and factors of two in $k$ make the bound smaller.**

## Statement

On the integers let $T(2x)=x$, $T(2x+1)=3x+2$ and let $J_m(x)$
count the odd inputs $T^ix$ for $0\le i<m$. For an integer
$k\ne0$ let $L(0,k)$ be the constant of L14311 for the pair
$u,\ u+k$. It is the limit of the fair mean of
$|J_m(u+k)-J_m(u)|$. Let $v_2(k)$ be the exponent of two in $k$ and
put
$$
 \gamma=1-\tfrac12\log_23,\qquad
 H(k)=\log_2|k|-\gamma\,v_2(k)\ge0 .
$$

* **(a)** For integers $q\ne0$ and $v\ge0$,
  $$
   L(0,2^vq)=2^{-v}\sum_{b=0}^v\binom vb\,L(0,3^bq) .               \tag{1}
  $$
* **(b)** For every $\epsilon>0$ there is $C_\epsilon$ such that for
  every integer $k\ne0$
  $$
   L(0,k)\le(1+\epsilon)\sqrt{\frac{2H(k)}{\gamma\pi}}+C_\epsilon . \tag{2}
  $$
* **(c)** For every $0<\epsilon<1$ there is $\rho_\epsilon$ such
  that for real $\rho\ge\rho_\epsilon$ every integer $k$ with
  $0<|k|\le2^{(1-\epsilon)\gamma\pi\rho^2/2}$ has $L(0,k)\le\rho$.

## What it says

By L14558 the number $L(0,k)$ is the coalescence distance between
the identity and the shift by $k$. The two paths agree in every
parity until all factors of two of $k$ are used. Each common step
halves the shift or multiplies it by $3/2$ with equal chances. This
is (1). So a shift with $v$ factors of two behaves like an average
of odd multiples of powers of three, whose mean height is $H(k)$.
For $k=2^v$ this height is $(1-\gamma)v$ instead of $v$.

The factor in (2) comes from counting every step before collapse as
a move of the count gap. In the metric language, (c) says that the
ball of radius $\rho$ about the identity contains every shift of
absolute value up to $2^{(1-\epsilon)\gamma\pi\rho^2/2}$.

## What it does not give

No lower bound is given here. For almost every shift only half of
the steps before collapse are moves, and
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]]
shows that $L(0,k)$ is then smaller than the main term of (2) by
the factor $\sqrt2$. For every nonzero integer shift,
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
removes this factor from the upper bound, so no unbounded sequence
attains (2) to first order. The constants $C_\epsilon$ and
$\rho_\epsilon$ are not computed. Seeded estimates at 512 bits lie
well below the main term of (2) for the four shifts tried.

## What was on file and what is new

The theorem `pair_absolute_gap` in
`paper/parts/p02_two_starts/pair_law.tex` gives
$L(0,k)\ll\sqrt{\ln(2+|k|)}$ with a constant that is not computed.
L14135 gives the same order through its bound at finite time, and
the
[[research/basin_section_rigidity/kernel_geometry|average over shifts]]
shows that this order is attained. L14558 (e) contains one step of
(1).
[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
(b) gives, under the Subspace Theorem and in mean square over
$k\le K$, the size $\sqrt{\log_2K/(\pi\gamma)}$ of $L(0,k)$. That is
a statement about most shifts and bounds no single one. New here are
the closed form (1), the leading factor in (2) for every shift, and
its dependence on the power of two in $k$.

**The search behind "new".** On 2026-12-24 the ledger, the theory
and research pages, the library cards and the manuscript were
searched for the notations $L(0,k)$, $L(0,1)$, $L(0,2^v)$, $L_{0,k}$
and $b(p)$, for halving, two-adic height, shift constant, typical
size, the products $\pi\gamma$ and $\gamma\pi$ written in words and in
TeX, and for subadditive, factors of two and ball of radius on the pages that
speak of coalescence. No page iterates L14558 (e) into (1), and no
page bounds $L(0,k)$ for every $k$ with a stated leading factor. No
literature search was made.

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

**Derived and read.** The card's author derived the induction for
(1), the split of $\mathbb E|S_M|$ at a fixed date with the second
moment of the time at zero, the average over the powers of three
and the passage to (c). The proof cites no manuscript lemma
directly. It uses the clauses of L14558 and L14664 named next as
stated.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
supplies the one-step relation (e), iterated for (1), and the
meaning of $L(0,k)$ as a distance.
[[theory/models_computation/tao_power_rate/L14664_local_time_formula_for_the_pair_constant/_index|L14664]]
supplies the collapse date with its mean and tail in clause (a),
the formula $L(0,k)=\mathbb E|S_M|+O(1)$ in clause (b), and the
second moment of the time at zero in its proof. Through L14664 the
claim rests on the manuscript lemmas `eng_pair_chain` and
`pair_absolute_gap`, both at tier 0. No published theorem beyond
textbook probability is used, and the Subspace Theorem is not
used.

## How to verify

In the [proof](_proof.md) check that the bound for
$\mathbb E|S_M|$ splits at a fixed date and uses the second moment
on the rare late event, and that the average over powers of three
is taken under a concave function. Then run the
[[theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence/_index|evidence program]],
which checks (1) exactly at finite dates.

## Roadmap

Find the size of $L(0,2^r)$ for individual $r$. Under the finite-place
rational Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|L15407]]
counts $M^{2a+o(1)}$ exponents $0\le r<M$ with $L(0,2^r)\le M^a$
for each fixed $0<a<1/2$.
