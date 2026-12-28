---
name: theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage
desc: |
  A finite test for the backward orbit of a profinite target
  under the odd branch (qx+d)/2. In the covering case one
  congruence decides the simultaneous starting residue and
  two step counts in any finite quotient. The test succeeds
  at every unit target exactly for certain prime powers q.
tags: []
sources: []
id: L16068
statement: |
  On the profinite integers use T(x)=x/2 on evens, (qx+d)/2
  on odds for odd q>=3, odd signed d, gcd(q,d)=1. Write
  P(y)={x:T^h x=y for some h>=0}. Let e=ord_q(2), u the
  part of (2^e-1)/q supported on primes of q, and kappa
  least nonnegative with u dividing q^kappa. Test whether
  a backward path from y has at least kappa+1 odd inverse
  steps. This depends only on y mod q^(kappa+1).
  On failure, P(y) meets at most sum_(j=0)^kappa
  binom(n+1,j+1)
  classes mod 2^n for every n>=0 and its closure is Haar null.
  On success take any M>=1, H=gcd(M,d), class a mod M,
  finite quotient G of Z^2 and c in G. Some x=a mod M
  reaches y at h>=0 with K odd departures and (h,K) mapping
  to c iff some (i,j) in Z^2 mapping to c satisfies
  2^i y=q^j a mod H. Hits need not be first. In particular
  P(y) covers every class mod M iff gcd(M,d)=1 in this case.
  When u=1 the test succeeds iff y mod q belongs to d<2>.
  Outside this coset for any u, P(y)={2^h y:h>=0}.
  Every y coprime to q has P(y) covering every class for
  every M coprime to d iff q=p^k with p prime, k>=1,
  and 2 a primitive root mod p^2.
  [map: shortcut T_(q,d) on the profinite integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/_proof|_proof]]: Vary the number of initial doublings before a fixed sequence
of odd preimages. The valuation loss permits a whole fibre
while keeping finite clocks fixed. A commutator translates
the remaining residue with zero clock change.

[[theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/evidence/_index|evidence/]]: Enumerate first and second odd preimages at multiplier
21 and test the power-of-two bound on failures. Find
and replay integer witnesses for joint clock and residue
classes, including shared offset factors.

***

**Every unit target has predecessors in every class at every
modulus coprime to the offset exactly when the odd multiplier is
a prime power $p^k$ and two generates the units modulo $p^2$.**

## Statement

On $\widehat{\mathbb Z}=\prod_p\mathbb Z_p$ let
$$
 T(x)=\begin{cases}
 x/2&x\equiv0\pmod2,\\
 (qx+d)/2&x\equiv1\pmod2,
 \end{cases}
$$
where $q\ge3$ and $d$ are odd integers, $\gcd(q,d)=1$, and $d$
can have either sign. For $y\in\widehat{\mathbb Z}$ put
$P(y)=\{x:T^h x=y\text{ for some }h\ge0\}$. Write
$$
 e=\operatorname{ord}_q(2),\qquad
 u=\prod_{p\mid q}p^{v_p((2^e-1)/q)},\qquad
 \kappa=\min\{j\ge0:u\mid q^j\},
$$
where the product runs over primes. The inverse operations are
$D(w)=2w$ and $O(w)=(2w-d)/q$, the latter allowed just when
$2w\equiv d\bmod q$.

**Test at one target.** Can one apply $\kappa+1$ operations
$O$ going backwards from $y$, allowing any number of $D$'s
before each? This finite decision requires only
$y\bmod q^{\kappa+1}$.

If the test fails, for all $n\ge0$,
$$
 \#(P(y)\bmod 2^n)\le\sum_{j=0}^\kappa\binom{n+1}{j+1}
$$
with $\binom nj=0$ for $j>n$. The closure of $P(y)$ has Haar
measure zero.

If it succeeds, take any modulus $M\ge1$, $H=\gcd(M,d)$, a class
$a\bmod M$, a surjective homomorphism $\pi:\mathbb Z^2\to G$ onto a finite
group, and $c\in G$. The following conditions are equivalent.

* There is an $x\equiv a\bmod M$ with $T^h x=y$, $h\ge0$, and
  $\pi(h,K)=c$, where $K$ counts the odd departures in these $h$
  steps.
* Some integers $i,j$ with $\pi(i,j)=c$ satisfy
  $2^i y\equiv q^j a\bmod H$.

Both bases are units modulo $H$. Taking the trivial quotient shows
that $P(y)$ meets precisely the classes reducing modulo $H$ into
$\langle 2,q\rangle y$. In particular all classes occur exactly
when $H=1$.

If $u=1$, success means $y\bmod q\in d\langle2\rangle$.
Outside this coset, for any $u$, one has
$P(y)=\{2^h y:h\ge0\}$.

**All unit targets.** The following are equivalent.

* For every $y$ with $\gcd(y,q)=1$ and every $M$ coprime to $d$,
  $P(y)$ meets every class modulo $M$.
* One has $q=p^k$ with $p$ prime, $k\ge1$, and $2$ a primitive
  root modulo $p^2$.

## What it says

For $q=3$ every target prime to three passes, even with a signed
offset. For $q=7$ the successful classes modulo seven are
$d,2d,4d$. For $q=21$ the test needs two odd inverse steps.
For $(q,d,y)=(3,5,1)$ one has $3\equiv2^{-1}\bmod5$.
Selecting $a=1$ modulo five requires $h+K\equiv0\bmod4$.
All four such pairs modulo four occur, so either clock alone
is unrestricted.

## What it does not give

This is existence in residue classes. The hitting date may
include extra circuits. There is no assertion about first-hit
frequencies, positive predecessors for general offsets, or the
forward orbit of a given positive integer.

## Related results

[[../library/monks_2006_ap_sufficiency/_index|Monks's progression theorem]]
concerns merging with a progression under the positive $3x+1$
map. [[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769(b)]]
gives bounded-time positive predecessors for specific ternary and
quinary maps. The preprint
[Backward orbits of $qx+1$ maps](https://github.com/Sio-MLST/qx1-density-dichotomy/blob/main/paper.md)
(Proposition 1 and Theorems A and B) studies positive integer
targets with the odd step $qx+1$ before halving. Its finite
graph test uses the same valuation parameter $\kappa$.
Here the odd branch includes the halving, the target may be any
profinite integer, and the conclusion treats shared factors of
the modulus and offset, both clocks together, and the converse
for all unit targets.

## Standing

Author-recorded by GPT-6. The test when $u=1$ and the converse
for unit targets came from a working argument. The card author
read that argument and the finite partition criterion of the
linked preprint, then derived the joint residue and clock
criterion by varying the initial doublings in a backward word.
No independent verification is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** There is no claim or external theorem
input. The valuation calculation, finite decision, and passage
to all moduli are proved here. The comparisons above supply
context.

## How to verify

In the [proof](_proof.md), check how many powers of each prime
are lost during the first $\kappa$ divisions, why the other
residue and clock are fixed in obtaining a whole fibre, and
why the translation leaves both clocks unchanged. The
[finite tests](evidence/_index.md) check backward paths against
forward iteration, including a composite multiplier and moduli
sharing a factor with the offset.

## Roadmap

The stated criterion has no remaining proof step.
