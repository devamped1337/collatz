---
name: theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates
desc: |
  For three or more translates, the least probability of simultaneous
  agreement follows a Gaussian range law at fixed size. For growing
  sparse sets of k shifts below 2^r the deadline scale is r ln k.
  Common sites reached at different dates obey the same laws up to
  the binary length of the sample. Neither law settles convergence.
tags: []
sources: []
id: L15390
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and J_m the
  number of odd departures in m steps. For integers r,m>=1,
  2<=k<=2^r take a k-set A of integers in [0,2^r). Let P_m(A)
  be the probability, for x a positive lift of a uniform
  residue mod 2^m, that (T^m,J_m) agrees on all x+h, h in A.
  Put gamma=1-(log_2 3)/2, q=r/gamma, H=sqrt(q ln k).
  For all parameters 1-P_m(A)=O(H/sqrt m).
  As r tends to infinity take either k fixed or k tending to
  infinity with ln k=o(r). Let G be the range of k independent
  standard normals. For fixed k put F(m)=0 for m<=q and
  F(m)=E erfc(G/(2 sqrt(m/q-1))) otherwise, D=E G sqrt(q/pi).
  For growing k put F(m)=erfc(sqrt(2) H/sqrt m), D=2 sqrt(2/pi) H.
  Uniformly in m, min_A P_m(A)=F(m)+o(1). Along any sequence
  with m/H^2 tending to infinity, 1-min_A P_m(A)~D/sqrt m.
  For uniform A, optionally conditioned on containing 0, these
  conclusions hold for P_m(A) in probability (supremum error
  over m for the additive law). For fixed k the fraction exceeding
  any fixed positive tolerance in additive or respective relative
  error is O(exp(-c r)) for some c>0 depending on k and tolerance.
  In any X consecutive positive integers, 1<=m<=floor(log_2 X),
  let Q_m(A) be the fraction of x with all T^(t_h)(x+h)
  equal for some integers 0<=t_h<=m. If C_m(A) is the fraction
  with (T^m,J_m) constant over the translates in this interval,
  0<=Q_m(A)-C_m(A)<=C k X^(-c_0) for some absolute C,c_0>0
  and every r,k.
  As X,r tend to infinity both minimum and sampling laws hold
  for Q_m in place of P_m over this range of dates, uniformly
  in the interval location.
  For A={0,1}, say the pair merges on first agreement of site
  and count at the same date. Of 2^47 residues, 65211163757147
  merge by 47, including 221031241437 first merging at 47.
  At each date write g for the absolute count gap and Y,X for
  the sites in decreasing count order, ties arbitrary. Exactly
  43102153277468366528971476013092262898 of 2^126 residues
  merge by 126 with g<=9 and abs(Y-3^g X)<=16*3^g at every
  date through merger. Thus P_126({0,1})>25333/50000.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14401]
created: 2026-12-26T11:03:00Z
updated: 2026-12-26T11:03:00Z
---

# theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_proof|_proof]]: Compare the early count range to a Gaussian range for fixed
sets. For growing sets, tilt the letters after resampling
offsets at block boundaries. Reduce the remaining paths to
a bounded number before using the pair law.

[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/_index|evidence/]]: Count adjacent pairs through dates 47 and 126, compare meeting
times for triples, and test the parity estimates and sampling
law for blocks.

[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|pair_estimates]]: Control the signs of parity agreement on blocks of two
translates, and bound the chance of a specified block
for a random translate. Count adjacent mergers at 47
steps and restricted mergers at 126 steps.

***

**For triples and larger sparse families, a random set of shifts
nearly minimizes the chance of agreement in site and odd count
at every deadline, up to a small additive error.**

## Statement

Use the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$ on positive
integers. Write $J_m(x)$ for the number of odd sites among the
first $m$ departures, and $Z_m(x)=(T^m x,J_m(x))$. For integers
$r,m\ge1$ and $2\le k\le 2^r$, choose any $k$ distinct integers
$h$ in $[0,2^r)$ before drawing $x$. Call their set $A$. Put
$$
 P_m(A)=\Pr_{x\bmod 2^m}
  \{Z_m(x+h)\text{ is constant over }h\in A\}.
$$
Use a uniform residue and any positive lift of $x$. Adding
$2^m$ preserves the counts and adds $3^{J_m(x+h)}$ to each
corresponding site, so the event is well defined. Once the
paths agree in both entries, they continue to agree. Put
$$
 \gamma=1-\tfrac12\log_2 3,\quad q=r/\gamma,\quad
 H=\sqrt{q\ln k}.
$$
At all sizes $1-P_m(A)\ll H/\sqrt m$ with an absolute constant.

Let $r\to\infty$ in either of the two regimes below.
Write $\operatorname{erfc}(u)=2\int_u^\infty e^{-v^2}\,dv/\sqrt\pi$.

**Fixed $k$.** Let $G$ be the maximum minus the minimum of
$k$ independent standard normals. Use $F(m)=0$ for $m\le q$ and
otherwise put
$$
 F(m)=\mathbb E\operatorname{erfc}
       \left(\frac{G}{2\sqrt{m/q-1}}\right).
$$
The tail coefficient is $D=(\mathbb E G)\sqrt{q/\pi}$.
For triples, $D=3\sqrt q/\pi$. Indeed the range of three
real numbers is half the sum of their three absolute pair
differences, each of mean $2/\sqrt\pi$ for independent
standard normals. The result includes pairs, for which
$$
 F(m)=1-\frac2\pi\arcsin\sqrt{\min(1,q/m)},\qquad
 D=\frac2\pi\sqrt q.
$$

**Growing $k$ with $\ln k=o(r)$.** Use
$$
 F(m)=\operatorname{erfc}\left(\sqrt{2/m}\,H\right),
 \qquad D=2\sqrt{2/\pi}\,H .
$$

**Minimum and sampling.** In both regimes,
$$
 \sup_{m\ge1}\left|\min_A P_m(A)-F(m)\right|\to0.
$$
Along every sequence of dates with $m/H^2\to\infty$,
$$
 1-\min_A P_m(A)\sim D/\sqrt m .
$$
Replace the minimum by $P_m(A)$ for a uniform random $A$,
optionally conditioned on $0\in A$. Both convergences hold in
probability over $A$. For fixed $k$ and each fixed $\delta>0$,
the chance of an error exceeding $\delta$ is $O(e^{-cr})$ for
some $c=c(k,\delta)>0$. Here the error is the supremum in the
first limit, or the deviation of the failure ratio from one
along the stated sequence in the second.

**Different dates.** Take any interval $I$ of $X$ consecutive
positive integers and $1\le m\le\lfloor\log_2 X\rfloor$.
Write $Q_{I,m}(A)$ for the fraction of $x\in I$ admitting a
single site $y$ and integers $0\le t_h\le m$ with
$T^{t_h}(x+h)=y$ for every $h\in A$. Write $C_{I,m}(A)$ for
the fraction in the interval satisfying the test in $P_m(A)$.
For all $r,k$ as above and some absolute $c_0>0$,
$$
 0\le Q_{I,m}(A)-C_{I,m}(A)\ll k X^{-c_0}.
$$
As $X,r\to\infty$, the same minimum and sampling conclusions
hold with $Q_{I,m}$ in place of $P_m$, uniformly in the location
of $I$. Restrict the supremum and the late sequences to the
displayed range of deadlines. There is no restriction on the
relative sizes of $X$ and $2^r$.

**Adjacent starts.** Take $A=\{0,1\}$ and call first agreement
of both entries a merger. Of the $2^{47}$ residues of $x$,
exactly $65211163757147$ merge by date 47, including
$221031241437$ first merging at that date.

As in the pair estimates, use $X,Y$ now for the two sites.
At each date let $g$ be the absolute difference in counts,
with $Y$ the site of higher count and ties broken arbitrarily.
Require $g\le9$ and $|Y-3^g X|\le16\cdot3^g$
at every date through merger. Exactly
$43102153277468366528971476013092262898$ of the $2^{126}$
residues merge by date 126 under this restriction. Thus
$P_{126}(\{0,1\})>25333/50000$ without the restriction.

## What it says

Already for triples, pairwise agreement probabilities alone
do not determine full agreement in a random partition. Compare
joining one uniformly chosen pair with joining all three with
probability $1/3$ and leaving all separate otherwise. Each pair
agrees with probability $1/3$ in both examples. The chance of
full agreement is zero in the first example and $1/3$ in the
second.

The proof measures the range of the odd counts just after $q$.
At fixed cardinality the transition occurs on scale $q$.
For growing sparse sets it occurs on the longer scale $q\ln k$.
The relative estimate retains the leading term of the failure
probability even when both success profiles tend to one.

Every prescribed set of diameter less than $2^r$ also has
failure probability $O(H/\sqrt{\log_2 X})$ for agreement in
both site and count through $\lfloor\log_2 X\rfloor$ in any
such interval, provided all starts are positive. Translate the
least shift to zero. Each residue then has mass at most twice
its uniform mass. In particular consecutive blocks of $k$
starts cost $O(\ln k/\sqrt{\log_2 X})$.

## What it does not give

The two exact profiles do not cover the full block $k=2^r$.
Even for pairs the largest failure probability need not give
the order at a specified shift. For the set $\{0,1\}$,
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure by $O(1/\sqrt m)$ while $D$ tends to infinity.
The count at date 126 leaves open how many paths merge by
that date after exiting the indicated region. Failure by any
finite deadline allows a later meeting. Agreement alone gives
no test of reaching one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667(c)]]
gives the arcsine law for a density-one set of shifts using the
individual shift size in the time scale. Here the window size
sets the scale. An independent analysis of the affine
coalescence metric also treats the two-start extremum and the
frequency of exceptional shifts. The use of pairs here is to
bound agreement of an entire family chosen before the start.
For fixed $k$ the exceptional fraction at each fixed tolerance
decays exponentially in $r$.
[[theory/models_computation/tao_power_rate/L14676_partition_law_of_a_finite_family_on_fair_digits/_index|L14676]]
treats specified partitions with at least three surviving
classes for a fixed family of affine maps.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
counts surviving classes in complete windows. The family
estimate in `paper/parts/p02_two_starts/short_intervals.tex`
already controls their number by ordering adjacent pairs.

The theorem `short_intervals_law` in the same file also
implies the growing-set profile for random sets. To see the
overlap, take its octave index and observation date both
equal to $m$, its window exponent $r$, and block exponent one.
For $m/(q\ln k)\to z\in(0,\infty)$ in the growing regime
we have $\sqrt m=o(r)$ and $r=o(m)$. On this complete period
of anchors let $d$ be the fraction of the entire window that
fails to agree with shift zero. That theorem gives
$-(r/m)\ln d\Rightarrow\gamma Z^2/4$ for a standard normal $Z$.
Given the anchor, zero and $k-1$ independent shifts agree
with probability $(1-d)^{k-1}$. Outside any fixed margin in
the scaled logarithm around $(r/m)\ln k\to\gamma/z$, this
probability differs by $o(1)$ from the indicator of exceeding
that threshold. The limiting law has no atom there. Hence the
success indicator differs from the anchor indicator by $o(1)$
in mean absolute error. Averaging over anchors gives convergence
in probability over sets to
$\Pr(Z^2>4/z)=\operatorname{erfc}(\sqrt{2/z})$.
Requiring distinct shifts costs $o(1)$. For $k$ independent
draws, imposing agreement with zero as well costs at most
$\mathbb E d=o(1)$, by testing the first draw.

The optimization here requires a lower bound for every
prescribed set. The proof derives the growing case directly by
resampling at fixed block counts. It gives a relative estimate
at late dates and also treats common sites at different dates.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, and library Markdown for prescribed
translates or shifts, sparse families, extremal mergers, ranges
of independent normals, coalescence deadlines, arcsine laws,
and the cumulative counts at 47 and 126. It included the pair
and window comparisons above. No separate literature search
was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The fair-bit results,
the interval minimum, and the interval sampling result for
$r\le(1-\epsilon)\log_2 X$ with $0<\epsilon<1$ fixed come
from a supplied working text. An accompanying anonymous reader
discussed both size regimes, the change of measure, the relative
tail, and the comparison of deadlines. The writer and reader
have no confirmed model attribution here. Independence of that
reader from the writer and card author is unestablished.

One separate Astra reader derived the pair comparison and block
estimates. Another checked the smoothing argument, family
reduction, and late tail, taking the early range for growing
families as input. A third checked both size regimes including
the resampling proof, identified the overlap with the interval
law, and derived the comparison for arbitrary shifts from the
length of the interval allowed by unequal slopes. The card
author derived the two range estimates and both deadline laws
using a common cut, checked the unequal-slope bound, and used
a sampled pair for large spans. The third reader also checked
these steps.

A second working text supplied the centered intercept argument,
the count of possible words, and the finite totals. Its
accompanying anonymous reader reported a finite replay.
The models of that writer and reader are unconfirmed, and
their independence from one another and the card author is
unestablished. Two Astra readers separate from the card
author examined the pair argument. One derived a comparison by
moves and time at zero. The other checked the parity estimates
and finite recursions. Neither replayed the deep counts.
The card author derived the block estimates and the finite
recurrence. The evidence uses a separate implementation for
the numerical claims. No independent verification record or
formal proof is filed.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives the upper bound and error-function limit for an affine
pair after a prefix.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the relative pair tail and the bound on the remaining
mean increase in its proof, used only on fair bits.
The proof uses neither the integer label law of L14401 nor the
Subspace Theorem. It derives the correlation and prescribed-word
bounds in the
[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|pair estimates, §§2, 3, and 4]].

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_proof|proof of the range and deadline laws]].
Check which information is retained across block boundaries
and when the next anchor bit is exposed. In the relative tail,
check the contribution of all adjacent pairs after reducing
the family. Section 7 of the main proof compares meeting dates.
Section 5 of the
[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|pair estimates]]
derives the recurrence for adjacent starts.

The [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/_index|finite checks]]
compare meeting tests for small sets and check the conditional
sampling identities. Use the full run for the two adjacent
counts. The computations do not certify the limiting laws.
Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/main.py
```

## Roadmap

The two sparse regimes are covered. To identify a profile for
a complete window by this method, one would need to control
the extreme counts when $\ln k$ is comparable to $r$ and
account for shifts that have yet to contract at the cut.
For the distinction between agreement on fair bits and actual
invariant labels see
[[research/basin_section_rigidity/kernel_geometry|the comparison of coalescence distance with disagreement of sections]].
