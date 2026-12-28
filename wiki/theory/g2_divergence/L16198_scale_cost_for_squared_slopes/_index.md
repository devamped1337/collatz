---
name: theory/g2_divergence/L16198_scale_cost_for_squared_slopes
desc: |
  An explicit bound on the number of scales admitting a simple
  shortcut path with few periodic pieces forces a growing number
  of cuts even for growing periods. It also bounds the squared
  slope mass near the maximal exponential speed.
tags: []
sources: []
id: L16198
statement: |
  Use binary logs. On positive integers T halves evens and sends
  odd x to (3x+1)/2. A simple segment of length N has all N+1 sites
  distinct. Its letters are the N departure parities. A positive
  integer period means letters that far apart agree wherever both
  are in the piece. Pieces partition the word into nonempty intervals.
  (a) For integer h>=2 put U=2^(32h), b=(32h)^8, A=64b ceil(log b)
  and G=16 ceil(log b).
  At most b(G+1) scales t=8^j with j a nonnegative integer and
  log t>=A admit a simple length-t segment starting at v<=2^(t/2)
  with at most h pieces of periods at most t/U^2.
  (b) For any simple length-N segment starting at x and period
  cap P>=1 put L=log(N/(P+1+log x)). If log L>=160 the minimum
  piece count at this cap is at least 2^(-11)L(L/log L)^(1/8).
  (c) On positive odd x put g(x)=v_2(3x+1), F(x)=T^(g(x)) x,
  G_m(x)=sum_{i<m}g(F^i x), P_m(y)=sum_{F^m x=y} 9^m/(4^(G_m(x)) y^2).
  For positive integer m, a=log m, log a>=170 and
  r=2^(-16)a(a/log a)^(1/8), every arrival at y>=(3/2)^m 2^(-17r/16)
  starts above 2^(19r/16). The sum of P_m(y) over these positive odd
  endpoints is at most 2^(1-19r/16).
  [map: shortcut T and odd return F]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:49:22Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16198_scale_cost_for_squared_slopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/_proof|_proof]]: Exclude many periodic segments at separated scales by comparing
the dimensions of local algebras in two bases. Deduce a bound for
squared slopes near maximum speed.

[[theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence/_index|evidence/]]: Check separation, variance and discard bounds at eight scales.
Compare prefix and suffix ranks on short lists of vectors.

***

**Only a bounded number of large scales allow a short list of
periodic pieces. The starting site and the periods may change
with the scale.**

## Statement

All logs are binary. On positive integers $T$ halves evens and
sends odd $x$ to $(3x+1)/2$. A simple length-$N$ segment has
$N+1$ distinct sites. Its word consists of the $N$ departure
parities. Partition the word into nonempty contiguous pieces.
A positive integer $p$ is a period of a piece if letters $p$
places apart in it agree. A partial final period is allowed.

**(a) Exceptional scales.** For integer $h\ge2$ put
$$
 U=2^{32h},\qquad b=(32h)^8,\quad A=64 b\lceil\log b\rceil,\quad G=16\lceil\log b\rceil.
$$
At most $b(G+1)$ scales $t=8^j$ with $j$ a nonnegative integer
and $\log t\ge A$ admit a simple segment of length $t$ starting
at $v\le2^{t/2}$ with at most $h$ pieces of periods at most $t/U^2$.

**(b) Piece count.** For any simple segment of length $N$ starting
at $x$, let $q_P$ be the minimum number of pieces of periods at
most $P\ge1$. Then
$$
 L=\log\frac{N}{P+1+\log x},\quad \log L\ge160
 \quad\Longrightarrow\quad q_P\ge2^{-11}L(L/\log L)^{1/8}.
$$

**(c) Endpoint tail.** For positive odd sites set $g(x)=v_2(3x+1)$,
$F(x)=T^{g(x)}x$, $G_m(x)=\sum_{i<m}g(F^ix)$ and
$$
 P_m(y)=\sum_{F^mx=y}\frac{9^m}{4^{G_m(x)}y^2}.
$$
For a positive integer $m$ put $a=\log m$. When $\log a\ge170$ set
$r=2^{-16}a(a/\log a)^{1/8}$. Every arrival at a site at least
$(3/2)^m2^{-17r/16}$ starts above $2^{19r/16}$, and
$$
 \sum_{y\ {\rm odd},\ y\ge(3/2)^m2^{-17r/16}}P_m(y)\le2^{1-19r/16}.
$$

## What it says

The count in (a) is $O(h^8\log h)$. After the initial scale,
the proof needs only $O(\log h)$ bits of separation between
successive selected scales. It compares the dimensions of two
local algebras after changing the entire transcendence basis.

For polynomial starts and $P\le N^{1-\gamma}$ with $0<\gamma<1$
fixed, $L\ge\gamma\log N-1$ eventually. The ratio of the required
piece count to $\log N$ tends to infinity. A very high odd arrival
from a small start would give too few even letters in a long simple
prefix, hence too few pieces even with period one.

## What it does not give

The number of exceptional scales gives no upper bound on their
locations. The onset in (c) is large, and $r=o(m^\delta)$ for
every fixed $\delta>0$. This tail gives no decay at any fixed
exponential base strictly between $1$ and $3/2$.

## What was on file and what is new

[[theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/_index|L15351]]
uses a Subspace Theorem input for parity partitions. Here the
determinant argument gives explicit constants and allows growing
periods without that input.
Under its hyperplane hypothesis,
[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|L15424(a)]]
already gives a stronger asymptotic piece count
$q_P\gg L^{8/7}/(\log L)^{1/7}$. Indeed, shorten each period to
at most the length of its piece. Solving the affine equation for
a repeating block gives a rational reference of odd denominator
and logarithmic height $O(P)$ at every phase. Its initial state
differs from the actual one since a return would violate simplicity.
Part (b) here needs no hyperplane hypothesis.

[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_index|L15467]]
already yields stronger eventual decay in (c). At separation one
it gives at least $(0.04802-o(1))a^2$ even departures in the first
$m$ shortcuts for $x\le2^{0.01a^2}$. Each even departure multiplies
the site plus one by at most $2/3$. Since $0.04802\log(3/2)>0.02$,
these starts eventually miss $(3/2)^m2^{-0.01a^2}$. Thus even the
tail bound $2^{1-0.01a^2}$ holds there eventually.
That comparison concerns the tail alone. Parts (a) and (b)
constrain pieces of arbitrary allowed periods.

For an explicit comparison with
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718(a)]],
take $a\ge2048$ and $\log x\le a^2$. Each shortcut interval
$[s,5s)$ for powers of eight $\sqrt m\le s\le m/8$ starts at
log height at most $a^2+1+s\log(3/2)<0.8s$. Let $N=4s$. If there
were $E\le(\log N)/32$ even dates at local positions $p_i$,
place the fractional parts of multiples zero through $65536^E$
of the vector $(100p_i/N)_i$ in $65536$ equal bins per coordinate.
Two vectors share a box. Their positive index difference $k$
gives a grid of denominator $100k\le100\sqrt N$ and mesh
$h=N/(100k)\ge2^{20}(E+\log N+8)$. All positions lie within
$h/65536$ of the grid. This contradicts the lower bound
$0.21921N$ on initial log height from L13718(a).
The disjoint intervals number at least $a/7$, each with over
$a/64$ even dates. Thus $G_m-m\ge a^2/448$. Since
$\log(3/2)/448>36/(16\cdot2048)$, the same product bound on
the site plus one gives the exclusion in (c) even with
$r=a^2/2048$. The scale theorem handles general periodic
pieces independently of this comparison.

## Standing

Proved, tier 0. The [proof](_proof.md) develops working notes on
periodic paths and changes of transcendence basis. The derivation
uses a determinant bound on multiplicity, valuations at two to
exclude small relations and disjoint intervals to count cuts.
A GPT-6.3 Astra reader independent of the source and card writers
examined the source argument, including the basis comparison
and the two distinct thresholds in (c), without assuming a
Subspace Theorem estimate. No independent verification record
or formal proof is filed.

**Dependency roles.** None. The proof derives its own parity
coding, first-visit reduction and mass bound.

## How to verify

Check the multiplicity bounds for the two determinants, the
separation of coordinate valuations and the number of scales lost
at each selection. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16198_scale_cost_for_squared_slopes/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test separation and variance
bounds and the rank inequality in dimension two. They do not exhaust the scales
in (a).

## Roadmap

For [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, exclusion of escape]]
one must also handle paths with many pieces, including paths
whose height grows subexponentially.
