---
name: theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals
desc: |
  At the first radius admitting a lower unit score, every shortest
  arrival can require arbitrarily many adjacent twos, rejected
  nonunit predecessors, and uses of a prescribed large odd gap.
  Another family gives a unique shortest word. The starts vary.
tags: []
sources: []
id: L15354
statement: |
  On positive odd units x (3 does not divide x), put
  g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x), V(1)=0. For x>1 set
  V(x)=8x if x=2 mod 3, 12x if x=7 mod 12, and
  3(x-1)(sqrt(3)/2)^(v_2(x-1)) if x=1 mod 12.
  For q=12m+1 with m>0 prime to 3, let R be the least r>=0
  with S^i y=S^r q for a unit y with V(y)<V(q), 0<=i<=2r,
  or infinity if absent. For finite R a shortest arrival minimizes
  i among such pairs (y,i) at R. Read its gaps backwards. At a
  current site u the nominal gap a is 1 for u=2 mod 3, else 2.
  Count N if (2^a u-1)/3 is divisible by three, except when a
  and the previous actual inverse gap are both 2.
  (1) For every integer n>=1 there are a finite R and an infinite
  arithmetic progression of q with this R and a unique shortest
  arrival of depth 11n, of forward gap word
  (11121112213)(11113112213)^(n-1).
  (2) For every odd G>=7 and integer d>=1 there are a finite R
  and an infinite arithmetic progression of q with this R such
  that every shortest arrival has at least d counts of N, at least
  d adjacent pairs 22, and at least d gaps equal to G.
  In both constructions no unit y with V(y)<V(q) satisfies
  S^i y=S^j q for 0<=j<R and 0<=i<=R+j.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:03:51Z
updated: 2026-12-26T05:03:51Z
---

# theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/_proof|_proof]]: Protect the reference path up to its last gap. Use a second
label map there to compare every inverse word up to a chosen
depth. A product over distinct labels bounds the part before
the first visit to a cycle site.

[[theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence/_index|evidence/]]: Check the two product cutoffs, all remaining squared prices,
the small label paths, and representative terminal lifts.
Count successful restricted searches at the first losing radius.

***

**The shortest way to reach the first terminal from a lower score
can require arbitrarily many departures from the smallest gaps.**

## Statement

A unit is a positive odd integer prime to three. Write
$g(x)=v_2(3x+1)$ and $Sx=(3x+1)/2^{g(x)}$. Use $V(1)=0$ and
for other units set
$$
 V(x)=
 \begin{cases}
 8x & x\equiv2\pmod3,\\
 12x & x\equiv7\pmod{12},\\
 3(x-1)(\sqrt3/2)^{v_2(x-1)} & x\equiv1\pmod{12}.
 \end{cases}
$$
For $q=12m+1$ with $m>0$ prime to three, take the least integer
$r\ge0$ for which
$$
 S^i y=S^r q,\qquad 0\le i\le2r,\qquad V(y)<V(q)
$$
for some unit $y$. Call it $R$, with $R=\infty$ if none exists.
A shortest arrival minimizes $i$ at finite $R$.

At site $u$ in the reverse word the nominal gap $a$ is one for
$u\equiv2\bmod3$ and two otherwise. Count a rejection $N$ if
$(2^a u-1)/3$ is a multiple of three, except when $a$ and the
preceding actual gap in reverse order are both two. There is no
preceding gap at the first step. Count adjacent pairs $22$ in the
actual word, with overlap.

**(1)** For each integer $n\ge1$ there are a finite $R$ and an
infinite arithmetic progression of $q$ with this $R$ and a unique
shortest arrival of depth $11n$. Its forward gap word is
$$
 (11121112213)(11113112213)^{n-1}.
$$

**(2)** For each odd $G\ge7$ and integer $d\ge1$ there are a
finite $R$ and an infinite arithmetic progression of $q$ with
this $R$ such that every shortest arrival has at least $d$
rejections $N$, at least $d$ pairs $22$, and at least $d$ gaps
equal to $G$.

In both constructions no unit of lower score reaches $S^j q$
in at most $R+j$ odd returns for any $0\le j<R$.

## What it says

The first word has exactly $n$ pairs $22$. In (2), the three
requirements hold together. At a unit the two smallest legal
inverse gaps lie among $a,a+2,a+4$ by reduction modulo nine.
Thus no fixed finite list of gaps suffices to produce shortest
arrivals in all cases.

For comparison, the
[finite search](evidence/_index.md) below $2^{22}$ finds some
arrival by the deadline in 211,269 of 233,017 cases by following
the nominal gaps and stopping at a nonunit or adjacent twos.
Allowing two interruptions and a choice between the first
two legal gaps covers another 20,760 cases. This tests
existence by the deadline. It does not require the arrival
to be shortest.

For the key ordering by $V(x)^2$ then $v_3(x-1)$, with zero key
at one, the same statements hold. The squared scores on the three
branches have binary valuations $6,4,0$ respectively. A primary
tie with $q$ therefore has secondary entry at least one, the
entry of $q$ itself.

## What it does not give

A longer arrival within the deadline could use simpler gaps.
The exclusion at earlier reference dates uses the deadline $R+j$.
The construction varies the input and makes no assertion about
unbounded delays on one trajectory.

## What was on file and what is new

[[theory/g2_divergence/L14405_delayed_contact_without_extra_affine_congruences/_index|L14405]]
uses the same score and protects a family of paths against
visitors of unrestricted duration with high probability.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
prescribes part of the reference path before contact under a
size comparison.
[[theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/_index|L15311]]
delays meetings of selected shifts of visitors to a moving
target on trajectories reaching one. Here the imposed pattern
lies on the shortest incoming path from a lower score at a
specified first radius.

**The search behind "new".** The comparison on 2026-12-26
used the ledger, theory, research and library cards for the score,
$23q-11$, first loss, lower-key visitors, and interruption
budgets. It concerns the cited constructions. No literature
search or external priority assessment was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The constructions and
price comparison come from Astra working notes. A separate
reader identified as Fable in the supplied material gave the
product identity used in the proof. Its independence is unverified.
The Astra card author read the notes and the referee argument,
derived both results
including the uniform estimates, and checked the finite
comparison by exact arithmetic. A second Astra reader checked
the estimates for both families, including the product over
distinct labels. No independent verification record or formal
proof is filed.

**Dependency roles.** The proof gives all its estimates here.
It adapts the inverse labels and score comparison of
[[theory/g2_divergence/L14405_delayed_contact_without_extra_affine_congruences/_proof|the proof of L14405]]
to a run of ones. It does not assume the sampling theorem there.

## How to verify

Read the [proof](_proof.md) for the two deadlines, the label
correspondence at every inverse depth, and the two ways of
bounding the product. From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence/main.py
```

## Roadmap

To exclude a fixed gap menu for every witness at the first
radius, one would need to control longer arrivals as well.
Here the comparison only reaches a depth below $2R$.
