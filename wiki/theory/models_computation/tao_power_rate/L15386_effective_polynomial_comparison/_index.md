---
name: theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison
desc: |
  For one integer polynomial, give a computable cutoff for loss of
  the sampling distinction across the transition. The comparison
  retains the late site and count, the parameter cell and both
  clocks at first entrance below a growing bound.
tags: []
sources: []
id: L15386
statement: |
  Let T(2x)=x, T(2x+1)=3x+2 on positive integers and let J_t
  count odd departures before t. Fix P in Z[x] of degree d>=2
  with positive leading coefficient, 0<a<b, eta>0, 0<tau<1.
  Take X=P(n), Y=floor(P(u)) with n,u uniform on the integers
  and reals respectively in (aW,bW]. Put K=log_2 W and
  gamma=1-(log_2 3)/2. As W tends to infinity, uniformly in
  integer dates 0<=t<=((d-1)/gamma-eta)K, the endpoint laws
  have total variation distance >=1-O(W^(-kappa)) for some
  kappa>0. For fixed C>0 any set of at most CW endpoints
  has probability O_C(W^(-kappa)) under T^t Y in this range.
  Uniformly in integers t>=((d-1)/gamma+eta)K and common
  observation rules, joint record laws differ by o(1) in
  total variation. Keep the parameter cell in any partition
  into <=W^tau intervals, site and J_t at t, first entrance
  date (including zero), site and odd count upon reaching
  [1,H] or a permanent miss, and any label f of the start
  with f(Tx)=f(x) for x>H, for any 1<=H<=W^tau. For computable
  fixed data the early exponent and constants are effective,
  and given any rational tolerance >0 one can compute a
  cutoff valid for all larger real W in both comparisons.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L1000
  - L13744
  - L13861
  - L15363
created: 2026-12-26T09:56:41Z
updated: 2026-12-26T09:56:41Z
---

# theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_proof|_proof]]: Separate early endpoint laws by counting possible inputs. After
the transition, use selected observations, fair pair estimates
and finite grids to compare late and first entrance records.

[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/_index|evidence/]]: Check translations of cell maps, a projection onto two separated
blocks, signed frequency truncation and a geometric error budget.

[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/projections|projections]]: Control terms of an orthogonal expansion meeting many separated
blocks by resampling each block before a shared gap. Keep enough
terms to compare interval tests using only selected frequencies.

[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/scales|scales]]: Bound how many widely separated scales admit a small product
of local forms without a short integral relation. A tiny frequency
on selected cells would violate this bound at one sample size.

***

**At the transition for a polynomial sample one can compute
how large the parameter must be for a prescribed comparison
error, on either side of any fixed proportional margin.**

## Statement

On positive integers put $T(2x)=x$, $T(2x+1)=3x+2$.
Let $J_t(z)$ count odd departures in the first $t$ steps
from $z$. Fix $P\in\mathbb Z[x]$ of degree $d\ge2$ with
positive leading coefficient, $0<a<b$, $\eta>0$ and
$0<\tau<1$. Take a uniform integer $n$ and a uniform real
$u$ in $(aW,bW]$. Write
$$
 X=P(n),\qquad Y=\lfloor P(u)\rfloor,\qquad
 K=\log_2 W,\qquad \gamma=1-\tfrac12\log_2 3 .
$$
Both starts are positive for large $W$. Use total variation
in the convention of the supremum over events.

**Before the transition.** Uniformly at integer dates
$0\le t\le((d-1)/\gamma-\eta)K$ we have
$$
 d_{\rm TV}(T^tX,T^tY)\ge1-O(W^{-\kappa})
$$
for some $\kappa>0$. In fact for each fixed $C>0$ the
probability that $T^tY$ belongs to any specified set of at
most $CW$ sites is $O_C(W^{-\kappa})$.

**After the transition.** Uniformly at integer dates
$t\ge((d-1)/\gamma+\eta)K$ the following joint records
for the two samples have total variation distance $o(1)$.
Use common observation rules, with $z=X$ or $Y$.

* Keep the cell of the sampled argument $n$ or $u$ in
  any partition of $(aW,bW]$ into at most $W^\tau$
  intervals.
* Keep $(T^t z,J_t(z))$.
* For any $1\le H\le W^\tau$, at first entrance
  $r=\min\{i\ge0:T^i z\le H\}$ keep $(r,T^r z,J_r(z))$.
  Keep a separate symbol if the orbit never enters.
* Keep any label $f(z)$ with $f(Tx)=f(x)$ for all
  positive integers $x>H$.

The partition, $H$, label and date may depend on $W$ and
are fixed before sampling. The estimate is uniform over
these choices. In particular, for
$|f|\le1$ the difference of the means on $X$ and $Y$
is $o(1)$ with this same uniformity.

**Effectivity.** For computable fixed real parameters given by
rational enclosures to arbitrary precision, the early exponent
and implied bounds can be computed. Given any positive rational
tolerance one can compute an integer $W_0$ such that both
total variation conclusions hold to that tolerance and the
mean error is below it, simultaneously for every real $W\ge W_0$.
The observations themselves need no computability hypothesis.

## What it says

The late pair gives the entire continuation with odd counts.
Keeping the entrance record also distinguishes a first hit
before the chosen date from one after it. By following the
orbit from the first entrance one can instead stop on any
specified subset of $[1,H]$. These are deterministic
operations on the record.

## What it does not give

The cutoff construction grows very rapidly. It gives no
rate for an arbitrary assumed ordinary density, no relative
error on rare events, and no profile within the margins.
It does not evaluate the probability of a permanent miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index|L13861]]
locates the transition and transfers means invariant above
a moving floor. Keeping both clocks and testing bins are
direct extensions of its final comparison. Its frequency
separation uses the finite-place rational Subspace Theorem
with an ineffective threshold. The chapter
`paper/parts/p02_two_starts/polynomial_samples.tex`
also uses that input for simultaneous polynomial samples.

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_proof|L14125, Section 5]]
already uses a list of affine floors with offsets to bound
concentration on arbitrary supports. We use an exponential
error bound at each block to get a power saving.

Here we count exceptional scales and project the tests onto
sets of times where a single failure forces many such
scales at once. This gives a computable modulus for the
late comparison of one polynomial. Direct counting gives
the early power saving.

**The search behind "new".** On 2026-12-26 the local search
covered the ledger for polynomial samples, starts and values,
the theory and research pages for references to L13861 and
effective polynomial comparison or forgetting, and the
polynomial sampling chapter for its frequency input. This
is a comparison with the repository, with no literature
priority claim.

## Standing

Proved at tier 0, recorded by Plasma AI. The card author
derived the finite scale count, truncation and joint
resampling argument in a working text extending L13861.
An Astra reader reconstructed the projection and transfer
arguments and supplied the translation identity and early
power bound. A separate Astra reader checked the finite
scale constants, truncation, resampling and order of choices
in that text. The card author derived the joint entrance
and partition comparison here. The earlier anonymous report
on the supplied separation argument concerned the input
to L15363. Its independence is unestablished. No independent
verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/L15363_two_confined_power_counts/_index|L15363]]
supplies the finite constructions in its box proof,
including the mixed derivative determinant and integral
factor estimate. Its asymptotic threshold is unused.
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_index|L13861]]
supplies the elementary differencing and smoothing argument
of proof Section 3 with the frequency bounds proved here.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
gives the fair pair bounds with effective constants from
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]].
These inputs are used at tier 0.

## How to verify

Read the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/_proof|comparison proof]],
the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/scales|finite scale argument]]
and the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/projections|projection estimate]].
Check that the final grid precedes the last gap choice
and the subdivision precedes the frequency cutoff.
For the
[[theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/_index|finite examples]]
allow five seconds from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15386_effective_polynomial_comparison/evidence/main.py
~~~

The examples do not compute the comparison cutoff.

## Roadmap

To deduce convergence one still needs an estimate forcing
the mass of a miss to vanish. The comparison allows the
same positive mass in both experiments. An effective
comparison in a smaller time window is also open here.
