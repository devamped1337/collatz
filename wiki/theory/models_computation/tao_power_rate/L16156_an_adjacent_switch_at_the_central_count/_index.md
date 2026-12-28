---
name: theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count
desc: |
  A single product at consecutive odd counts in the arrival
  window detects exceptions. Its logarithmically weighted
  mean separates pairs with one early arrival from pairs
  with two. The shift-one result uses no Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L16156
statement: |
  Use binary logs and T(2u)=u,T(2u+1)=3u+2 on positives.
  Let R(y)=3y+2^v_2(y), L_i(y)=floor(log R^i(y)),
  b_i(y)=2+L_i(y)-L_(i+1)(y), V_i=b_i(x)-b_i(x+k).
  Use C_k, the cycle mean M, the escape measure mu of mass e,
  c=2-log 3 and N=floor(2 log X/c) of L16155. Take k=1, or
  assume the rational Subspace Theorem at infinity, two, and
  three and take k>=1 with log k=o(N/log N). On integers
  X<=x<2X write Pr for uniform probability and Pr_log for
  probability proportional to 1/x. At integer j>=0 with
  xi=c(j-N/2)/sqrt(N) bounded, put S=sqrt(pi) phi(xi),
  A=Phi(sqrt(2) xi)-S Phi(xi) for the standard normal density
  and distribution function. Then
  sqrt(N) Pr_log(V_j V_(j+1)=-1)/C_k
  = S (2c M+integral u dmu(u))
  + 2A (M^2+2ceM+integral abs(u-v) dmu(u)dmu(v)/2) + o(1).
  The error is uniform for xi in compact sets along the
  permitted shifts. The leading term vanishes for every xi
  if all starts visit one, and has a positive minimum on each
  nonempty compact set otherwise. Hence universal visitation
  is equivalent to liminf sqrt(N) Pr(V_j V_(j+1)=-1)/C_k=0
  along any such choice, in particular k=1 and j=floor(N/2).
  [map: shortcut T and lift R]
status: proved
tier: 0
depends_on: [L15410, L15412, L16115, L16155]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/_proof|_proof]]: Condition on permanent disagreement, integrate the normal
count law across the reading date, and compare the adjacent
bits at a common uniform angle.

[[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence/_index|evidence/]]: Check the two opposite-sign probabilities by complete
angular sums. Count adjacent switches on integer octaves
from the three consecutive lengths.

***

**At the center of the arrival window, one pair of adjacent
odd counts gives a test for universal visitation.**

## Statement

Use binary logarithms and $T(2u)=u$, $T(2u+1)=3u+2$ on
the positive integers. Put
$$
 \begin{gathered}
 R(y)=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log R^i(y)\rfloor,
 \quad b_i(y)=2+L_i(y)-L_{i+1}(y),\\
 V_i=b_i(x)-b_i(x+k),\quad \theta=\log 3,\quad
 c=2-\theta,\quad N=\lfloor 2\log X/c\rfloor .
 \end{gathered}
$$
On integers $X\le x<2X$ write $\Pr$ for uniform probability
and $\Pr_{\log}$ for weights proportional to $1/x$. Take
$k=1$, or under the finite-place rational Subspace Theorem
at infinity, two, and three, any integer $k\ge1$ with
$\log k=o(N/\log N)$.

Use the data of
[[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_index|L16155]].
Here $C_k$ is $2/\sqrt\pi$ times the limiting fair mean
absolute odd-count gap at shift $k$, and $M$ is the sum
of the mean bits on cycles weighted by natural basin
density. The escape measure $\mu$ of mass $e$ is the
weak octave limit of the distribution on escaping starts
$y$ of $\lim_i\log(R^i(y)/(3^i y))$, without renormalizing.

Let $\phi,\Phi$ be the standard normal density and distribution
function. At a deterministic integer $j\ge0$ set
$$
 \xi=c(j-N/2)/\sqrt N,\qquad S=\sqrt\pi\,\phi(\xi),\qquad
 A=\Phi(\sqrt2\,\xi)-S\Phi(\xi).
$$
Uniformly for $\xi$ in compact sets along the permitted shifts,
$$
 \begin{aligned}
 \frac{\sqrt N}{C_k}\Pr_{\log}(V_j V_{j+1}=-1)
  ={}&S\left(2cM+\int u\,d\mu(u)\right)\\
    &+2A\left(M^2+2ceM+
       \frac12\iint |u-v|\,d\mu(u)\,d\mu(v)\right)+o(1).
 \end{aligned}                                                   \tag{1}
$$
The leading term vanishes throughout if every start visits
one. Otherwise it has a positive minimum on every nonempty
compact set of $\xi$. In particular along any such choices,
$$
 \text{all positive starts visit one}
 \quad\Longleftrightarrow\quad
 \liminf_{X\to\infty}\frac{\sqrt N}{C_k}\Pr(V_jV_{j+1}=-1)=0 .
$$

## What it says

Taking $k=1$ and $j=\lfloor N/2\rfloor$ requires only three
successive binary lengths per row. Here $S\to1/\sqrt2$
and $2A\to1-1/\sqrt2$. The term with $S$ comes from pairs
with only one arrival before the reading. It detects even
a single escaping component by the first moment of its
positive correction.

## What it does not give

The formula for the coefficient uses logarithmic weighting.
The uniform octave has the same vanishing test. The necessary
small probability is unknown. The extension to shifting starts
uses the narrower range in which the common count has a
centered limit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]]
studies a product at distance two at a moving date.
[[theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/_index|L16124]]
counts adjacent opposite signs over a whole interval.
Here the single adjacent reading has no contribution when
both rows are still high in the limiting model. A split
between the two arrival times produces the first term of (1).

**The search behind "new".** The comparison covers the ledger
on length increments, the single-product and fixed-lag
spectrum results, and the arrival and restart laws. No
outside priority is claimed.

## Standing

Proved, tier 0. The card author (GPT-6) read the working
calculation for a central adjacent product, rederived the
two phase integrals, and checked the window and shift
ranges against the stated arrival inputs. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** L16155 provides the definitions,
the preliminary restriction to permanent disagreement,
the escape approximation and support, and the cyclic bit
bounds. [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115]]
gives the joint unit-shift law and the component masses.
Only the general-shift extension uses
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410 for the split and labels]]
and [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412 for the centered counts and visits]],
with the same
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem assumption]]
at infinity, two, and three as in L16155. Its library
statement is checked at statement level.

## How to verify

In the [proof](_proof.md) inspect the independence of the
initial position, the order of the two bounded cutoffs, and
the coefficient for a split arrival. The
[[theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence/_index|finite checks]]
test the adjacent events and both integrals on exact grids.

## Roadmap

The equivalence leaves open whether the scaled probability
has zero lower limit.
