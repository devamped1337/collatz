---
name: theory/g0_cycles/L16035_binary_and_ternary_inversions
desc: |
  Among distinct odd sites in n shortcut dates there are
  O(n^(4/3)) binary inversions, with O(sqrt(n)) per inner
  site. On a least cycle they correspond to ternary inversions
  of the full list, preserving the outer site. There is no
  restriction on the spread.
tags: []
sources: []
id: L16035
statement: |
  Use T(2z)=z, T(2z+1)=3z+2 on positive integers. Among n>=1
  successive sites whose odd sites are distinct, count triples
  of odd sites x,y and integer k with 2^k x<y and
  2^k(3x+1)>3y+1. For every integer L>=1 at most one such
  triple with x>=2^(6L) and k>=2L has its two dates in any
  two prescribed intervals of at most L successive dates,
  respectively. Thus the total is at most 8Ln+ceil(n/L)^2
  and the count per fixed y at most 8L+ceil(n/L), giving
  O(n^(4/3)) and O(sqrt(n)) respectively. For each fixed
  x>=2^(6L) the count over all k is at most ceil(n/L).
  On a least cycle with K odd sites the two big-O bounds
  hold with K in place of n. Set p(z)=z mod 2. The map
  (x,y,k) -> (x,T^k y,r), r the odd departures in those k
  steps, bijects the triples on a lap with triples of sites
  x,w of either parity and integer r satisfying 3^r x<w
  and 3^r(x+p(x)/3)>w+p(w)/3. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16035_binary_and_ternary_inversions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16035_binary_and_ternary_inversions/_proof|_proof]]: Two crossings in short blocks must align by odd count.
The lifted difference then has the wrong sign. Integer
translation through k steps identifies the ternary crossing.

[[theory/g0_cycles/L16035_binary_and_ternary_inversions/evidence/_index|evidence/]]: Test prescribed inversions between two paths and compare
the lifted orders at every odd offset in a finite range.

***

**A least cycle with $K$ odd sites has $O(K^{4/3})$ inversions
in either base, and the counts agree at each outer site.**

## Statement

Take $T(2z)=z$, $T(2z+1)=3z+2$ on positive integers and put
$p(z)=z\bmod 2$. Take $n\ge1$ successive sites with no odd
site repeated. A binary inversion has odd sites $x,y$ and
integer $k$ with
$$
  2^k x<y,\qquad 2^k(3x+1)>3y+1 .
$$
Call $x$ the outer site and $y$ the inner one. Write $N$ for
the number of such triples and $N_y$ for the count at fixed $y$.

**(a)** Fix an integer $L\ge1$ and prescribe two intervals of
at most $L$ successive dates each. At most one inversion with
$x\ge2^{6L}$ and $k\ge2L$ has $x$ in the first and $y$ in the
second. Hence
$$
 N\le8Ln+\lceil n/L\rceil^2,\qquad
 N_y\le8L+\lceil n/L\rceil .
$$
In particular $N=O(n^{4/3})$ and $N_y=O(\sqrt n)$ uniformly.
For each fixed $x\ge2^{6L}$ at most $\lceil n/L\rceil$
inversions have outer site $x$, including those with $k<2L$.

**(b)** On one least lap of a cycle with $K$ odd sites these
two asymptotic bounds hold with $K$ replacing $n$. Count
ternary inversions on the full lap, with $x,w$ sites of either
parity and $r$ integral, by
$$
  3^r x<w,\qquad 3^r(x+p(x)/3)>w+p(w)/3.
$$
Writing $J_k(y)=\sum_{i=0}^{k-1}p(T^i y)$, the correspondence
$$
 (x,y,k)\longmapsto (x,T^k y,J_k(y))
$$
is a bijection from binary to ternary inversions. The total
ternary count is therefore $O(K^{4/3})$.

## What it says

Ordering all powers of two times the odd sites gives the
periodic lift of their mantissa order. An odd step replaces
each site $x$ by $3x+1$ before removing powers of two. For
powers of three use the whole cycle and remove the factor
$3^{p(x)}$ from $2Tx$. In each case the test counts strict
order reversals up to a common power. The two tests count
the same events after changing the inner site and its date.

## What it does not give

There is no square root bound here for an arbitrary fixed
outer site. The bijection preserves the outer site only.
The bounds allow zero inversions and do not exclude a cycle.

## What was on file and what is new

[[theory/g0_cycles/L13774_mantissa_rank_structure_of_a_cycle/_index|L13774(A)]]
relates binary nests to rank displacements.
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_index|L14542]]
counts crossings in ranges of small odd spread. Here the
bound uses pairs of time intervals at arbitrary spread, and
the change of base uses the trajectory between the two inner
sites. These are comparisons with the named results only.

## Standing

The GPT-6 card author read the working argument on both
orders, derived the [proof](_proof.md), and checked finite
examples. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof uses elementary estimates
and the two integer branches of $T$. Neither comparison is
a premise.

## How to verify

Check the signed durations in Section 1 of the proof and
the sign of the translated input in Section 3. The
[finite checks](evidence/_index.md) test pairs of blocks and
both directions of the change of base.

## Roadmap

The count and correspondence are proved. A lower bound on
the number of crossings would require another argument.
