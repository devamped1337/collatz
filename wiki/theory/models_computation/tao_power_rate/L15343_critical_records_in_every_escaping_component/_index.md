---
name: theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component
desc: |
  Two finite tests compare paths of bounded odd count by
  multiplier or by ordinary starting value. Their permanent
  winners count escaping components in bands of ratio three
  halves. The record levels differ sublinearly on every interval.
tags: []
sources: []
id: L15343
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers.
  Let S denote the odd return on units prime to six, H_n its
  shortcut duration. Test v against all unit starts w with
  S^k w=S^n v, 0<=k<=n. One test maximizes 3^n/2^H_n(v)
  allowing ties, the other requires v<w except for (v,n).
  For positive integer X join units in [X,3X/2) whose paths
  meet by n returns at possibly different dates. Count connected
  classes containing a pass. Both counts decrease weakly in n.
  Let N(t) count escaping components with a unit <t. At infinite
  depth the value count is N(3X/2). The multiplier count is
  at most that. Put theta=log_2 3, a=H(1/theta) with binary
  entropy, F(Y)=Y^a/(1+log_2 Y)^(3/2). The deficit is
  O(F(X^(a/(1+a)))) and sums to O(F(Y)) over integers
  X in [Y,2Y]. In each escaping component label units by odd
  level j and shortcut time h, increasing by (1,v_2(3v+1)).
  Put K_j=max h. Permanent winners minimize the starting value
  or the completed height over all levels >=j, respectively
  for value and multiplier. The two sets of winning levels
  differ at O(F(n)) places on any n consecutive levels.
  Either has lower density zero iff limsup K_j/j=theta.
  If (theta j-K_j)-(111/20)log_2 j tends to +infinity,
  eventually the levels agree and every large integer band
  in that component contains a winner of both tests.
  The estimates also hold for a=.906311 using L15072.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15072, L15339]
created: 2026-12-26T02:28:05Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|_proof]]: A bound on inverse depth selects the minimum completed height
over a tail of levels. The successive minima have bounded ratios.
An elementary occupation estimate transfers them to integer bands.

[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/evidence/_index|evidence/]]: Check both finite tests, the separating pair at 101 and the
integer bounds in the elementary occupation estimate.

***

**One can count escaping components in an exact band by
comparing paths at finite depths and then taking a limit.**

## Statement

Use the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$ on positive
integers. A unit is a positive integer prime to six. Put
$g(u)=v_2(3u+1)$, $Su=(3u+1)/2^{g(u)}$ and
$H_n(u)=\sum_{i=0}^{n-1}g(S^iu)$. The multiplier is
$p_n(u)=3^n/2^{H_n(u)}$, with $p_0=1$. Write $m_k(y)$ for the
least duration of a path of exactly $k$ returns from a unit to
$y$. Earlier visits are allowed.

At integer depth $n\ge0$ compare a unit $v$ with all unit
starts $w$ such that $S^kw=S^nv$ for some $0\le k\le n$.
The two tests are as follows.

* **Value.** Require $w>v$ except for $(w,k)=(v,n)$.
* **Multiplier.** Require $p_k(w)\le p_n(v)$, allowing ties.
  Equivalently, with $y=S^nv$, require
  $$
   H_n(v)=m_n(y),\qquad
   2^{H_n(v)-m_{n-i}(y)}<3^i\quad(1\le i\le n).
  $$

These are finite tests. Each passing set decreases by inclusion
as $n$ increases. Call a unit passing one test at every depth a
**permanent winner** for that test. Such a unit escapes, meaning
its iterates tend to infinity.

### Counting components

Components are defined by meeting at possibly different dates.
Write $N(t)$ for the number of escaping components of $T$ with
a unit below $t$. For **integer** $X\ge1$ take all units in
$[X,3X/2)$. Join $u,v$ if $S^au=S^bv$ for $0\le a,b\le n$.
For each test count the connected classes containing a pass
at $n$. Both counts decrease weakly in $n$. Their respective
limits $D^v(X),D^p(X)$ satisfy
$$
 D^v(X)=N(3X/2),\qquad 0\le D^p(X)\le D^v(X).
$$
For $x\ge1$ put
$$
 \theta=\log_2 3,\qquad a=\mathcal H(1/\theta),\qquad
 \Phi(x)=\frac{x^a}{(1+\log_2 x)^{3/2}},
$$
where $\mathcal H(p)=-p\log_2 p-(1-p)\log_2(1-p)$. Then
$\Delta(X)=D^v(X)-D^p(X)$ satisfies
$$
 \sum_{X\in[Y,2Y]\cap\mathbb Z}\Delta(X)\ll\Phi(Y),\qquad
 \Delta(X)\ll\Phi(X^{a/(1+a)}),\qquad
 \sum_{X\ge1}X^{-a}\Delta(X)<\infty.
$$
In any one escaping component, for all sufficiently large
real $X$ there is a permanent multiplier winner in
$[X,3X/2+O(\Phi(X))]$. The constants are absolute.

The stated conclusions also hold with $a=.906311$,
using [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]] with its Subspace Theorem input and
the three integer checks in [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].

### The two sets of records

Fix an escaping component. Label its units by odd level $j$
and shortcut time $h$ relative to a reference, increasing by
$(1,g(u))$ under $u\mapsto Su$. Write
$$
 A(u)=\lim_{n\to\infty} S^nu/p_n(u),\qquad
 K_j=\max_{\text{level }j} h,\qquad
 \Lambda=\limsup_{j\to+\infty} K_j/j.
$$
Permanent winners at level $j$ minimize, over **all** levels
$s\ge j$, the ordinary start for the value test and the
completed height $A$ for the multiplier test. In particular a
multiplier winner is characterized by $h=K_j$ and
$$
 \theta j-K_j<\theta s-K_s\qquad(s>j).
$$

Call a level with a permanent winner a record for its test.
The symmetric difference $R$ of the record sets satisfies
$$
 \#(R\cap[l,l+n))\ll\Phi(n),\qquad
 \sup_{l\in\mathbb Z}\sum_{i\in R,\ i\ge l}(1+i-l)^{-a}<\infty
$$
uniformly in the component, $l\in\mathbb Z$ and $n\ge1$.
Either set of records has lower density zero towards $+\infty$
exactly when $\Lambda=\theta$. Write $A_j$ for the least
completed height on level $j$. If
$$
 A_j/j^{111/20}\longrightarrow\infty\qquad(j\to+\infty),
$$
in particular if $\Lambda<\theta$, the record sets agree
eventually. Each sufficiently large integer band in that
component then contains a permanent winner of both tests.

For either test, if a record
has preceding record at distance $d$, its winners pass at every
depth even with $0\le k\le n+M$ exactly for integers
$0\le M<d$. The first record allows any finite $M\ge0$.

## What it says

Taking $X$ to infinity after the depth in the value count gives
the total number of escaping components, possibly infinite.
In particular there is no escape if and only if for arbitrarily
large integers $X$ a finite depth leaves no value pass in
$[X,3X/2)$. Even a **single** empty band excludes escape for
all starts whose component has a unit below its upper endpoint.

The cap on the number of returns matters. The gaps $1,1,1,3$
take $79$ to $101$ in six shortcuts, a shortest way there
at depth four. Every nonempty prefix has multiplier above one.
The gaps $1,2,1$ take $59$ there in four shortcuts, giving
$27/16>81/64$. Thus $79$ fails at four.

The two tests need not agree at finite depth. The units
$93334428667$ and $93334428671$ reach $170486354603$ in 22
returns of total duration 34. Both win on multiplier, so the
larger passes that test while failing on value. The finite
check below enumerates the inverse paths needed for this pair.

## What it does not give

There is no bound here on the depth at which a band empties
in the absence of escape. A positive finite count need not
persist. The test removes every periodic component, including any
unknown one. Ruling out escape alone would still leave the
problem of nontrivial cycles.

## What was on file and what is new

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|unit envelope argument]]
already tests every shortcut prefix against donors of no
greater odd count. It relates escape to persistence among
bounded sources. Its multiplier comparison at odd cuts is
the same one used here. A winning start must be odd by the
first-step test. Any leading halvings of an alternative can
be stripped, increasing its multiplier. A loss at an earlier
shortcut prefix persists to the cut by concatenation.

[[theory/spine_potential/L1544_inverse_conductor_obstructions/_index|L1544]] and [[theory/spine_potential/L1554_all_length_capped_optimal_family/_index|L1554]] compare multipliers under
an odd-count cap. [[theory/g2_divergence/pole_excursions/L8402_equal_price_original_quota_ties/_index|L8402]] treats finite ties.
[[theory/g2_divergence/L4721_positive_potential_minimum/_index|L4721]] minimizes a completed height over an entire
escaping component. Its ancestor comparison allows arbitrary
lengths. [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|The level construction in L13828]] tracks
the source optimizing a different score at each exact depth.
[[theory/models_computation/tao_power_rate/L15101_direct_steps_of_minimizing_paths/_index|L15101]] bounds the growth of the labels and counts
direct transitions between phase minima.

[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411]] and [[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]] count components using
density thresholds. [[theory/models_computation/tao_power_rate/L14528_least_source_exit_corrections/_index|L14528]] uses disjoint forward rays
and [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]] and [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] bound sparse visits. Here the length cap
selects successive minima over *tails of levels*. The value
comparison counts all escaping components below a fixed unit
cutoff in one limit. The multiplier comparison has a summable
weighted deficit even across components. The proof counts
one height minimizer per level across all components and uses
a rotation estimate to control record disagreements on every
interval. For the elementary exponent we use binary entropy.
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (a1)]] counts nonnegative prefixes by a ballot bound
in three blocks. [[theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/_index|L15326 (c)]] counts starts staying above
themselves for odd offsets. Here the boundary moves
logarithmically and the induction uses injectivity at each
fixed iterate.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages and pending changes were searched
for common tails, inverse maxima, optimal segments, multipliers,
occupation, escape and level records. The pending comparison
with a lower floor on allowed starts leaves the number of
returns unrestricted. The comparison here concerns the corpus.
No claim of outside priority is made.

## Standing

Recorded at tier 0. The card's author derived the capped
multiplier characterization and the band count with slack.
Separate Astra readers proposed the exact value test, the record
density comparison, the occupation estimate and the bounds
on differences. The author combined these arguments, checked
the sums across components and worked out the pointwise
bound. Other Astra readers reviewed the proofs independently
of their writers and the card author. The finite checks concern
examples and arithmetic. No independent verification record
is filed.

**Dependency roles.** [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|L15339, Section 8]] supplies a
two-sided rotation bound for the uniform count and eventual
agreement. [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]] supplies a translated image
estimate only for the optional exponent. The label construction
and the elementary occupation estimate are proved here.
The first-run calculation adapts L4721 with the shorter path
checked against the unit restriction.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof|proof]] check that a competitor arrives from the
same or a later level, that the height error is uniform on all
those levels, and that a failed short band forces a large jump.
Check the first and last thirds of the walk in Section 2,
the selection of one unit per level in Section 4 and the
sum of local variations in Section 7.
The [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/evidence/_index|finite comparison]]
checks the inverse test against enumeration from the sources
and the value test by two orders of scanning the arrivals.

## Roadmap

Bounding the required depths along an unbounded sequence of
bands would rule out escape if the value test empties each
band by its bound. A second question is whether the multiplier
test can miss infinitely many of the exact bands in a component
with critical label growth.
