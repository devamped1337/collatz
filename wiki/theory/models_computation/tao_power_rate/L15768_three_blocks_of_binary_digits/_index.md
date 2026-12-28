---
name: theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits
desc: |
  A common cut for the low binary digits of powers of three
  detects inputs supported on three bounded intervals.
  At length 1024, cost at most five forces a strict upper
  bound on the product of the odd multipliers.
tags: []
sources: []
id: L15768
statement: |
  Let T(2x)=x, T(2x+1)=3x+2, logs binary. For 0<=R<2^n,
  n>=1, take K_n(R) to be the minimum over integers q in
  [0,n] of the maximum over 0<=j<=floor(sqrt n) of the
  number of ones of 3^j R in positions [0,n) outside
  [0,l_j) and [q,q+l_j), l_j=floor(j log 3).
  (a) Bounded cost along any sequence is equivalent to
  all ones lying in [0,H), [q,q+H), [n-H,n) for a fixed
  integer H and a variable common q. This holds also
  replacing 3 by 5 throughout the display. At bounded
  cost and n tending to infinity the fractions 3^j R /
  2^(i+1) mod one over uniform i in [0,n) and j as above
  converge in law to zero, with vanishing frequency in
  [1/2,1). The analogous conclusion holds for 5.
  (b) Run T from R through n departures. At each odd
  departure i put m_i equal to T^i R mod 2^(n-i) in least
  residues, replacing 1 by 1+2^(n-i). Put P_n(R)=product
  of (3+1/m_i) at these departures. At n=1024 both cost
  <=5 and separately the three intervals with H=9 imply
  at most 580 odd departures and P_n(R)<2^1008.
  (c) Put b(n)=min K_n(R) over P_n(R)>=2^n, empty minimum
  infinity. Thus b(1024)>=6. Unbounded limsup of b(n)
  implies all positive orbits reach one. For the adapted
  test (4) on genuine paths there exists a deterministic
  map with bounded odd offsets, even steps unchanged and
  every positive start reaching one in O(log(x+1)) steps,
  for which b(n) stays bounded. This test takes R=x mod
  2^n and m_i from the actual path. At odd steps
  2x_(i+1)=3x_i+c_i use 3+max(c_i,0)/m_i and make
  the replacement of residue 1 only for c_i=1.
  [map: shortcut T and
  bounded odd offsets]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/_proof|_proof]]: An isolated interior group fills a row modulo a power
of two. Compress the gaps at budget five and check
the remaining translated inputs by lifting through
a fixed prefix.

[[theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence/_index|evidence/]]: Verify the count bound for all three intervals of
width nine. Intersect the admissible cuts of the
compressed supports with at most five ones.

***

**At one fixed length, a strict multiplier bound holds
simultaneously for every translation of the middle block.**

## Statement

Use binary logs and number bit positions from zero.
For integers $n\ge1$, $0\le R<2^n$, $a=3$ or $5$, put
$J=\lfloor\sqrt n\rfloor$, $l_j=\lfloor j\log a\rfloor$.
Let $K_n(R)$ be the minimum over $q=0,\ldots,n$ of
the maximum for $0\le j\le J$ of the number of ones of
$a^j R$ in positions
$$
        [0,n)\setminus\big([0,l_j)\cup[q,q+l_j)\big).          \tag{1}
$$

**(a)** Along any sequence, bounded $K_n(R)$ is equivalent
to the existence of a fixed positive integer $H$ such
that at every length the one positions of $R$ lie in
$$
              [0,H)\cup[q,q+H)\cup[n-H,n)                    \tag{2}
$$
for some $q\in\{0,\ldots,n\}$, possibly a different cut
from (1). At bounded cost with $n\to\infty$ the circle
readings $a^j R/2^{i+1}\bmod1$ for independent uniform
$i=0,\ldots,n-1$ and $j=0,\ldots,J$ converge in law
to zero. The fraction in $[1/2,1)$ also tends to zero.

**(b)** Take $a=3$ and $T(2x)=x$, $T(2x+1)=3x+2$,
including $T(0)=0$. At every odd departure $T^i R$,
$i<n$, take its least residue $m_i$ modulo $2^{n-i}$
and replace $1$ by $1+2^{n-i}$. Define
$$
          P_n(R)=\prod_{i<n,\ T^iR\ {\rm odd}}(3+1/m_i).        \tag{3}
$$
At $n=1024$, if $K_n(R)\le5$ **or** (2) holds with $H=9$,
there are at most 580 odd departures and $P_n(R)<2^{1008}$.

**(c)** Write $b(n)$ for the minimum cost over
$P_n(R)\ge2^n$, using $+\infty$ for the empty minimum.
Then $b(1024)\ge6$. If $\limsup b(n)=+\infty$, every
positive orbit reaches one.

For comparison allow a deterministic map on positive
integers with the same even rule and $2x_{i+1}=3x_i+c_i$
at an odd departure, where $c_i=c(x_i)$ is odd and bounded.
For each actual path use $R=x_0\bmod 2^n$ and take the
residue of the actual $x_i$ for $m_i$, replacing one as
above only if $c_i=1$. Use
$$
  P=\prod_{i<n,\ x_i\ {\rm odd}}(3+\max(c_i,0)/m_i),
  \qquad b(n)=\min_{\text{paths with }P\ge2^n} K_n(R).         \tag{4}
$$
There is such a map with $1\mapsto2$, all positive
starts $x$ reaching one in $O(\log(x+1))$ steps, and
bounded $b(n)$.

## What it says

For fixed $H$ there are at most $(n+1)2^{3H}$ input
residues to test in (2). The remaining condition requires
arbitrarily large common lengths at each fixed width.
The minimum allows different inputs at different lengths,
including ones that already dropped earlier.

## What it does not give

There is no estimate here sending the cost to infinity.
The finite bound does not exclude a cycle or an escape.
The comparison map shows a limitation of an argument from
stopping time alone in the larger family. It leaves open
what stopping estimates imply for the fixed map $T$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_index|L15493 bounds exceptional exponents]]
for descent and local parity laws on geometric progressions.
A translated block here also produces a power of three
after a run of steps. The test needs every translation
at one length and uses a product over the whole word.
The [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|rational control examples]]
vary the starting domain. The comparison in (c) keeps
the positive integers and changes the odd offsets.

**The search behind "new".** The 2026-12-26 comparison
covered the ledger, theory, research, and library for
"three binary blocks", "binary support", "odd multipliers",
and "geometric progressions". No literature search or
external priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. Working arguments
by GPT-6.3 Astra supplied the support description, finite
certificate, and comparison map. A Gemini Neon (XHigh)
reader independent of that writer and the card author
examined these arguments and reported a separate finite
enumeration. The card author derived the arguments below
and wrote the local verification, including an intersection
of intervals of admissible cuts. A second nonauthor reader
using GPT-6.3 Astra checked the proof, ran the short
evidence and separately enumerated the 5,373 restart pairs.
The full continuation check uses the local code.
No formal proof or
independent verification record is claimed.

**Dependency roles.** The local computation supplies
the finite bounds in (b) and hence the value bound in (c).
The remaining arguments are elementary. The links above
serve as comparisons only.

## How to verify

Read the [proof](_proof.md) and run the
[full computation](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15768_three_blocks_of_binary_digits/evidence/main.py
~~~

## Roadmap

To obtain both
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|cycle exclusion]]
and [[theory/spine_potential/L529_no_divergent_orbit/_index|absence of escape]],
one sufficient step is to prove the simultaneous strict
product inequality for every fixed $H$ along unbounded
lengths depending on $H$.
