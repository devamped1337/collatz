---
name: theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments
desc: |
  Two independent uniform odd sites on full segments of
  size N have product entropy at least 19/12 times log N
  up to a bounded loss. The argument allows arbitrary
  nonzero real powers and subsets of the segments.
tags: []
sources: []
id: L15807
statement: |
  Use binary logs and Shannon entropy H in bits. On positive
  odd sites let S(x)=(3x+1)/2^v, v the valuation at two of
  3x+1. Each segment consists of consecutive sites, distinct
  within that segment. Select m>=2 sites from each of two
  S-segments of lengths N1,N2. Draw X,Y uniformly from the
  respective selections, independently. Take any nonzero real
  powers a,b. Put c=7/12 when a+b is nonzero and c=5/9
  otherwise. Then
   H(X^a Y^b)>=(1+c) log m-O((N1+N2)/m).
  For any independent finitely supported positive real Z,
   H(X^a Z)>=log m+H(Z)/2-O(N1/m).
  For two segments of N sites of the positive shortcut
  T(2u)=u, T(2u+1)=3u+2, with odd fractions p and q, let
  U,V be independent uniform sites, including even sites.
  Then
   H(U^a V^b)>=(1+(p+q)/2-(1-c)pq) log N-O(1).
  When the next site in each segment is at least its first
  site, both fractions in this bound may be replaced by
  1/log(3). This includes full cycles. All implicit
  constants are absolute. [map: odd S and shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/_proof|_proof]]: Read return gaps with a bounded mean cost, apply a
count of products to shifted pairs and transfer the
entropy estimate to a uniform draw on a shortcut segment.

[[theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/corners|corners]]: Use three or four products from close pairs to bound
the entropy of their laws by incidence counts. Treat
the quotient separately.

[[theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence/_index|evidence/]]: Check the rational derivatives, rank estimates, return
gaps and choices of orientation by finite enumeration.

***

**Draw one uniform site independently from each of
two full length-$N$ segments of the odd return map $S$.
The product has entropy at least $(19/12)\log N-O(1)$.
The quotient has at least $(14/9)\log N-O(1)$.**

## Statement

Use binary logs and Shannon entropy $H$ in bits. A segment
is a list of consecutive sites with no repetition. For the
odd map $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers,
select any $m\ge2$ sites in each of two segments of lengths
$N_1,N_2$. The segments and selections can coincide. Draw
$X,Y$ independently and uniformly from the two selections.

For any nonzero real $a,b$, put
$$
        c=\begin{cases}
             7/12 & a+b\ne0,\\
             5/9  & a+b=0 .
           \end{cases}
$$
Then
$$
              H(X^aY^b)\ge (1+c)\log m-O((N_1+N_2)/m).       \tag{1}
$$
For any finitely supported positive real $Z$ independent of $X$,
$$
              H(X^aZ)\ge\log m+\tfrac12 H(Z)-O(N_1/m).       \tag{2}
$$

For the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$,
take segments of length $N$ with odd fractions $p,q$.
For independent uniform sites $U,V$ from the two segments,
including even sites,
$$
     H(U^aV^b)\ge
       \left(1+\frac{p+q}2-(1-c)pq\right)\log N-O(1).         \tag{3}
$$
If the next site after each segment is at least its first site,
one may use $p=q=1/\log 3$ in (3). This includes full cycles
and sufficiently long prefixes of any two orbits tending to
infinity. All implicit constants are absolute, including as
$a+b$ approaches zero.

## What it says

Taking two full odd segments of length $N$ and $a=b=1$
gives at least a constant times $N^{19/12}$ different
products, since the entropy is at most the log of the
support size. The same reasoning gives $N^{14/9}$ up to
a constant for ratios. On the same segment this forces
many distinct differences of the logs of its sites.
Equation (2) even allows an unrelated multiplier with
a nonuniform law. The proof compares products before
and after advancing each sample to its next selected site.

## What it does not give

Distinct products can have very different multiplicities.
These entropy estimates do not give a corresponding power
saving for multiplicative energy. On the full shortcut
segment a uniform improvement without any odd sites is
impossible. Successive halvings give just $2N-1$ products
of two sites. The estimates give no contradiction for a
cycle or an orbit tending to infinity.

## What was on file and what is new

A search for products of sites, multiplicative energy
and Sidon sets in the ledger gives the nearby questions
about additive collisions in [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689]] and [[theory/wall/L13882_sums_and_products_along_sparse_orbits/_index|L13882]].
The method of [[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/_index|L15806]] uses binary digits and works for
nonlinear functions with a valuation condition. Here
one can use arbitrary nonzero real powers.
[Paper 157](https://rstation.ai/problems/collatz/papers/157)
gives a support exponent $4/3-\epsilon$ for products of
two full odd samples of the same size, with the second
factor allowed to be any set of positive integers.
[Paper 159](https://rstation.ai/problems/collatz/papers/159)
gives a support exponent $5/4$ for one selection multiplied
by itself, with an exponential loss in $N/m$. It also
bounds energy. The proof here uses the logarithmic
correction of [Paper 156](https://rstation.ai/problems/collatz/papers/156)
and the method of close pairs in
[Solymosi and Zahl](https://arxiv.org/abs/2211.13294).
All estimates needed from those ideas are derived here.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
decomposition by return gaps, the incidence bounds and the
entropy estimates independently of the writers and the card
author. The card author checked the derivation and is
responsible for the final text.

**Dependency roles.** The [proof](_proof.md) derives
the return decomposition and the bound for an arbitrary
multiplier. The [incidence argument](corners.md) derives
the counting estimates on real surfaces and transfers
them to entropy. The other results above are comparisons
and sources of methods.

## How to verify

Read the [proof](_proof.md) and [four products](corners.md).
Check the large drops, the sections of each smooth patch,
the excluded diagonal in the quotient case and the
conditioning on ranks. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
