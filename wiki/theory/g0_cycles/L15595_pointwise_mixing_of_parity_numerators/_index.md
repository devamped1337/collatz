---
name: theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators
desc: |
  At a fixed weight and optionally a fixed number of runs,
  count every numerator residue with small relative error
  for moduli of a small positive exponential rate.
tags: []
sources: []
id: L15595
statement: |
  For a binary word w of length n and weight k set
  N=sum_(i:w_i=1) 2^i 3^(number of later ones), indexing
  from zero. Sample uniformly, with either or both endpoint
  bits optionally prescribed. Use one of two laws.
  I. Fix k with 1/4<=k/n<=3/4, or leave k unrestricted.
  II. Fix k and the cyclic number m of 01 transitions,
  with m/k and m/(n-k) both in [1/4,3/4].
  In either law one may also condition on being primitive,
  meaning not a proper repetition. Use feasible constraints.
  Put (mu,r)=(33/500,3/2) in I, (7/250,2) in II and
  delta=mu/22.12. For fixed A>0 and
  0<c<delta/(A+r+32+2delta), eventually for every integer
  d coprime to six with 1<d<=2^(cn) and every u,v with
  gcd(u,d)=1, the sum over 1<=f<d of
  |E exp(2 pi i f (uN+v)/d)| is at most n^(-A).
  Thus each residue probability differs from 1/d by at
  most n^(-A)/d. For A=100 take c=1/45000 or 1/106000
  respectively. With k fixed and d dividing |2^n-3^k|,
  the probability gcd(N,d)=g for g dividing d is
  (1+error) phi(d/g)/d with |error|<=n^(-A). This last
  formula also holds on uniform primitive rotation classes
  without pins.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_proof|_proof]]: Average over local permutations, compare their contraction
with a code for the entering fraction, and sum the frequencies
by separating one deterministic block.

[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/encoding|encoding]]: Recover a phase from a list of corrections. Control
long pieces by congruences on the next bits or by
the spacing of corrections within the block.

[[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/_index|evidence/]]: Prove both uniform estimates on conditional phase losses
by rational interval bounds and polynomial coefficients.
Test the correction lists on short blocks.

***

**For a small positive exponential range of moduli the
cycle numerator has nearly equal counts in every residue,
even with the number of odd runs prescribed.** No assumption
on the sign of the cycle denominator is needed.

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$. A binary word
$w$ of $n$ departures gives the formal identity
$$
  2^n T^n x=3^k x+N(w),\qquad
  N(w)=\sum_{i=0}^{n-1}w_i 2^i 3^{\sum_{j>i}w_j},
  \qquad k=\sum_i w_i .
$$
Let $m$ count cyclic $01$ transitions, including the edge
from the last bit to the first. Sample uniformly from
marked words, so distinct rotations are distinct outcomes.
One may fix either, both or neither of the two endpoint
bits and may require primitivity, excluding proper powers.
Use feasible data and one of the following laws.

* I. Fix $k$ with $1/4\le k/n\le3/4$, or do not condition
  on $k$.
* II. Fix $k,m$ with $m/k,m/(n-k)\in[1/4,3/4]$.

Put $e(z)=\exp(2\pi i z)$ and take
$$
 (\mu,r)=
 \begin{cases}
 (33/500,3/2)&\text{in I},\\
 (7/250,2)&\text{in II},
 \end{cases}
 \qquad \delta=\mu/22.12.
$$
Fix $A>0$ and $0<c<\delta/(A+r+32+2\delta)$.
For these fixed $A,c$ the following holds for all
sufficiently large $n$, uniformly over the admissible laws
and pins. For integers $1<d\le2^{cn}$ coprime to six and
integers $u,v$ with $\gcd(u,d)=1$, set $Y=uN(w)+v$. Then
$$
 \sum_{f=1}^{d-1}|\mathbb E e(fY/d)|\le n^{-A},
 \qquad \max_a |d\Pr(Y\equiv a\bmod d)-1|\le n^{-A}.       \tag{1}
$$
At $A=100$ one may take $c=1/45000$ in I and $1/106000$
in II.

In particular, fix $k$ and let $d$ in this range divide
$|D|=|2^n-3^k|$. For every $g\mid d$ we have
$$
 \Pr(\gcd(N(w),d)=g)
       =\frac{\varphi(d/g)}d(1+\epsilon_g),
 \qquad |\epsilon_g|\le n^{-A}.                           \tag{2}
$$
This also holds on uniform primitive rotation classes
without pins. Thus one can prescribe the part of the
cancellation detected by $d$, down to full cancellation
of that divisor.

## What was on file and what is new

[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_index|L13715(b)]]
bounds each residue probability from above for divisors
of a positive $D$, even outside this range.
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456(2)]]
gives moment exponents for cancellation on primitive words.
Here the estimate is relative to $1/d$ for all residues,
with no divisibility assumption in (1). Both endpoint
constraints and a cyclic transition count are allowed.

At much larger exponential rates,
[[theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_index|L14300]]
constructs a nonzero class exceeding the uniform scale
even when one counts words of all weights. The small
constant in (1) matters. The comparison here covers
the ledger and proposed results on parity words,
residues and cancellation. No external priority is claimed.

## What this does not give

A fixed positive exponential rate need not allow arbitrary
powers of saving. The admissible rate here depends on $A$.
The estimate does not cover sparse runs, arbitrary prefix
tests or the whole of a general cycle denominator.
Counting rare words cannot exclude an individual cycle.

## Standing

Proved at tier 0, recorded by Plasma AI. Three working
texts on parity numerators supplied the correction
encoding, the separation of tests by phase and the
truncated blocks with four-site and six-site tests.
The third text gave the rates $1/46000$ and $1/109000$
for fixed totals at $A=100$. An independent reader using
Gemini Neon (XHigh) examined its argument and finite
estimates separately from the source author and the card
author. The card author derived the proof here, including
the implicit termination rule, the conditioning costs,
the stronger rates and the primitive and rotation
conclusions. The local calculation was implemented
separately from the working texts. A second independent
reader using GPT-6.3 Astra checked the strengthened rates,
proof and finite calculation on this card. No formal
proof or tier-granting verification is claimed.

**Dependency roles.** The proof is self-contained,
including a finite rational certificate. The other claims
above are comparisons only.

## How to verify

Read the [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/_proof|frequency argument]],
the [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/encoding|encoding and probability bounds]]
and the [[theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/_index|finite certificate]].
Check which choices can use future bits. The block length
is fixed before reading any bit. A correction can be
selected after the fact, but its probability charge must
come from a list specified by the past.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/main.py
~~~

## Roadmap

How far can the exponential rate in (1) be raised at
a fixed saving? The zero residue for divisors of $|D|$
is especially relevant to integer cycles.
