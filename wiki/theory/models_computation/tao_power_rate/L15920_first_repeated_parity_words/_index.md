---
name: theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words
desc: |
  In two samples avoiding smaller visitors, the number of
  matching runs at a growing length has a Poisson limit
  independent of the excursion. At a positive measure of
  ternary inputs, infinite formal survivors attain the
  dimension allowed by the walk floor.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L15920
statement: |
  Use positive shortcut T(2v)=v,T(2v+1)=3v+2, binary logs,
  theta=log 3, p=1/theta, a=H_2(p), eta=1-a, q=p^2+(1-p)^2,
  c=-(log q)/2, w_n=2^(-eta n)n^(-3/2). J_i counts ones before
  i in the departure bits, h_i=theta J_i-i. Sample x uniformly
  through X. S_n requires x>1 and no site through n reached by
  any smaller positive start at any date. E_n also requires the
  first shared odd site to exist and be the first odd below x.
  In the L14450 formal law Q use fair bits, one independent Haar
  ternary input and the strict gain then offset comparison with
  all compatible words, with no x>1 test, reading below as h_i<0.
  Let b(m) be the first second start of two matching m-bit
  blocks, indexing from zero and allowing overlaps.
  (a) As n grows with X/(2^n n^(1/eta)) tending to infinity,
  for A=S_n,E_n, Q(A) is comparable to w_n and the joint masses
  of A and all n+l bits and e initial trits differ from Q in
  absolute sum by o(w_n), for each fixed l,e>=0.
  (b) Given A, if m tends to infinity, N+m<=n, N q^(m/2)->u
  in (0,infinity), matching pairs i<j<=N with i=0 or unequal
  predecessors tend in count to Poisson((1-q)u^2/2), independent
  in the limit of the standard excursion limit of interpolated
  log(T^i x/x)/sqrt((theta-1)n) at i/n. No pair iff b(m)>N.
  (c) On a positive Haar set of fixed trit inputs the infinite
  formal survivors have binary Hausdorff dimension a and zero
  a-measure, even with h_j>0 for j>0, eventually
  sqrt(j)/(log j)^(1+delta) << h_j << sqrt(j ln ln j)
  for every delta>0 and log b(m)/m -> c. For Haar terminal
  input the maximizing incoming length has mass comparable
  to w_n at n.
  (d) For fixed integer d>=0 and x_t>0, 0<=t<=d, let
  N_t=floor(x_t q^(-(m+t)/2)), R_t=max_(0<=j<=t) x_j q^(-j/2),
  R_(-1)=0. The joint probability of b(m+t)>N_t for all t tends
  as m grows to exp(-(1-q)/2 sum_t q^t(R_t^2-R_(t-1)^2))
  on either sample if N_t+m+t<=n for each t and under a law
  on each of the restricted fibers in (c). The empirical fraction
  through M lengths has this limit almost surely in those fibers
  as M grows and in probability on the integer samples for
  M=(log n)/c+o(log n). Under the rational Subspace
  Theorem at infinity, 2 and 3 the integer results (b),(d) extend
  to log X>=(1-epsilon)n for some fixed epsilon>0.
  [map: positive shortcut T and formal branch words]
status: proved
tier: 0
depends_on: [L14061, L14064, L14450, L14526]
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_proof|_proof]]: Compare ordered words using full octaves. Reserve bits
to absorb the total count constraint. On infinite tapes
bound the cost of prescribing bits by stopping the walk.

[[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/_index|evidence/]]: Compare finite incoming maximization with prefix survival.
Check the earliest eligible second start for overlapping
blocks and the forests for pairs of unequal shifts.

***

**The first repeated block of $m$ parities typically starts
for the second time on scale $q^{-m/2}$.** The law below
includes overlaps and the last possible start before a
deadline. Both locations of the match are free.

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Index the
departure bits from zero. Put $J_i$ equal to their sum before
date $i$. Use binary logarithms and binary entropy. Write
$$
 \theta=\log 3,\quad p=1/\theta,\quad a=H_2(p),\quad
 \eta=1-a,\quad w_n=2^{-\eta n}n^{-3/2},\quad h_i=\theta J_i-i,
$$
$$
 q=p^2+(1-p)^2,\qquad c=-\tfrac12\log q.
$$
Under $P_X$ choose a uniform integer $1\le x\le X$. A site
is shared if reached at any date by any smaller positive
integer. Let $H$ be the first shared date, allowing infinity.
Use $S_n=\{x>1,H>n\}$ and its subset $E_n$ where the first
shared odd site exists and is the first odd site below $x$.

Under $Q$ take independent fair bits and one independent
$z$ of Haar law $\nu$ on $\mathbb Z_3$. A word $w$ composes
the branches $x/2,(3x+1)/2$ in reading order to give
$F_w(x)=g_w x+C_w$, $g_w=3^{J(w)}2^{-|w|}$ with $J(w)$ ones.
A prefix $w$ at date $i$ is shared if for some finite word $v$
$$
 F_w(z)\in C_v+3^{J(v)}\mathbb Z_3,\qquad
 (g_v,C_v)>(g_w,C_w)
$$
in real lexicographic order. Allow empty words and all incoming
durations. Use $S_n=\{H>n\}$ and define $E_n$ as above with
odd read from bit $i$ and below read as $h_i<0$.

Write $b(m)$ for the least $j$ such that some $0\le i<j$
starts the same $m$-bit block as $j$. Allow overlaps.
A match on an integer path means the two sites agree modulo
$2^m$. The repeat is complete after $j+m$ bits.

**(a) Ordered observations.** Let $n\to\infty$ and
$X/(2^n n^{1/\eta})\to\infty$. For $A=S_n$ or $E_n$ record
all $n+l$ bits and the initial $x$ or $z$ modulo $3^e$ as $O$,
for fixed integers $l,e\ge0$. Then
$$
 Q(A)\asymp w_n,\qquad
 \sum_o |P_X(A,O=o)-Q(A,O=o)|=o(w_n).                             \tag{1}
$$

**(b) One length.** Given $A$ under $P_X$ in this range, take
integers $m\to\infty$, $N+m\le n$, $Nq^{m/2}\to u\in(0,\infty)$.
Count matching pairs $0\le i<j\le N$ with $i=0$ or unequal
predecessor bits. This count $W$ satisfies
$$
 W\Rightarrow {\rm Poisson}((1-q)u^2/2),\qquad
 \Pr(b(m)>N)\to\exp(-(1-q)u^2/2).                                 \tag{2}
$$
The joint limit with the linear interpolation of
$\log(T^i x/x)/\sqrt{(\theta-1)n}$ at $i/n$ is the product
with standard Brownian excursion in $C[0,1]$.
For $N=n-m$ and $m-(\log n)/c\to v$ finite, the probability
that the longest repeat inside the first $n$ bits is shorter
than $m$ tends to $\exp(-(1-q)q^v/2)$. The rounding matters.

**(c) Infinite formal survivors.** On a set of $z$ of positive
$\nu$-measure the tapes with $H=\infty$ have Hausdorff
dimension $a$ and zero $a$-dimensional measure, using distance
$2^{-j}$ at first differing bit $j$. This holds even requiring
$h_j>0$ at all $j>0$ and, for every $\delta>0$, eventually
$$
 \frac{\sqrt j}{(\log j)^{1+\delta}}\ll h_j
 \ll\sqrt{j\ln\ln j},\qquad
 \lim_{m\to\infty}\frac{\log b(m)}m=c .
$$
In particular $\sum_j 2^{-\beta h_j}<\infty$ for every $\beta>0$
on this restricted set. Each such fiber admits a probability
law concentrated on this set with the properties in (d).
Separately for Haar terminal $y$ maximize $(g_v,C_v)$ over
all $v$ with $y\in F_v(\mathbb Z_3)$. The winner is almost
surely unique and its length $R$ satisfies $\nu(R=n)\asymp w_n$.

**(d) Adjacent lengths.** Fix an integer $d\ge0$ and positive
$x_0,\ldots,x_d$. Put $N_t=\lfloor x_t q^{-(m+t)/2}\rfloor$,
$R_t=\max_{0\le s\le t}x_s q^{-s/2}$ and $R_{-1}=0$. Then
$$
 \Pr\{b(m+t)>N_t\ \text{for all }0\le t\le d\}
 \to\exp\left(-\frac{1-q}{2}
          \sum_{t=0}^d q^t(R_t^2-R_{t-1}^2)\right).               \tag{3}
$$
This holds as $m\to\infty$ under the fiber laws in (c) and
on both integer samples of (b) if $N_t+m+t\le n$ for each $t$.
The empirical fraction of lengths $1\le m\le M$ passing the
joint test tends to the right side almost surely in the fibers
as $M\to\infty$, and in probability for the integer samples
with $M=(\log n)/c+o(\log n)$. For this fraction use the actual
infinite tapes even when a threshold goes beyond the deadline.

Under the rational Subspace Theorem at $\infty,2,3$, the integer
conclusions of (b) and (d) also hold for $\log X\ge(1-\epsilon)n$
for some fixed $\epsilon>0$. This extension does not assert (1).

## What it does not give

The formal input and the binary tape need not come from the
same positive integer. The results neither construct an escaping
integer nor exclude one. Agreement of parity blocks alone does
not imply equality of sites.

## What was on file and what is new

[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061]]
compares a prescribed tape with a sample. Here we search over
both locations and count runs from their left ends.
[[theory/g2_divergence/L15470_two_scales_for_first_repetitions/_index|L15470]]
gives lower bounds on repeat times for simple paths under a
size restriction. Our repeat lengths at the deadline grow only
logarithmically in the sample duration.

**The search behind "new".** The comparison covered the claim
registers, proposed statements and related notes on first
repetitions, overlapping words, prescribed tapes, formal survival
and contact records. It was confined to the local corpus.

## Standing

Proved at tier 0, recorded by Plasma AI. The working notes
*Infinite formal survivors and the maximizing incoming word*,
*First repeats at one growing length and in empirical distributions*
and *The first matching run at one growing length* develop earlier
arguments on infinite survivors and repeat statistics. A separate
GPT-6 Astra reader checked the ordered transfer, count and
excursion arguments, formal fibers and adjacent and empirical
extensions at the cited inputs. The GPT-6 card author reconstructed
the deductions. The source reading does not certify this text
or the upstream results. No formal verification is claimed.

**Dependency roles.**
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061 gives both sample sizes and the ballot estimates]].
[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|L14064 supplies the local decisions and the excursion limit]].
Only the excursion conclusion uses its bridge and radial limits.
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 compares all incoming durations in full octaves]].
Only the extended range uses
[[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index|L14526 Sections 1 to 5]]
and through it the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem at infinity, two and three]].

## How to verify

In the [[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_proof|proof]]
check the order of the two cutoffs, the conditional sampling
with a fixed total, and the two types of overlapping pairs.
The [[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/_index|finite checks]]
compare incoming words and matching runs by enumeration.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/evidence/main.py
~~~

## Roadmap

Can the formal model give any control on the thin set where a
single positive integer supplies both inputs? The product measure
of this countable set is zero.
