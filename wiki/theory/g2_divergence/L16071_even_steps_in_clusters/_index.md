---
name: theory/g2_divergence/L16071_even_steps_in_clusters
desc: |
  If the even dates lie in a few short intervals, then the
  starting height is large. Summing the local counts gives
  a squared logarithmic floor with leading coefficient
  1/(16 log_2 6) for every positive odd-denominator rational.
tags: []
sources: []
id: L16071
statement: |
  Use T(x)=x/2 at even numerators and (3x+1)/2 at odd ones
  on positive rationals x=a/q in lowest terms with q odd.
  Logs are binary. Put H=max(a,q), alpha=log 3, l=log 6.
  Count even departures E_t among dates 0 through t-1.
  A gap is a maximal run of even departures in the range counted.
  For integers N>=2^100 with log H<=N/7, if all even dates
  in the first N departures lie in rho intervals of ell
  consecutive integer dates starting between 0 and N-1
  (rho>=0, ell>=1), then rho>(log N)/8 or
  max(E_N,ell)>N/(50000*64^rho). In particular E_N>(log N)/8.
  For all integers t>=0, U=max(2^98,ceil(8 log(a+q))),
  u=log U, L_t=log max(1,t), one has
  E_t>=(max(L_t-l,0)^2-u^2)/(16l). Thus for fixed x
  liminf E_t/(log t)^2>=1/(16l)>1/42.
  For t>=6U put M=floor(log(t/U)/l), s_j=6^j U for 0<=j<M.
  For any 0<c<=1/8, if every window from s_j through 6s_j-1
  has at most (5s_j)^(1-6c)/50000 even departures, the
  number of gaps in the first t departures exceeds
  c sum_(j<M) log(5s_j)-(M-1). The date tau_i of even departure i>=1
  is at most 6*2^(sqrt(u^2+16l(i-1))). For integer x=n it is
  also at most i-1+log(n+1)(alpha^i-1)/(alpha-1).
  [map: shortcut T on odd-denominator rationals]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16071_even_steps_in_clusters

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16071_even_steps_in_clusters/_proof|_proof]]: Align the starting dates of the covering intervals.
Weights with rounded exponents let one cancel a band of
coefficients on a nonintegral grid. The first nonzero
coefficient controls the sign. Sum the local counts in
disjoint windows.

[[theory/g2_divergence/L16071_even_steps_in_clusters/evidence/_index|evidence/]]: Check the constants and the alignment of pairs of dates.
Realize sparse sets of even dates by ordinary rational
orbits and test cancellation and divisibility on four
grid cells.

***

**For every fixed positive rational with odd denominator,
the lower limit of the even count divided by the square of
the binary logarithm of time is at least $1/(16\log_2 6)$.**

## Statement

Let $x=a/q$ with $a,q$ coprime positive integers and $q$ odd.
Use $T(x)=x/2$ at even numerators and $(3x+1)/2$ at odd ones.
All logs are binary. Put
$$
 H=\max(a,q),\qquad \alpha=\log3,\qquad l=\log6 .
$$
Write $E_t=E_t(x)$ for the number of even departures among
$T^i x$ for $0\le i<t$. A gap in an interval is a maximal
run of even departures within it.

Suppose $N\ge2^{100}$ is an integer with $\log H\le N/7$.
Cover the even departure dates before $N$ by $\rho$ intervals
of $\ell$ consecutive integer dates each, beginning at dates
from 0 to $N-1$. Allow $\rho\ge0$ and $\ell\ge1$ integral.
Then
$$
 \rho>\frac{\log N}{8}
 \quad\text{or}\quad
 \max(E_N,\ell)>\frac{N}{50000\cdot64^\rho}.
$$
In particular $E_N>(\log N)/8$.

Set $U=\max(2^{98},\lceil8\log(a+q)\rceil)$, $u=\log U$,
and $L_t=\log\max(1,t)$. For every integer $t\ge0$,
$$
 E_t\ge\frac{\max(L_t-l,0)^2-u^2}{16l},\qquad
 \liminf_{t\to\infty}\frac{E_t}{(\log t)^2}
 \ge\frac1{16l}>\frac1{42}.
$$
For $t\ge6U$ put $M=\lfloor\log(t/U)/l\rfloor$ and
$s_j=6^j U$ for $0\le j<M$. Take any $0<c\le1/8$.
If every window from $s_j$ through $6s_j-1$ has at most
$(5s_j)^{1-6c}/50000$ even departures, the number of gaps
before $t$ is strictly greater than
$$
 c\sum_{j<M}\log(5s_j)-(M-1).
$$

The date $\tau_i$ of the $i$th even departure, $i\ge1$,
satisfies
$$
 \tau_i\le6\cdot2^{\sqrt{u^2+16l(i-1)}}.
$$
For positive integers $x=n$ one also has
$\tau_i\le i-1+\log(n+1)(\alpha^i-1)/(\alpha-1)$.

## What it says

Even dates in one short interval cost just one coordinate
in the simultaneous approximation. Arbitrary odd dates
may separate them within that interval. At $\rho\le(\log N)/20$
the lower bound on $\max(E_N,\ell)$ is at least
$N^{7/10}/50000$. The time estimate using $n+1$ also
applies before the squared logarithm gives a positive count.

## What it does not give

The global estimate counts even departures without requiring
them to lie in separate gaps. The global gap estimate has
an additional hypothesis on each window. Neither count
forces a positive proportion of even steps as in
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|the density question L984]].

## What was on file and what is new

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (c)]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (d)]]
give a squared logarithm with coefficient $1/400$ for
integers and positive rationals respectively. The present
coefficient is larger and the fixed term in $U$ is $2^{98}$
in place of $2^{1000}$.
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (a)]]
uses the starts of gaps. Here arbitrary covering intervals
are allowed.

[[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/_index|L14620]]
proves $\log H>0.21921N$ if $E_N\le(\log N)/17$ and
$N\ge2^{1000}$. Its lower bound on height is larger in
that range. The present argument allows $(\log N)/8$
even dates, takes effect at $2^{100}$, and treats clusters.
It uses the weighted basis from
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof|the seed lemma of L13718]]
with a larger degree allowance. This permits a grid with
substantially wider errors. The elementary estimate for
integer waiting times is related to
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|the word-length estimate in L13560 (b)]].

**The search behind "new".** The comparison covers the ledger,
divergence claims and research, and library cards. The search
used squared logarithms, even steps, gap counts, clusters,
the height constant $0.21921$, and the coefficient $1/42$.
The comparison is limited to the stated bounds. No outside
priority search was made.

## Standing

Author-recorded at tier 0. A Fable 5.2 writer gave the
cluster question, an integer estimate using two polynomial
orders, the summation over windows, and the elementary
waiting-time argument. A separate Fable 5.2 reader examined
that version, including the rounding and the window endpoints.
The reader was distinct from the card author. Independence
from the writer in the verification sense is unconfirmed.
The card author (GPT-6) derived the weighted one-order
argument, the estimates for rational starts, and the
consequences here. The earlier reading does not cover this
proof. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The argument proves the segment identity,
grid estimates, polynomial construction, and counting steps
directly. L13718 supplies the idea of rounded weights. No
claim statement or external theorem is assumed.

## How to verify

In the [proof](_proof.md) check the cost of covering the
intervals, the number of coefficients cancelled, and the
leading coefficient of the integer used for the contradiction.
The [finite checks](evidence/_index.md) include actual
rational orbits with prescribed even dates on a shorter
grid and check the displayed constants exactly.

## Roadmap

The [[research/g2_divergence/growth_ceiling_l984/counting_methods|counting and digit methods for L984]]
explain the limitation of summing logarithmic counts over
geometrically spaced windows. The argument here retains
that order of growth.
