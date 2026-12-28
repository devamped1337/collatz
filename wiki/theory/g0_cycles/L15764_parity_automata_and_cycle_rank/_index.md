---
name: theory/g0_cycles/L15764_parity_automata_and_cycle_rank
desc: |
  Any extra positive cycle requires at least 41 states to
  compute its parities from binary indices. Its parity
  Hankel matrix has rational rank at least 456. Both bounds
  use the checked floor of two to the fortieth power.
tags: []
sources: []
id: L15764
statement: |
  Take T(2x)=x, T(2x+1)=3x+2 on positive integers. On a
  cycle other than {1,2}, take v_i the departure parity at
  date i>=0, starting in any phase. Every deterministic
  finite automaton with output computing v_i from the
  canonical binary expansion of positive i, most significant
  digit first, has at least 41 states. The rational rank of
  (v_(i+j))_(i,j>=0) is at least 456, also for 2v-1.
  More generally let v be any periodic binary sequence of
  least period N=2^a d with d odd, K ones per period and
  n=N/gcd(N,K). The state bound is a+d. For the rank
  bounds assume 0<K<N. The rank for v is at least n if
  n is a prime power. If n has at least two distinct prime
  divisors it is at least 1 plus the sum over exact prime
  powers p^b in n of p^b-1+[p odd]*(p-1). For each such
  power put Q_p=p^b,
  r_p=phi(Q_p) and W=1+sum_(p dividing n)(Q_p-1).
  For any subset S of the primes p>=5 dividing n, take
  t>=0 and 0<=c_p<=max(0,2t sqrt(r_p)-r_p) on S. Require
  c_p<=r_p(q-1) and c_p+c_q<=r_p r_q for every ordered
  pair of distinct p,q in S. Rank is at least
  W+ceil(sum_(p in S)c_p-t^2).
  These rank bounds also hold for 2v-1 when 2K!=N.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14485]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15764_parity_automata_and_cycle_rank

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_proof|_proof]]: Remove the binary part of the period by appending digits.
Count pure and mixed Fourier orders separately, then test
both costs against the allowed fraction of odd departures.

[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/_index|evidence/]]: Check the ratio interval, the 41-state search and two
sets of Fourier weights on all 43 reduced fractions
left by the rank sieve.

***

**An extra cycle needs at least 41 states to read its parity
by index, and at least 456 dimensions for the span of its
shifts over the rationals.** Two independent residue
coordinates cannot both vary additively in a binary word.
This limits where each coordinate can vary and forces
additional Fourier frequencies.

## Statement

For $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers, start in
any phase of a cycle other than $\{1,2\}$. Put
$v_i=T^i(x)\bmod 2$ for $i\ge0$. A deterministic finite
automaton with output reading the canonical binary digits
of $i\ge1$ from most significant to least and returning $v_i$
needs at least 41 states. The infinite Hankel matrix
$(v_{i+j})_{i,j\ge0}$ has rational rank at least 456.
Replacing $v$ by $2v-1$ preserves this lower bound.

More generally, for any periodic binary sequence write
$N=2^a d$ for its least period, $d$ odd, and $K$ for the
number of ones per period. Let $n=N/\gcd(N,K)$. Then at
least $a+d$ states are necessary.

For the rank bounds assume $0<K<N$, so the word is
nonconstant and $n>1$. If $n$ is a prime power, rank
is at least $n$. If it has at least two prime divisors,
rank is at least
$$
 1+\sum_{p^b\parallel n}
 \left(p^b-1+\mathbf{1}_{p>2}(p-1)\right).
$$

For each prime $p\mid n$ put $Q_p=p^b\parallel n$,
$r_p=\varphi(Q_p)$ and
$W=1+\sum_{p\mid n}(Q_p-1)$. Choose any subset $S$ of the
primes $p\ge5$ dividing $n$, a real $t\ge0$ and weights
$$
 0\le c_p\le\max(0,2t\sqrt{r_p}-r_p)\quad(p\in S).
$$
For every ordered pair of distinct $p,q\in S$ require
$$
 c_p\le r_p(q-1),\qquad c_p+c_q\le r_p r_q.
$$
Then the rank is at least
$$
 W+\left\lceil\sum_{p\in S}c_p-t^2\right\rceil.
$$
All rank bounds apply to the signed coding when $2K\ne N$.

## What it does not give

These are necessary conditions. The finite searches admit
integer counts that need not come from cycles. No assertion
of sharpness or existence of another cycle follows.

## Comparison

[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
characterizes automatic parities of a fixed orbit by eventual
periodicity. Every cycle already has such an automaton.
[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629]]
bounds the number of different contiguous words on a lap.
Here the input is an index in binary. The rank argument uses
the reduced denominator of the fraction of odd departures.

## Standing

Proved at tier 0, recorded by Plasma AI. The working note
*What a parity tape must remember* by GPT-6.3 Astra gives
the state partition and a prime-power rank bound from the
full period. The source reader using Gemini Neon, separate
from both the source writer and the card author, examined
those arguments and the finite search with a smaller floor.
The card author checked the source arguments and derived
the reduced denominator and mixed order bounds. A separate
reader checked those bounds and the state search and
contributed the weighted Fourier argument and the rank
search through 456. A further independent reader checked
the 456 argument for nonconstant words and reproduced the
finite bounds by a separate enumeration. This review covers
the argument and the numerical certificate, without a
line-by-line audit of the implementation. Another nonauthor
reader using GPT-6.3 Astra checked the final proof and code
and ran the full evidence with optimization enabled.
The source review does not cover the additions.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]]
supplies only the tier 0 check that all positive starts below
$2^{40}$ reach one. Its descent computation is used as filed.
The proof includes the cyclotomic argument for counting
all primitive frequencies together.

## How to verify

Check the strict changes of the state partition, the
factors at 1 of missing cyclotomic polynomials and the
disjoint supports after fixing the outside coordinates in the
[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/_proof|proof]].
From the repository root run the
[[theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/_index|state and rank searches]].

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/main.py
~~~

## Roadmap

What is the minimum rank of a periodic binary word whose
mean lies in the interval used for the cycle bound?
