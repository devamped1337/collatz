---
name: theory/models_computation/tao_power_rate/L16078_tame_descent_windows
desc: |
  A finite set of separate real and p-adic tests cannot
  support strict descent or proper weak descent with a
  window bounded on each specified piece. Pieces may read
  a parity prefix with a forcing word and exact valuations
  at finitely many fixed binary and ternary centres.
tags: []
sources: []
id: L16078
statement: |
  Use T(2a)=a, T(2a+1)=3a+2. Take a finite prime set P
  containing 2 and 3 and Omega=R times the product of Z_p
  over P. In disjoint first-order sorts use the ordered
  real field and the p-adic fields with named valuation
  rings, with expansions and parameters. Require each
  definable real set to contain or miss a final ray and
  each infinite definable subset of Z_p to contain a ball.
  On Omega use the affine branch of T selected by parity
  at 2, on every coordinate. Take a binary prefix code C
  with a word r such that every finite word ending in r
  has a prefix in C. Partition its domain by that initial
  parity codeword and the finite values of v_p(x_p-a)
  at finitely many fixed centres a in Z_p for p=2,3.
  Refine each piece into finitely many definable parts.
  Write U for the union and give each final piece i an
  arbitrary positive integer bound h_i. Let R be a
  transitive relation on U definable on each ordered pair
  of pieces. Identify integers with their diagonal images.
  It is impossible that for some n0>=1 every integer n>=n0
  lies in a piece i and has T^k(n) in U with R(n,T^k(n))
  for some 1<=k<=h_i, under either (i) R is irreflexive
  on U, or (ii) R is reflexive on U and for each integer
  n>=n0 only finitely many integers m>=n0 satisfy R(n,m).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16078_tame_descent_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/_proof|_proof]]: Transfer checks on finitely many pieces to a product
with finitely many coordinates excluded at each prime.
Use rational cycles for strict descent and a growing
path with distinct coordinates for proper weak descent.

[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence/_index|evidence/]]: Trace periodic orbits with fixed common denominator,
compare both junctions with the pure blocks, and test
finite growing paths by lifting their binary prefixes
and computing the ternary and real coordinates.

***

**Even a window chosen separately for every recorded
prefix and every tuple of valuation depths cannot give
either of the following descent certificates.**

## Statement

Let $P$ be a finite set of primes containing two and
three. On
$$
          \Omega=\mathbb R\times\prod_{p\in P}\mathbb Z_p
$$
use a first-order structure with separate sorts for
the ordered real field and each $\mathbb Q_p$ with its
valuation ring named. Expansions within each sort and
parameters are allowed. No symbol connects different
sorts. Require the following two properties, including
with parameters.

- A definable subset of the real line contains a final
  ray or misses one.
- An infinite definable subset of $\mathbb Z_p$ contains
  a ball.

Write $g_0(x)=x/2$, $g_1(x)=(3x+1)/2$. At a point
$\xi\in\Omega$ apply $g_i$ in every coordinate with
$i=\xi_2\bmod 2$. This gives $T$ on $\Omega$ and agrees
with the shortcut map on diagonally embedded integers.
Read the successive parities at two.

A binary prefix code $C$ is a set of finite words with
no member a proper prefix of another. Suppose there is
a finite word $r_0$ such that every finite word ending
in $r_0$ has a prefix in $C$. Fix finite sets
$A\subset\mathbb Z_2$, $B\subset\mathbb Z_3$. Form
pieces by specifying the initial codeword and all the
finite values
$$
            v_2(\xi_2-\alpha)\quad(\alpha\in A),\qquad
            v_3(\xi_3-\gamma)\quad(\gamma\in B).
$$
Omit points without a codeword or coinciding with any
of the indicated centres at its place. Partition each
piece into any finite number of definable parts. Write
$U$ for their union and $U_i$ for the final pieces.

Choose arbitrary integers $h_i\ge1$ and a transitive
relation $R$ on $U$ definable on each $U_i\times U_j$.
For an integer $n_0\ge1$ consider the requirement
$$
 \begin{gathered}
 \text{for each integer }n\ge n_0,\quad n\in U_i
       \text{ for some } i,\\
 \exists k\in\{1,\ldots,h_i\},\qquad
                 T^k n\in U,\qquad R(n,T^k n).                \tag{1}
 \end{gathered}
$$
No such data satisfy (1) under either condition below.

1. $R$ is irreflexive on $U$.
2. $R$ is reflexive on $U$ and for every integer
   $n\ge n_0$ only finitely many integers $m\ge n_0$
   satisfy $R(n,m)$.

## What it says

For a potential $\rho$ definable separately on each
piece with values in a definable ordered set, take
$R(x,y)$ to mean $\rho(y)<\rho(x)$ or
$\rho(y)\le\rho(x)$. In the strict case (1) would
exclude cycles wholly above the cutoff, since the
next comparison stays on the cycle. In the weak case
finite sublevel sets on the integers would exclude
orbits tending to infinity. Indeed one could iterate
(1) from a sufficiently late site, and transitivity
would put all selected sites in a single finite set.

The forcing condition includes any regular prefix
code for which every finite word can be extended to
a word having a prefix in the code. There is no common
upper bound required of the $h_i$ or the number of
parts in a refinement.

## What it does not give

Transitivity is required on all of $U$. A relation
defined and ordered only on integer points need not
qualify. The proof does not cover general windows
indexed by real size, relations between the sorts,
or arbitrary successive choices of new valuation
centres. It constructs neither a nontrivial positive
integer cycle nor a divergent integer orbit.

## What was on file and what is new

L143 uses a sign symmetry of a specified certificate
language. L34 adjoins a growing orbit to an abstract
parity system. Here one tests the actual shortcut
branches simultaneously on finitely many completions.
The
[[research/kills_and_linear_floor/controls_by_place|comparison of controls by place]]
motivates separating these tests. The strict and weak
cases use different orbits and the weak case checks
finiteness only on integers.

**Search scope.** The internal comparison covers the
ledger, the cited claims on transfer and growing
orbits, and the note on controls by place. It makes
no claim of priority in the literature.

## Standing

Author-recorded. A working text on definability and
descent supplied the transfer argument and the two
families of words. The card author (GPT-6) derived
the obstruction, using repeated choices from finite
sets for the weak case and direct prefix and suffix
bounds at the valuation centres. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The [proof](_proof.md) proves
the needed transfer, word, and orbit facts. It
assumes the two unary properties directly, without
using any classification of definable sets.

## How to verify

Check that the finite collection of pieces is fixed
before the exceptional coordinates are known. For
weak descent, check the two successive uses of the
one-variable hypotheses. The
[[theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence/_index|finite checks]]
test the rational cycles and initial segments of the
growing paths in exact arithmetic.

## Roadmap

Both exclusions are proved for the stated pieces.
A prefix code without a forcing word need not admit
the bounded collection of pieces used here.
