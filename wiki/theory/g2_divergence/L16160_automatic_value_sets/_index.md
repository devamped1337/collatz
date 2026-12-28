---
name: theory/g2_divergence/L16160_automatic_value_sets
desc: |
  Recognizing the values of an escaping orbit through X takes
  a number of states at least linear in the digit length for
  each fixed start and base. The proof forces every leading
  word in certain sets closed under the shortcut outside a
  finite set. It does not rule out escape.
tags: []
sources: []
id: L16160
statement: |
  Use T(2z)=z, T(2z+1)=3z+2 on positive integers. An escape from
  a is an orbit tending to infinity, with value set V_a consisting
  of T^t a for all integers t>=0. For an integer base b>=2 use a
  complete deterministic automaton of q states reading most
  significant digit first, rejecting the empty word and all words
  starting in zero. Let V be the set of integers accepted.
  (a) Suppose V is infinite and Tx belongs to V for all sufficiently
  large x in V. Suppose also that b has an odd prime factor or V
  contains the value set of an escape. Every nonempty word starting
  in a nonzero digit has arbitrarily long accepted extensions.
  For each integer k>=1 at least (b-1)b^(k-1) members of V are
  below b^(k+q-1). Its lower natural density is at least
  (b-1)b^(-q-1).
  (b) For any set U of positive integers with T(U) contained in U
  and T injective on U, the number of members through 2^n is at most
  2^(n H_2(3/5))+3^(3n/5)+(3/2)^n for every integer n>=1, where
  H_2 is binary entropy in bits. The value set of an escape is not
  recognizable in any integer base b>=2.
  (c) For any escape from a and real X>=max(a,2), if V agrees with
  V_a on [1,X], then 7q+m>floor(log_b(X/2)), m=1+floor(log_b a).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:56:05Z
updated: 2026-12-27T09:59:25Z
---

# theory/g2_divergence/L16160_automatic_value_sets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16160_automatic_value_sets/_proof|_proof]]: Repeated suffixes fix low bits while the leading digits vary.
Translations of the limiting logarithms force a whole interval
of possible leading digits. Count parity words to bound injective
sets, then test the predecessor identity by linear algebra.

[[theory/g2_divergence/L16160_automatic_value_sets/evidence/_index|evidence/]]: Check the odd-base loops modulo powers of two, the parity and
endpoint bounds on finite intervals, and the digit representation
of the four terms in the predecessor identity.

***

**For a fixed escaping orbit and a fixed integer base, the number
of states needed to recognize the orbit values through a cutoff
grows at least linearly with the digit length of the cutoff.**

## Statement

Use $T(2z)=z$ and $T(2z+1)=3z+2$ on positive integers. An escape
from $a$ has $T^t a$ tending to infinity and value set
$V_a=\{T^t a:t\ge0\}$. Fix an integer base $b\ge2$. A complete
deterministic automaton with $q$ states reads the most significant
digit first and rejects the empty word and all words beginning in
zero. Write $V$ for the set of positive integers it accepts.

**(a) Leading digits.** Suppose $V$ is infinite and $Tx\in V$ for
all sufficiently large $x\in V$. Suppose also that $b$ has an odd
prime factor or $V$ contains the value set of an escape. Every
nonempty word with nonzero first digit has arbitrarily long
accepted extensions. For integers $k\ge1$,
$$
 \#(V\cap[1,b^{k+q-1}))\ge(b-1)b^{k-1},\qquad
 \liminf_{X\to\infty}\frac{\#(V\cap[1,X])}{X}
 \ge (b-1)b^{-q-1}.
$$

**(b) Injectivity.** Let $U$ be any set of positive integers with
$T(U)\subseteq U$ and $T$ injective on $U$. Write
$H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$. For integers $n\ge1$,
$$
 \#(U\cap[1,2^n])\le 2^{nH_2(3/5)}+3^{3n/5}+(3/2)^n.
$$
No automaton as above recognizes the value set of an escape.

**(c) Finite agreement.** Let $a$ escape and $X\ge\max(a,2)$.
If $V\cap[1,X]=V_a\cap[1,X]$, then
$$
 7q+m>\lfloor\log_b(X/2)\rfloor,\qquad
 m=1+\lfloor\log_b a\rfloor.
$$

## What it says

The automaton in (c) can depend on $X$. It tests whether a value
is ever visited, including at date zero. The argument uses the
identity counting visited predecessors. If that identity holds on
a sufficiently long initial interval for the accepted set, it
holds everywhere. This would force positive lower density by (a)
and zero density by (b).

## What it does not give

Part (a) needs the extra hypothesis at powers of two. The set of
powers of two is closed under $T$ and recognizable in binary, but
has density zero. The lower bound does not construct an automaton
for an escaping orbit or show that such an orbit cannot exist.

## What was on file and what is new

[[theory/models_computation/L15207_one_kernel_rigidity_in_base_m/_index|L15207]]
treats functions constant along edges under its invariance
hypotheses. Here the indicator of a forward orbit need not be
constant across an edge entering it. In a base with an odd factor
greater than one, (a) requires only eventual forward closure of
the infinite recognizable set. Part (c) imposes no closure
assumption on the automaton.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the leading digit
property, the count for injective sets, and the finite bound.
No independent verification record or formal proof is filed.

**Dependency roles.** None. The comparison with L15207 supplies
no premise.

## How to verify

Check the normalization of both neighborhood measures, the
selection of a common suffix, and the number of possible
remainders in each predecessor calculation. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16160_automatic_value_sets/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test the repeated loops
in odd bases, parity counts, endpoint bounds, and digit matrices.
They do not test an infinite escape or certify the limiting
measure argument.

## Roadmap

The bounds are complete. To use (c) to prove
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]],
one would still need small automata for the value set of a
hypothetical escape along unbounded cutoffs, or another
contradiction.
