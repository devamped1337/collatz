---
name: theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels
desc: |
  A ladder kernel contracts in mean on ternary integers.
  Its finite positive fixed measures on odd integers detect
  escape. A compact change detects all failures to reach
  one. Two finite sums test the distinction, with no
  decision on whether their limits vanish.
tags: []
sources: []
id: L16132
statement: |
  For positive shortcut T (halve evens, send odd x to
  (3x+1)/2) put S_i=5J_i-3i, J_i the odd count in the
  first i departures, E the positive starts with S_i>=0
  for every i. Use the same score on bit words, 1 for odd.
  Take all words w of length t>=1 with S_t>=0 and S_i>S_t
  for 0<i<t. Write x_w(y) for the affine inverse from y,
  admissible when integral, l_w=3^J_t/2^t. On positive
  odds define Bf(y)=sum_w l_w f(x_w(y)) over admissible
  words. Define K by replacing l_w by y/x_w(y) and requiring
  y,x_w(y)>16. Both have uniform exponential row tails
  in t and K-B is compact on bounded functions. On ternary
  integers with Haar probability m and ternary admissibility,
  integral Bf dm=p integral f dm for f>=0, where
  p=sum_w 2^(-t)<1.
  E consists of odd starts above 16 and has finite reciprocal
  sum. Each x in E has exactly one word transition to E.
  For A=K,B set D_K(x)=1 and D_B(x)=product of 3v/(3v+1)
  over all odd departures v from x, counting repeats.
  All finite nonnegative countably additive A*-fixed
  measures on positive odds have masses c_C D_A(x)/x on
  E and zero elsewhere, with arbitrary nonnegative constants
  per undirected transition component C giving finite total.
  M_A=sum_(x in E) D_A(x)/x is positive for K exactly when
  some start misses one, for B exactly when some start escapes.
  Restrict A to words of length <=n^2. Sum its nth power
  applied to 1 divided by y over odd 16<y<=2^n to get F_n.
  Call the same sum with S_i(y)>=0 through i=n^3 G_n.
  Then lim G_n=M_A<=liminf F_n<=limsup_N (sum_(n=1)^N F_n)/N
  <=C M_A for an absolute C. [map: positive shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_proof|_proof]]: Read each factor backwards to its first weak ascent.
Bound long words by parity counting on a short source
interval. Recover the support of a fixed measure from
its atoms and count possible exit dates in the finite sums.

[[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence/_index|evidence/]]: Compare ladder words on full ternary classes and
multiword inverse sums with direct forward paths.

***

**The same word test detects escaping orbits with slope weights
and every failure to reach one with exact reciprocal weights.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
Write $J_i$ for the count of ones among the first $i$ bits,
taking the parities of the departing sites on a path. Put
$$
 S_i=5J_i-3i,\qquad E=\{x\ge1:S_i(x)\ge0\text{ for all }i\}.
$$
Use all nonempty words $w$ of length $t$ such that
$S_t\ge0$ and $S_i>S_t$ for $0<i<t$. Put $l_w=3^{J_t}2^{-t}$.
Read $w$ backwards from $y$ using $v\mapsto2v$ for zero
and $v\mapsto(2v-1)/3$ for one. Write $x_w(y)$ for the result.
Use the word only when this is integral.

On positive odd integers define
$$
 \begin{aligned}
 Bf(y)&=\sum_w l_w f(x_w(y)),\\
 Kf(y)&=\sum_{w:\ y>16,\ x_w(y)>16}\frac{y}{x_w(y)} f(x_w(y)).
 \end{aligned}                                                     \tag{1}
$$
In either sum the total row weight at lengths above $L$ is
$O(e^{-cL})$ uniformly in $y$, for some $c>0$. The difference
$K-B$ is compact on bounded functions with the supremum norm.
On $\mathbb Z_3$ use the first sum with integrality in $\mathbb Z_3$.
For Haar probability $m$ and nonnegative measurable $f$,
$$
           \int Bf\,dm=p\int f\,dm,\qquad
           p=\sum_w 2^{-|w|}<1,                                  \tag{2}
$$
summing over all the words for $p$.

The set $E$ consists of odd integers above $16$ and
$\sum_{x\in E}1/x<\infty$. Every $x\in E$ has a unique
transition along such a word to another site of $E$,
allowing the same site. Use the connected components of
these transitions with direction ignored. Put
$$
 D_K(x)=1,\qquad
 D_B(x)=\prod_{i\ge0:\ T^ix\ {\rm odd}}
                    \frac{3T^ix}{3T^ix+1},\qquad
 M_A=\sum_{x\in E}\frac{D_A(x)}x\quad(A=K,B).
$$
All finite nonnegative countably additive measures on
positive odd integers satisfying $\int Af\,d\mu=\int f\,d\mu$
for every bounded $f$ are precisely
$$
       \mu(\{x\})=c_C D_A(x)/x\quad(x\in C\subset E),              \tag{3}
$$
zero off $E$, with arbitrary nonnegative constants per
component giving a finite sum. For $K$, $M_K>0$ exactly when
some start never reaches one. For $B$, $M_B>0$ exactly when
some orbit escapes, meaning it tends to infinity.

Let $A_L$ keep the words of length at most $L$ in (1). Put
$$
 F_n=\sum_{\substack{16<y\le2^n\\y\ {\rm odd}}}
                  \frac{(A_{n^2}^{\,n}1)(y)}y .
$$
Define $G_n$ by restricting this sum to $y$ with $S_i(y)\ge0$
for $1\le i\le n^3$. For both choices of $A$, with an absolute $C$,
$$
 \lim_n G_n=M_A\le\liminf_n F_n\le
       \limsup_{N\to\infty}\frac1N\sum_{n=1}^N F_n\le C M_A.         \tag{4}
$$

## What it says

A nonzero fixed measure in (3) is equivalent to a positive
lower limit in (4). The untested sum $F_n$ needs only the
inverse words. The terminal test in $G_n$ gives convergence.

## What it does not give

The mean contraction (2) leaves individual integer targets
uncontrolled. Neither the vanishing of $M_A$ nor convergence
of the untested $F_n$ is asserted.

## What was on file and what is new

The ledger includes critical returns for steps $1,-1$ in
L15879 and a reversed excursion test for extra cycles in
L15884. L16092 studies inverse gaps without a score test.
Here the steps are $2,-3$. The same transitions
give two fixed measure classifications and two finite tests
distinguished by the correction for the affine offset.
The comparison is confined to the corpus.

## Standing

Recorded at tier 0. The GPT-6 card author read the working
argument on ladder words and derived the proof here, including
the cutoff at $16$. The reading is an author check. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof uses no other claim as an input.

## How to verify

In the [proof](_proof.md) check the reversed first ascent,
the support forced by the equation at a single atom, and
the distinction between fixing a duration and fixing a
number of words. The
[[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/evidence/_index|finite checks]]
compare the two weighted expansions with forward paths.

## Roadmap

The fixed measures and limit comparisons are determined.
Bounding the mass at the least representatives in (4)
remains open.
