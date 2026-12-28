---
name: theory/g0_cycles/L16051_occupation_of_disconnected_bands
desc: |
  Almost every logarithmic window of a positive odd cycle
  misses even adaptive unions of intervals of total binary
  log length 1.49 on a positive fraction of dates, with a
  height cutoff. An elementary range uses the period.
  Two scalar moment bounds extend the range.
tags: []
sources:
- Carbery, Li, Pang and Yung, Journal of Geometric Analysis 36 (2026), article 48, Theorem 6.1, equation (33)
id: L16051
statement: |
  On a positive odd integer cycle 2^e_i x_(i+1)=3x_i+1
  with positive integer e_i and least odd period K, let
  a/q=(sum_i e_i)/K in lowest terms and
  U=K/(3((sum_i e_i) ln 2-K ln 3)), summing one lap.
  Use log=log_2. For real V tending to infinity with V<=U
  assume either K>=V^0.31 or both V<=C q^(98/19)
  for fixed C>0 and the following scalar moment bounds.
  For every integer Q>=1, epsilon>0 and (k,h)=(3,6),(4,10),
  the integral over |t|<=Q^k of
  |sum_(0<=j<Q) exp(2 pi i t 2^(j/Q))/Q|^(2h) is
  O_epsilon(Q^epsilon). Put d=1.0005, n=ceil(log_3(100 V^d)),
  N=n+1+ceil(10^(-8)n), B=floor(sqrt(log n)).
  Except for O(K V^(-0.000001)) starting dates per lap, take
  any partition of the circular N-site window into at most
  floor(sqrt(n)) consecutive pieces, each with its own union
  of at most B intervals of total length at most 1.49.
  More than 10^(-9)n sites have log x outside the assigned
  union intersected with [0,d log V]. This also holds without
  intersecting whenever the first site is <=V^10 and some
  site among the last N-n is <=V^d. The same estimates hold
  with any prescribed positive integer B=o(log n).
  Along such sequences with V=U every probability weak limit
  of the empirical lap laws of log(x/U) gives full mass
  only to Borel sets of Lebesgue measure at least 1.49.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16051_occupation_of_disconnected_bands

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16051_occupation_of_disconnected_bands/_proof|_proof]]: Encode choices of integer levels on rotated phases.
Equal bit sums force equal terminal sums. Count directly
for long periods and use two scalar moments in the other
range. Round bands and encode the exceptions by variation.

[[theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence/_index|evidence/]]: Enumerate odd paths with integer terminal labels, compare
equal level sums, count binary tuple sums, and check the
numerical bounds by rational log enclosures.

***

**The allowed bands can change from piece to piece and can be
chosen after observing the window. Their total log length in
each piece controls the count even if they are far apart.**

## Statement

Take a cycle of positive odd integers with
$2^{e_i}x_{i+1}=3x_i+1$, positive integers $e_i$, and least
odd period $K$. Use binary logarithms except for $\ln$ and
explicit bases. Put
$$
 A=\sum_{i=0}^{K-1}e_i,\qquad \frac aq=\frac AK
 \text{ in lowest terms},\qquad
 \Lambda=A\ln2-K\ln3,\qquad U=\frac K{3\Lambda}.
$$
Take real $V\to\infty$ with $V\le U$. Use either range below.

- **Elementary.** Require $K\ge V^{0.31}$.
- **With scalar moments.** Require $V\le Cq^{98/19}$ for
  fixed $C>0$ and assume the following two estimates, for
  $(k,h)=(3,6),(4,10)$, every $\epsilon>0$, and all integers $Q\ge1$.

$$
 \int_{-Q^k}^{Q^k}
 \left|\frac1Q\sum_{j=0}^{Q-1}\exp(2\pi i t2^{j/Q})\right|^{2h}\,dt
 \ll_\epsilon Q^\epsilon .                                    \tag{1}
$$

Set
$$
 d=1.0005,\qquad n=\lceil\log_3(100V^d)\rceil,\qquad
 N=n+1+\lceil 10^{-8}n\rceil,\qquad B=\lfloor\sqrt{\log n}\rfloor.
$$
Except for $O(KV^{-10^{-6}})$ starting dates per lap,
the following holds for the $N$ successive sites beginning
there, continuing cyclically. Partition the window in any
way into at most $\lfloor\sqrt n\rfloor$ consecutive pieces.
Assign to each piece its own union of at most $B$ real intervals
of total length at most $1.49$. Write $F_j$ for the union at
date $j$, with $0\le j<N$ relative to the starting date $i$.

- More than $10^{-9}n$ dates have
  $\log x_{i+j}\notin F_j\cap[0,d\log V]$.
- If $x_i\le V^{10}$ and some $x_{i+j}\le V^d$ for
  $n\le j<N$, more than $10^{-9}n$ dates have
  $\log x_{i+j}\notin F_j$.

The exceptional set works for all these choices simultaneously.
One can also use any prescribed positive integer function
$B=o(\log n)$, with the threshold allowed to depend on it.
Bounds are uniform in the cycles and $V$ within each range
for fixed $C$ and moment constants where used.

For $V=U$ in either range, any probability weak limit on
$\mathbb R$ of the empirical lap laws of $\log(x_i/U)$
assigns full mass only to Borel sets of Lebesgue measure
at least $1.49$.

## What it says

The elementary estimate applies to every growing least period
by taking $V=\min(U,K^{1/0.31})$. With (1) one can take
$V=\min(U,q^{98/19})$. An upper bound $U\ll q^{98/19}$
permits $V=U$ under (1). Indeed
$a\ln 2-q\ln3=q/(3U)$. No logarithm estimate enters
the two stated ranges.

## What it does not give

The first count permits sites above $V^d$ to account for
every miss. The second requires two height conditions.
The weak limit assertion gives neither tightness nor a
density for the limit. The estimates do not exclude cycles.

## Comparison

L14495 counts misses of one interval of ratio up to $2.821$
on paths above a common lower cutoff. L15438 and L15439
also test single intervals measured from the minimum.
Here the cutoff is on the upper end and only the terminal
label in the counting argument needs a height bound.
The union can be disconnected, and the test within a
single window can change at many dates.

## Standing

Author proof at tier 0. The GPT-6 card author read a working
argument on cycle rank sums and derived the list count, the
conversion to adaptive unions, and the limit consequence.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No claim is assumed. Only the second
range uses (1), as explicit hypotheses. For their provenance,
[[theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|L14196, Section 8]]
derives the scalar estimates in dimensions three and four
from [[../library/carbery_li_pang_yung_2026_refined_decoupling/theorem_6_1|Carbery, Li, Pang and Yung, Theorem 6.1, equation (33)]],
at exponents $12,20$ for the curves
$(s,\ldots,s^{k-1},2^s)$. The library records the statement
as checked. The proof here assumes only the displayed scalar
estimates in that range and does not verify decoupling.

## How to verify

Check in the [proof](_proof.md) why the equality of terminal
sums needs integrality only at the end, how the short windows
are charged to a reduced block, and why choosing the unions
afterward has small cost. The
[[theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence/_index|finite checks]]
test the terminal sums, the binary moment inequality, and the
strict numerical margins.

## Roadmap

The window bounds hold in the two stated ranges. To control
the whole distribution at scale $U$ one would also need
bounds on excursions much higher than $U$.
