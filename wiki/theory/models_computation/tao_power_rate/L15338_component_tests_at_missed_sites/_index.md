---
name: theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites
desc: |
  Finite odd-return graphs test escape and convergence
  on a progression of missed targets. The fractions
  disagreeing in consecutive graphs are summable.
  Positive moments of clearing peaks correspond to
  weighted sums. The limiting fraction is left open.
tags: []
sources: []
id: L15338
statement: |
  Let M=1458, y_i=223+Mi, X_i=3171+20736i (i>=0).
  Draw G_i by taking the first n odd-return arrows from
  each unit (positive and prime to six) in [X_i,3X_i/2),
  for fixed 14<=n<=19. Write K_i for the earliest odd return
  number (including zero, allowing infinity) to y_i from
  such a unit. For every finite list of unit arrows the
  indicator of simultaneous presence in G_i changes O(1)
  times over i, with an absolute bound. For N>=2 and fixed
  integer shifts D containing zero, |D|<=4, sample j uniformly
  with N<=j+h<2N and K_(j+h)>=m for all h in D, where m=m(N)
  is any positive integer or infinity. There are >>_D N bases.
  Require agreement of the y_(j+h) in shortcut site and odd
  count at t=floor((log_2 N)/4) in each numerator below.
  Read the bit at the odd part w of that site in any G_i,
  N<=i<2N. Use either test throughout. The bit is one if
  w is absent or its weak component lacks a directed cycle
  (resp. the vertex one). Clearing means eventual periodicity
  (resp. reaching one). On clearing starts H is the full
  shortcut peak. The probability V_N of agreement and bit one
  tends to the natural density of nonclearing starts for any
  choice of i, even depending on j. Zero liminf is equivalent
  to universal clearing. A power saving in V_N is equivalent
  to universal clearing with polynomial peaks. Write U_N,
  W_N,A_N for the probabilities of agreement and differing
  bits somewhere in the window, in G_j versus an independent
  uniform graph, and in G_N versus G_(N+1), respectively.
  For all sufficiently small p>=0, finiteness is equivalent
  for the sums of N^(p-1) U_N, N^(p-1) W_N, N^p A_N over N
  and of pi(z) H(z)^p over clearing heads under the L13778
  law. All are finite at p=0. A power saving in any difference
  probability is equivalent to polynomial peaks on clearing
  starts alone. The same conclusions hold for the smaller
  samples specified below, including polynomially many
  shifts. With probability 1-O(N^(-c)) for some absolute c>0
  all graph bits at the odd parts of the individual date-t
  sites are unchanged as i ranges within sqrt(N) of j in
  the window, even without requiring agreement.
  One may test entry into any fixed decidable family of
  cycles. With uniformly computable samples the sum of A_N
  and the clearing density determine each other to b bits
  with b+O(1) bits of the other. For all cycles the sum
  determines the vector of basin densities to the same
  absolute precision in l1. A power bound on W_N or U_N
  outside a set of upper natural density less than 1/2
  suffices for polynomial peaks on clearing starts.
  For ordinary samples and either original test define
  D_N by agreement, bit one at N and bit zero thereafter
  at the same odd unit. For f_N=A_N or D_N, put
  q_0=1-(1-H_2(1/log_2 3))/4 using binary entropy. For
  real q>=0 the sum of f_N^q through X has order
  X^(q_0-q)/sqrt(log X) below q_0, sqrt(log X) at q_0
  and one above q_0. At power zero count positive terms.
  The lower bound uses the finite-place rational Subspace
  Theorem through L14134. No clearing hypothesis is used.
  [map: shortcut T and positive odd return S]
status: proved
tier: 0
depends_on: [L13778, L13804, L13814, L14106, L14115, L14134, L14135, L15336, L15337]
created: 2026-12-26T06:49:01Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/_proof|_proof]]: Replace the full vector of first visits by a ternary test.
Count strict arrivals on simultaneous classes and show
that their late paths are drawn in every graph of the
window. Compare the disagreement probabilities with
the mass of heads in intervals of peak heights.

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/changes|changes]]: Check that rounding an inverse endpoint leaves no
isolated hole on the progression. This bounds changes
of simultaneous presence for every finite list of
arrows. Pool the exceptional paths over a dyadic
interval to obtain the extra power for adjacent graphs.

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence/_index|evidence/]]: Test the inverse endpoints on progressions, two forced
hits, parity lifts and moving windows. Compare actual
graphs with a vanishing and reappearing path.

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/powers|powers]]: The adjacent and last changes have the same sharp
threshold for summing fractional powers. The upper
bound uses a larger tilt. The lower bound counts distinct
targets whose arrows first occur after the test date.

[[theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/recovery|recovery]]: Recover the clearing density from the sum of changes.
Keep the actual cycle at discovery to recover all the
basin densities at once. A rate on most windows also
tests a polynomial peak bound on clearing starts.

***

**A finite graph built from a short band of starts can test
convergence on a sample of sites that the band itself misses.
The sum of the fractions changing verdict between consecutive
graphs is finite.**

## Statement

Write $T(2x)=x$, $T(2x+1)=3x+2$ for the positive shortcut and
$J_t$ for the number of odd departures in $t$ steps. For odd
$x$ let $Sx$ be the odd part of $3x+1$. A unit is a positive
integer prime to six. For $i\ge0$ put
$$
 y_i=223+1458i,\qquad X_i=(128y_i-5)/9=3171+20736i.
$$
From each unit in $[X_i,3X_i/2)$ draw the first nineteen
arrows of $S$. Form $G_i$ by identifying repeated vertices
and arrows, keeping endpoints and loops. Let $K_i$ be the
least $k\ge0$ for which some such start reaches $y_i$ after
$k$ returns, infinity if none. Thus $K_i\ge19$ means the
arrow out of $y_i$ is missing in $G_i$.

Choose any fixed set $D$ of one to four integer shifts
including zero. For $N\ge2$ take the uniform distribution
on bases $j$ with
$$
 N\le j+h<2N,\qquad K_{j+h}\ge m\qquad(h\in D).
$$
The common depth $m=m(N)$ may be any positive integer or
infinity. There are $\gg_D N$ bases for large $N$. Count an
event below only if the rows $y_{j+h}$ have the same site
and the same odd count at $t=\lfloor(\log_2 N)/4\rfloor$.
Use **all** selected bases in the denominator. Agreement
has probability tending to one. Read the graph at the odd
part $w$ of that common site.

There are two tests. In each, give $w$ bit one if it is absent
or if its weak component lacks the indicated object.

| Object | When an actual positive orbit clears | Density $\rho$ counted by bit one in the limit |
|---|---|---|
| A directed cycle | It is eventually periodic | Escape to infinity |
| Vertex one | It reaches one | Failure to reach one |

Write $H(x)=\max_{r\ge0}T^r x$ on clearing starts. Use the
window of indices $N\le i<2N$. The following probabilities
include the agreement requirement.

* $V_N$ counts bit one in any one graph in the window. Its
  index may depend on the base, for example $i=j$.
* $U_N$ counts a difference of bits somewhere in the window.
* $W_N$ counts a difference between $G_j$ and $G_i$ for an
  independent uniform $i$ in the window.
* $A_N$ counts a difference between $G_N$ and $G_{N+1}$.

Use zero at the finitely many scales with empty samples.
The density $\rho$ in each test is natural density on all
positive integers. For either test
$$
 V_N\to\rho,\qquad
 \liminf_N V_N=0\quad\Longleftrightarrow\quad
 \text{every positive start clears}.
$$
A power bound $V_N=O(N^{-\epsilon})$ for some $\epsilon>0$
is equivalent to universal clearing with a common polynomial
bound on $H(x)$ in $x$.

Use the head law $\pi$ of [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]. Its support consists of
the units $z$ for which the earliest minimum of
$2^{r/128}T^r z$ occurs at $r=0$. For all sufficiently small
fixed $p\ge0$ the following four series are finite together
or infinite together.
$$
 \sum_{N\ge2}N^{p-1}U_N,\qquad
 \sum_{N\ge2}N^{p-1}W_N,\qquad
 \sum_{N\ge2}N^p A_N,\qquad
 \sum_{z\ {\rm clearing}}\pi(z)H(z)^p.
$$
In particular $\sum_N A_N<\infty$ and
$\sum_k\sup_{2^k\le N<2^{k+1}}U_N<\infty$ unconditionally.
A power bound on **any one** of $U_N,W_N,A_N$ is equivalent
to a polynomial peak bound on the clearing starts alone.

The extra power of $N$ for adjacent graphs comes from a
deterministic result. For every finite list of arrows
$v\to Sv$ with unit tails, the truth of their simultaneous
presence in $G_i$ changes only a bounded number of times as
$i$ increases. The bound is absolute, independent of the
list and its largest tail. All conclusions hold also with
any other fixed number of arrows from fourteen to eighteen
in each graph, keeping the same $K_i$ and using the chosen
depth in the missing-arrow test.

**Smaller samples.** For some absolute $b>0$ the results
also hold with these two successive selections, allowed
to vary with $N$.

1. Use integer shifts $0\in D\subset[-N^b,N^b]$ and keep
   the same window condition on $j+h$. Select by membership
   of $(K_{j+h})_{h\in D}$ in any specified subset, retaining
   at least $N^{1-b}$ bases.
2. Set $q=\lfloor b\log_2 N\rfloor$. For $q\ge1$ retain any nonempty
   collection of classes of $j$ modulo $2^{q-1}$ giving
   agreement of all sites and counts at date $q$.

Use zero at earlier scales with $q<1$.
For large $N$ this leaves $\gg N^{1-2b}$ bases, even for
a single class in step 2. Step 1 may require simultaneous
marks $K_{j+h}\ge m$ on a suitable arithmetic progression
of polynomially many shifts. No eighteen consecutive
shifts all pass at depth nine.

In either sample, read each row at its own date-$t$ odd part,
even when there is no agreement. With probability
$1-O(N^{-c'})$ for some absolute $c'>0$, every row has
unchanged bit as $i$ varies over the window within $\sqrt N$
of $j$. Thus one may use $G_{j+h}$ for each row in place of
$G_j$ at this cost.

**Cycle families and precision.** All assertions extend to
clearing defined as entry into any fixed decidable family
of odd cycles. For uniformly computable selections the total
$\sum_N A_N$ and the clearing density determine one another
to error $2^{-b}$ using precision $b+O(1)$ bits. A computable
bound tending to zero for the series tail exists exactly
when entry into that family is decidable. For the test of
all cycles one may recover the entire vector of cycle basin
densities with total absolute error at most $2^{-b}$ with
the same precision overhead.

For the two window probabilities $W_N,U_N$ a power bound
on either one outside a set of upper natural density
strictly below $1/2$ already implies a polynomial peak
bound for clearing starts.

**Sharp threshold for ordinary samples.** Use either of the
two original tests at any fixed depth from fourteen to
nineteen. Define $D_N$ by agreement and the event that
the bit is one at $N$ and zero thereafter at the **same**
$w$. Use $f_N=A_N$ or $D_N$ and
$$
   q_0=1-\frac{1-H_2(1/\log_2 3)}4=0.98748888\ldots
$$
with binary entropy $H_2$. At exponent zero count the
positive terms. For every fixed real $q\ge0$,
$$
 \sum_{2\le N\le X} f_N^q\asymp
 \begin{cases}
 X^{q_0-q}/\sqrt{\log X}&0\le q<q_0,\\
 \sqrt{\log X}&q=q_0,\\
 1&q>q_0 .
 \end{cases}
$$
At equality the additional weight $(\log N)^{-a}$ gives
convergence exactly for $a>1/2$. Also $\sum_N N^p f_N$
diverges for every $p\ge1-q_0$. The [proof](powers.md)
gives all lower bounds using paths that reach one. It
also gives recovery of the clearing density to $b$ bits
from $\lceil qb\rceil+O(1)$ bits of $\sum_N A_N^q$
for fixed computable $q_0<q<1$ and uniformly computable
ordinary selections.

## What it says

For $D=\{0\}$ and $m=19$ each test involves only finite
graphs and finite orbits. Even on a sample selected for
failure of the first visits, paths from the later odd site
to prescribed small targets occur in **every** graph in
the window with the same leading frequency as for ordinary
odd starts. The [proof](_proof.md) gives the uniform
relative estimate. The [change bound](changes.md) proves
the adjacent comparison without monotonicity.

## What it does not give

A nonclearing path has a constant bit. Even summable changes
cannot exclude a positive limiting fraction with bit one.
No value of either limiting density is deduced here. The
test with $m=\infty$ need not be decidable. The path used
in the graph starts at the odd part of the later site,
which may differ from the missed target.

## Related results

[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] gives the coverage strictly below the equality
line and [[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|L15337]] bounds the fraction missed on it.
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]] tests a polynomial peak bound by repeated discovery
in two blocks of a reversible walk. [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] counts strict
arrivals in single progressions. Here the first-visit vector
selects the sample and successive finite graphs yield a
summability criterion that also applies when some paths
never clear.

## Standing

Proved at tier 0. No independent verification is filed.

**Dependency roles.** The density formula uses [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] supplies the strict arrival asymptotic and
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]] supplies the bounds for large heads and late
paths. [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] and [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] give agreement for fixed
and growing families respectively. [[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] supplies the
drawn interval and its depth-thirteen exceptions.
[[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|L15337]] supplies the density and the bound for late
first visits. The finite calculation for the changes is
part of this proof. For the sharp threshold, [[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106]]
counts distinct middle residues and [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]] gives
first visits in growing progressions using the finite-place
rational Subspace Theorem.

## How to verify

Read the [arrival argument](_proof.md) and the
[proof for successive graphs](changes.md), including
the shell estimate for exceptional bases. Check the
[recovery of the density](recovery.md), especially the
adjustment of the two lower approximations. In the
[proof for powers](powers.md) check the pooling of changes
over each octave and the disjoint sets of terminals used
for the lower bound. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the finite checks.

## Roadmap

No mathematical obligation remains for this statement.
