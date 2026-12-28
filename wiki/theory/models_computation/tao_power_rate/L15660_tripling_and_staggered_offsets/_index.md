---
name: theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets
desc: |
  A least miss m forces an odd n between m/3 and 2m+1 that reaches
  one while 3n does not. At staggered powers of four, one of these
  two centers disagrees with all 2^k selected neighbors. Each of two
  strict half bounds on averages at fixed centers is equivalent to
  convergence. The bounds themselves remain open.
tags: []
sources: []
id: L15660
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, continuing at
  one. Let J_t count odd departures before t. For an invariant
  f with values in an abelian group put e(s)=f(3s)-f(s) for odd
  s>=1. For x>1 use the first applicable pair (y,f(x)-f(y)) among
  (x/2,0) for x even, ((3x+1)/4,0) for x=1 mod 4,
  ((2x-1)/3,0) for x=2 mod 3, (x/3,e(x/3)) for x=0 mod 3,
  ((x+1)/2,e((2x+1)/3)+e(2x+1)) for x=7 mod 12.
  Each y<=4x/5. For x>=1, f(x)-f(1) is a sum of at most
  2 ceil(log_(5/4) x) terms e(s) with s<=2x+1. If m is the
  first site with f(m) different from f(1), the first odd p
  with e(p) nonzero exists and m/3<=p<=2m+1. For Boolean f
  some odd n in this interval has f(n)=f(1), f(3n)=f(m).
  In particular for B the indicator of reaching one, a least
  miss m gives a fixed odd n there with B(n)=1, B(3n)=0.
  For all integers n>=1, j>=0 and s>=1 with T^(2j)s in {1,2},
  T^(2j+2)(4^(j+1)n+s)=T^(2j)(4^j(3n)+s)
  =3^(J_(2j)(s)+1)n+T^(2j)s. Also for all n>=1, j>=0,
  T^(j+1)(2^(j+1)n-1)=T^j(2^j(3n)-1)=3^(j+1)n-1.
  At the fixed pair n,3n from B, exactly one of the two starts
  in each identity differs in B from its respective center n
  or 3n. The first identity applies to all 1<=s<m once 2j
  covers their first hits of one. There are sets S_k for
  integers k>=1, each of size 2^k, independent of n and
  pairwise disjoint, of positive integers s<(64/3)^k with
  T^(6k)s=1 and J_(6k)(s)=k.
  At each j>=3k the first identity for all s in S_k has
  endpoint 3^(j-2k+1)n+1. At the fixed pair the common label
  is B(3^(j-2k)n), so one center differs in B on all these
  offsets and the other on none.
  Every positive integer reaches one iff for every positive odd
  u the limsup as N tends to infinity of the mean of
  abs(B(4^j u+1)-B(u)) over 0<=j<N is below 1/2, iff for every
  positive odd u the same bound holds for abs(B(2^j u-1)-B(u))
  over 1<=j<=N. For odd u>=1 and j>=1,
  f(4^j u+1)=f(3^j u+1)=f(3^(j-1)u).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T19:32:13Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/_proof|_proof]]: Reduce the last residue class to two tripling differences.
Match shifted powers by counting odd departures. Pad each
inverse step to six departures to obtain a common endpoint.

[[theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence/_index|evidence/]]: Check all twelve affine classes, both phases of the cycle of
one, the negative offset, and the common endpoints through
twelve generations of offsets.

***

**A single miss of one would force a fixed odd pair $n,3n$ with
opposite labels and, at every scale $k$, a disagreement on all
$2^k$ selected offsets at one of two staggered powers of four.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers, continuing
through one. Write $J_t(s)$ for the number of odd sites among
$s,Ts,\ldots,T^{t-1}s$, with $J_0(s)=0$. Let $B(x)$ indicate
the existence of $t\ge0$ with $T^t x=1$.

**1. Tripling.** Let $f(Tx)=f(x)$ with $f$ taking values in an
abelian group. Put $e(s)=f(3s)-f(s)$ for positive odd $s$.
For every $x>1$ use the first applicable row.

| Condition | Smaller site $y$ | $f(x)-f(y)$ |
| --- | --- | --- |
| $x$ even | $x/2$ | $0$ |
| $x\equiv1\pmod4$ | $(3x+1)/4$ | $0$ |
| $x\equiv2\pmod3$ | $(2x-1)/3$ | $0$ |
| $x\equiv0\pmod3$ | $x/3$ | $e(x/3)$ |
| $x\equiv7\pmod{12}$ | $(x+1)/2$ | $e((2x+1)/3)+e(2x+1)$ |

Each $y\le4x/5$. For $x\ge1$, $f(x)-f(1)$ is a sum of at most
$2\lceil\log_{5/4}x\rceil$ terms $e(s)$ with $s\le2x+1$, counting
repetitions. If $f$ is nonconstant, let $m$ be the first site
with $f(m)\ne f(1)$. The first odd $p$ with $e(p)\ne0$ exists and
$$
                       m/3\le p\le2m+1 .
$$
For a Boolean invariant there is an odd $n$ in this interval with
$f(n)=f(1)$ and $f(3n)=f(m)$. In particular a least miss $m$ of
one gives a fixed odd $n$ with
$$
                  m/3\le n\le2m+1,\qquad B(n)=1,\quad B(3n)=0 .
$$

**2. Matched endpoints.** For integers $n\ge1$, $j\ge0$ and
$s\ge1$ with $T^{2j}s\in\{1,2\}$,
$$
 T^{2j+2}(4^{j+1}n+s)=T^{2j}(4^j(3n)+s)
                     =3^{J_{2j}(s)+1}n+T^{2j}s .                  \tag{1}
$$
For every $n\ge1$ and $j\ge0$,
$$
 T^{j+1}(2^{j+1}n-1)=T^j(2^j(3n)-1)=3^{j+1}n-1 .                 \tag{2}
$$
For $u\ge1$ define
$$
 \begin{aligned}
 d^+_j(u,s)&=|B(4^j u+s)-B(u)| &&(j\ge0,\ s\ge1),\\
 d^-_j(u)&=|B(2^j u-1)-B(u)| &&(j\ge0,\ 2^j u>1).
 \end{aligned}
$$
At the fixed pair from the least miss, (1) and (2) respectively give
$$
 d^+_{j+1}(n,s)+d^+_j(3n,s)=1,\qquad d^-_{j+1}(n)+d^-_j(3n)=1
$$
on their stated ranges. The first identity holds for $s=1$ at
every $j\ge0$ and simultaneously for all $1\le s<m$ once $2j$
is at least the largest first hitting time of one on that interval.

**3. A common choice of center.** For every integer $k\ge1$ there
is a set $S_k$ of exactly $2^k$ positive integers, independent of
$n$, with
$$
       s<(64/3)^k,\qquad T^{6k}s=1,\qquad J_{6k}(s)=k
       \qquad(s\in S_k).
$$
The sets are pairwise disjoint. For every $j\ge3k$ and every
$n\ge1$ the endpoint in (1) is $3^{j-2k+1}n+1$ throughout $S_k$.
At the fixed pair from the least miss, all the starts on both
sides of (1) have label $B(3^{j-2k}n)$. Thus for each such $j,k$,
one side disagrees with its center on all $2^k$ offsets and the
other on none. Already for $j=3k$, every offset is below $4^j/3^k$.

**4. Two tests.** Each of the following conditions on its own is
equivalent to every positive integer reaching one.
$$
 \begin{aligned}
 &\text{For every positive odd }u,\quad
 \limsup_{N\to\infty}\frac1N\sum_{j=0}^{N-1}d^+_j(u,1)<\frac12,\\
 &\text{For every positive odd }u,\quad
 \limsup_{N\to\infty}\frac1N\sum_{j=1}^{N}d^-_j(u)<\frac12 .
 \end{aligned}
$$
For any invariant $f$, odd $u\ge1$ and $j\ge1$,
$$
                  f(4^j u+1)=f(3^j u+1)=f(3^{j-1}u).
$$

## What it says

Any one miss suffices, whether its orbit enters an additional cycle
or escapes. Use the least miss to choose $n$ once for both signs,
every exponent, and all the sets $S_k$. The labels of $4^{j+1}n$
and $4^j(3n)$ are those of $n$ and $3n$ by halving. The two lists
of neighbors in part 3 are disjoint since the centers differ by
$4^j n$ and the offsets are smaller. The exact count refers to
these selected lists.

The component of $m$ consists of starts whose forward orbits meet
that of $m$, possibly at different times. Its indicator also gives
a transition by part 1, this time from outside to inside the
component. The outside start could belong to another component
missing one. The witness for $B$ need not identify the particular
component of $3n$.

## What it does not give

The table leaves the tripling differences unknown. In the last row
$e(2x+1)$ uses $f(6x+3)=f(x)$. Substitution alone gives an identity.
The mean of a Boolean sequence, when it exists, survives deletion
of the first term. Its existence alone cannot recover the initial
label on a tripling sequence.
Neither strict bound is proved. The choice of the disagreeing
center may depend on $j,k$. The construction gives no count for
unselected offsets and no matching assertion at equal exponents.

## What was on file and what is new

The [[research/basin_section_rigidity/_index|section rigidity page]]
singles out $f(3n)$.
[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_index|L14672]]
already implies that $f(n)=f(3n)$ for all odd $n$ forces constancy.
Halving extends that equality to every $n$. The proof of
[[theory/models_computation/tao_power_rate/L14366_directed_changes_on_one_progression/_index|L14366]]
uses $|f(a)-f(3a)|$ in a norm estimate for directed changes.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559 (b)–(d)]]
gives a disagreement count and a convergence criterion for affine
sections under the finite-place rational Subspace Theorem.
Here the table bounds and orients a witness from a single miss.
The tests follow at that fixed pair by exact endpoint identities.

Lemma E in the proof of
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
already gives binary branching below the same size bound at root
one, as used in the
[[research/g2_divergence/positive_density_constant/seed_coverage|seed coverage argument]].
Here we add leading halvings at each generation. This keeps both
the time and the odd count fixed throughout a level, giving the
common endpoint for both powers in (1).

**The search behind "new".** On 2026-12-26 the lemma ledger,
theory and research pages, library cards, and paper text were
searched for tripling, staggered offsets, six steps with one odd
departure, and variants of $f(3n)$, $(2x+1)/3$, $9x+5$, $4^j u+1$,
$2^j u-1$, and $64/3$. The comparison is limited to these records.
No outside literature search or priority assessment was made.

## Standing

Proved, tier 0. A working note by a writer (Astra) supplied the
table, witness, endpoint identities, tests, and inverse construction.
A second reader (Astra), separate from the writer and the card's
author, read the note and its program, checked the argument, and
pointed out the distinction between the two indicators, the
starting indices, and the disjointness across levels. The card's
author (Astra) read both sources in full, ran the program, and
derived every part of the [proof](_proof.md), including both cycle
phases in (1). No step rests on a reported calculation. The three
roles were filled in separate contexts of the same model. There is
no independent verification record or formal proof.

**Dependency roles.** None. The proof derives all the identities
and the inverse construction directly. The linked claims serve
only for comparison.

## How to verify

Check the last row of the table at $x=12t+7$, then the intermediate
label at $2m+1$. In (1) compare the two odd counts. In (2) check
positivity at $j=0$. For part 3 locate the only odd departure in
each six-step block. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15660_tripling_and_staggered_offsets/evidence/main.py
~~~

The [finite checks](evidence/_index.md) include all twelve affine
classes and both lists of neighbors through level twelve.

## Roadmap

The reduction is complete. For the
[[research/basin_section_rigidity/_index|section rigidity problem]],
proving either strict half bound for every fixed odd center would
force all starts to reach one. The necessary estimate remains open.
