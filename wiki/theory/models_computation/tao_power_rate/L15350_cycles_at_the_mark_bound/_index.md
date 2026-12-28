---
name: theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound
desc: |
  Equality in the mark count forces a tiling by 12 and
  412. Every such positive cycle has minimum above 2^345
  and least odd period above 2^319. A bound on equal sums
  of four residues controls small winners with low total
  slack and gives exponent 0.073074.
tags: []
sources: []
id: L15350
statement: |
  For the positive odd return Sx=(3x+1)/2^g(x) with
  g(x)=v_2(3x+1), write m,r,s for the least odd site,
  least period and sum of gaps over one period on a cycle.
  Let M count the marked levels of L15335. Equality
  5M=2s-3r in a component missing one forces the cyclic
  gap word to be tiled by 12 and 412. For every positive
  cycle admitting this tiling one has m>2^345 and
  r>=R_0>2^319. The sum of s-r log_2(3) over all these
  cycles counted once is below 3*2^(-317). Regroup as
  P=12 and R=124. The long-letter indicator cannot be
  cyclically balanced.
  At a pair start x=48w-5 use the partial positive integer
  map U with P(w)=9w/8 or R(w)=(27w+11)/128 where integral.
  Write A_j=U^j(A_0) for the sites with infinite forward
  path and j available steps of past. On A_0 one has
  w>2^275 and on A_134 one has 48w-5>2^345. For a tiled
  cycle with 11 not dividing w one has r>2^322.
  Use sigma=0.073074 and the finite-place rational Subspace
  Theorem. For some integer K>0 and delta>0, among permanent
  winners through 2^n in components missing one only
  O(2^(sigma n)) have total slack at most delta n on the
  next Kn steps, with D_j=3+5e_j-2 ell_j-d_(j+1)+d_j
  as specified below. Also only O(2^(sigma n)) pair starts
  48w-5 through 2^n admit Kn steps of U. Through Y there
  are O(Y^sigma) odd sites on all tiled cycles and
  O(Y^sigma+B+I log(2Y)) distinct permanent winners on
  complete circles and I finite segments with total slack B.
  On complete circles B is the sum of 5M-2s+3r.
  The two window counts and the count of odd sites on
  tiled cycles are O(2^(sigma n)) in every translated sample
  |x-b-Qi|<=2^(xi n), i=1,...,2^n. Here b is real, Q>=1 is
  rational with fixed finite prime support, numerator at most
  2^(B_0 n), and Q integral or v_2(Q)<=C_0. For fixed B_0>0
  and C_0>=0 take suitable xi,delta>0 and K as below.
  R_0 = 1717645647828702053555309570998754557261278808813935203370169040719867979213655119806750131533083.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: [L13886, L15335]
created: 2026-12-26T07:17:36Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/_proof|_proof]]: Read the zero costs between permanent winners and
intersect the two possible continuations with the
ternary past at a minimum. An adjacent exchange
excludes balanced schedules at every period.

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/counts|counts]]: Extract a common gain profile from paths with few
costly steps. A logarithmic window bound suffices for
a linear penalty in the total cost.

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/energy|energy]]: Use 511 states to bound equal sums of four residues
in the pair coordinates. The bound transfers through
fixed intervening words to the original odd sites.

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence/_index|evidence/]]: Check the two minimum searches, three bounds on total
logarithmic correction, four determinant comparisons
and the 511 inequalities for equal sums of residues.

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/period|period]]: Sum reciprocal bounds across all paths with the
two pair maps. A determinant calculation and the
order modulo eleven give the period bounds.

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/projection|projection]]: Use the rational Subspace Theorem to constrain seven
out of eight observations. Two weighted graph bounds
give the exponent for the number of starts.

[[theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/samples|samples]]: Count low-cost winners and tiled sites in arbitrarily
translated samples with rational step. Include a coordinate
for the sample index and use two bases on each subspace.

***

**Equality in the mark bound forces a tiling by two gap
words. Every positive cycle with that tiling would have
least odd site above $2^{345}$ and more than $2^{319}$
odd sites. A count of small sites also holds with a cost
for departures from equality.**

## Statement

For positive odd integers let $g(x)=v_2(3x+1)$ and
$Sx=(3x+1)/2^{g(x)}$. Write $m,r,s$ for the least odd site,
least period under $S$ and sum of the $r$ gaps in a cycle.
Put $\theta=\log_2 3$.

### Marked levels

Use the permanent winners and marks of [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]] in components
missing one. At each level, defined by meeting at equal odd
depth, the permanent winner is the unique unit minimizing
$x/2^{H_i(x)}$ at its own target $S^ix$ for every $i$, where
$H_i$ sums its first $i$ gaps. A unit is coprime to six.
Consecutive winners have a shortcut label increment $\ell_j$,
the difference of their durations to a common later terminal
at consecutive odd depths, longer depth first. It is the
actual gap for a direct step to the next winner and negative
for a switch. Mark $j$ if the incoming step is direct with
even gap and the outgoing one is direct with gap at least two.
Write $e_j$ for its indicator. Set $d_j$ to zero, one or five
according as the arrival is direct even, direct odd or a switch.
Then
$$
  D_j=3+5e_j-2\ell_j-d_{j+1}+d_j\ge0.
$$
In a cyclic component let $M$ count marks in one least period.
The sum of the $D_j$ is $5M-2s+3r$. At equality,
$$
     5M=2s-3r\quad\Longrightarrow\quad
     \text{the cyclic gap word is tiled by }12,412.
$$
Each digit denotes one gap.

### All cycles with the tiling

For **every** positive cycle admitting this tiling, with no
requirement on its winners,
$$
     m>2^{345},\qquad r\ge R_0>2^{319},\qquad
     \sum_C (s_C-r_C\theta)<3\cdot 2^{-317}.
$$
The sum is over all such cycles counted once. In particular
a component missing one with $r<R_0$ has $5M\ge2s-3r+1$.

Move each four to the preceding pair and denote the resulting
blocks by $P=12$, $R=124$. The schedule of these letters
cannot be cyclically balanced. Some two cyclic intervals
of the same length have counts of $R$ differing by at least
two.

At a pair start $x=48w-5$, the positive integer coordinate
$w$ follows the partial map $U$ given by
$$
 P(w)=9w/8\quad(w\equiv0\bmod8),\qquad
 R(w)=(27w+11)/128\quad(w\equiv47\bmod128).
$$
If $11\nmid w$ at one pair start, then $r>2^{322}$.

### Paths with no assumed closure

Write $A_0$ for the positive integers with all forward iterates
under $U$ defined, and $A_j=U^j(A_0)$. For any such set or
subset $A$ put
$$
 \mathcal E(A)=\sum_{\substack{w\in A\\w\equiv47\bmod128}}
                       \log_2(1+11/(27w)).
$$
Each departure is counted once. The following bounds hold.

| $A$ | Every $w\in A$ satisfies | Upper bound for $\mathcal E(A)$ |
|:---|:---|:---|
| $A_0$ | $w>2^{275}$ | $<2^{-253}$ |
| $A_{134}$ | $48w-5>2^{345}$ | $<3\cdot2^{-317}$ |
| $A_{134}\cap11\mathbb Z$ | $48(w/11)-5>2^{345}$ | $<2^{-318}$ |

On a nonempty segment of whole pairs let $r,s$ now count odd
steps and gap sum on the segment. The change of $w$ has the
sign of $r\theta-s$ if it starts in $A_0$ with $r\le2^{255}$
or in $A_{134}$ with $r<R_1$. The integers above are

```text
R_0 = 1717645647828702053555309570998754557261278808813935203370169040719867979213655119806750131533083
R_1 = 482983273179498927982681703031076909865589417233966417187918928369506088653784606039941226744158
```

### Scarcity at and near equality

Put $\sigma=0.073074$. There are an integer $K>0$ and a real
$\delta>0$ such that for every integer $n\ge1$ each of the
following counts is $O(2^{\sigma n})$.

- Distinct permanent winners through $2^n$ in components
  missing one whose next $Kn$ level steps have total $D_j$
  at most $\delta n$.
- Positive integer pair starts $48w-5\le2^n$ admitting the
  next $Kn$ steps of $U$.

For $Y\ge2$ there are $O(Y^\sigma)$ odd sites through $Y$
on all tiled cycles together. In any collection of complete
distinct level circles and $I$ finite segments disjoint from
one another and from those circles, all in
components missing one, the number of distinct permanent
winners through $Y$ is
$$
                  O(Y^\sigma+B+I\log(2Y)),
$$
where $B$ is the sum of the $D_j$ on the specified departures.
A complete circle costs no endpoint term. One can include
whole two-sided level sequences of finite total cost as well.

In particular, along any sequence of finite collections of
distinct cyclic components missing one with total period
$R\to\infty$ and $B=o(R)$, all but $o(R)$ winners exceed
$R^b$ for each fixed $0<b<1/\sigma$. This includes all but
a vanishing fraction of the marked middles.

### Translated samples

The two window bounds also hold in every interval of $2^n$
consecutive integers, uniformly in its location. More generally
fix $B_0>0$, $C_0\ge0$ and a finite set of primes. Take a
rational $Q\ge1$ whose reduced numerator and denominator use
only these primes, with numerator at most $2^{B_0 n}$. Require
$Q$ integral or $v_2(Q)\le C_0$. For any real $b$ take all
positive integers $x$ with

$$
  |x-b-Qi|\le 2^{\xi n}
        \quad\text{for some integer }1\le i\le2^n.
$$
For some fixed $\xi,\delta>0$ and $K$ as above, this
sample contains $O(2^{\sigma n})$ winners satisfying the
window condition. The same bound holds for pair starts
admitting the stated continuation, and for all odd sites
on tiled cycles. The constants may depend on the fixed
parameters. Only $x$ in the sample is counted. Its later
trajectory may leave the sample.

## What it says

The slack is a nonnegative integer at each step. When it
vanishes around a circle, the winners are the cycle itself.
Then only two affine maps are needed. A minimum must fit
both the possible continuations and the possible predecessors.
Summing over all continuations controls the total deviation
from the multiplicative slopes. This gives the period bounds.

With small total slack, a long interval can break into many
pieces of the two-letter language. A bound on equal sums
of four residues survives these breaks. Eight observations
of the path then bound the number of possible starts.

## Scope

The counting constants are ineffective. The finite minimum
and period bounds do not need them. A single exceptional path
is compatible with the counts. The tiling has not been excluded
at unbounded period, nor has the total slack been shown small
on general cycles. The implication from equality to the tiling
is one way.

## Standing

Proved at tier 0. No independent verification is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]] supplies the winners, level
comparison and fourth-return exclusion. The estimates for
the two maps with the tiling already given use none of these
facts. The counting proof adapts the signed separation argument
of [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]], using the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]] at infinity, two and three.
For the translated samples include the fixed primes of $Q$.
The proof repeats the needed separation argument and does
not require the numerical vector inequalities of [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]].
All other arithmetic estimates here are elementary.

## How to verify

Read the [mark and minimum proof](_proof.md), the
[sum and period calculation](period.md), then the
[counting proof](counts.md), its [energy bound](energy.md)
and its [projection argument](projection.md). The
[translated estimate](samples.md) uses a further coordinate.
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15350_cycles_at_the_mark_bound/evidence/main.py
```

The [evidence page](evidence/_index.md) distinguishes the
finite calculations from the arguments at arbitrary length.

## Roadmap

No mathematical obligation remains for the stated bounds.
