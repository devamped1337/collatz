---
name: theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions
desc: |
  One sequence of odd moduli separates the first-site
  laws for ordinary starts and for class zero at every
  fixed critical exponent. Classes with sufficiently
  small representatives share the separation.
tags: []
sources: []
id: L15803
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positives. At first entry
  into [1,Y] record just the site, allowing date zero and
  a separate absence symbol. Let P be the law from a
  uniform integer in (aX,bX], and P_{q,c} the law from a
  uniform integer there congruent to c modulo q.
  There is a sequence of odd q=q_N in [2^N,2^(N+1)) such
  that for every fixed 0<=a<b, delta>0, 0<A<=B<infinity
  and every nonnegative u(N)=o(N), uniformly for integral
  Y>=q^delta, AqY<=X<=BqY and integers |c|<=2^u(N),
   d_TV(P,P_{q,c}) -> 1.
  A set of o(Y) sites has class probability tending to one.
  In particular one sequence gives this for X=q^(1/beta),
  Y=floor(X^(1-beta)) and every fixed 0<beta<1. No fixed
  prime support is required or claimed. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15800, L13744, L13804, L14102]
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_proof|_proof]]: Select several lengths at which the site recovers a
binary word. Prove a positive variance on fair words.
Condition on the count for each possible entry before
transferring the resulting separating event.

[[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence/_index|evidence/]]: Check the variance identity, the two-block counts and
recovery of words from actual descending trajectories.

***

**One sequence of odd moduli makes the first site almost
perfectly distinguish a progression from ordinary starts at
every fixed critical exponent. The entry date is unnecessary.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Fix $0\le a_0<b_0$. Draw uniformly among the integers
in $(a_0X,b_0X]$. Let $P$ be the law of the first site
in $[1,Y]$ visited by the trajectory, allowing date zero
and using a separate symbol for no visit. Let $P_{q,c}$
use instead a uniform start among the same integers
congruent to $c$ modulo $q$.

For all sufficiently large integers $N$ there is an odd
integer $q_N$ in $[2^N,2^{N+1})$, independent of the
interval endpoints, with the following property. Set
$q=q_N$. For any fixed $\delta>0$ and $0<A\le B<\infty$,
uniformly in integer $Y\ge q^\delta$, $AqY\le X\le BqY$
and integers $c$ with $|c|\le2^{u(N)}$, for any prescribed
nonnegative $u(N)=o(N)$,
$$
                       d_{\rm TV}(P,P_{q,c})\to1.                 \tag{1}
$$
More precisely, there are sets of $o(Y)$ finite sites, chosen
independently of $c$, with $P$-mass tending to zero and
$P_{q,c}$-mass tending to one uniformly in these ranges.
In particular the same sequence works for
$X=q^{1/\beta}$, $Y=\lfloor X^{1-\beta}\rfloor$,
at every fixed $0<\beta<1$.

## What it says

For $a_0=0$, $b_0=1$ and $X=qY$, the class $0$ has
exactly $Y$ possible starts. There are only $Y$ finite
sites to report. Nevertheless a set of $o(Y)$ sites
captures a fraction tending to one of these starts.
It has ordinary first-entry probability tending to zero.
The proof gives the set by testing several binary words
computed directly from a site.

## What it does not give

The odd prime factors of the constructed moduli are
unrestricted. The proof leaves open whether the same
conclusion holds on the identity input for prescribed
powers of a fixed odd prime. The sample is one residue
class at a time. There is no assertion about most
classes or most moduli, or about the fate of any orbit
after entry.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] compares progressions of fixed odd prime
support strictly below the critical exponent and gives
examples above it. At equality [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]] gives a positive
lower bound for the site error on every class of the
indicated size and gives error tending to one on including
the time. That result also gives an example for an even
modulus with site error tending to one. Here the site
alone has this property at selected odd moduli. The
identity input is unchanged, and the same moduli work
for every fixed critical exponent.

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|L15370]] studies arrival profiles at a sparse multiplier
with a random intercept. Here the observation is the
first site in a growing interval. The class $0$ suffices.
The search covered progression comparisons, first sites,
strict arrivals and affine parity correlations in the
register and the corresponding proofs.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
covariance, simultaneous choice of rotations and count weighting
independently of the writers and the card author. The card
author derived the argument in full, including the revisions. No
step rests solely on a reading report.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]](b1) controls simultaneous
merger including the adjusted counts. [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]](1) controls
the correlation for two rows separated in exponent.
Section 2 of the proof of [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] bounds the number of
different affine expressions still present. [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]]
transfers small cardinality to small ordinary mass.

## How to verify

Read the [proof](_proof.md). Check the direction of
the count weighting, the loss from transferring a union
of failure events to the actual sample, and the two
different uses of a fair binary word. From the repository
root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the checks.

## Roadmap

No mathematical obligation remains for this statement.
The fixed-prime question above concerns a further restriction.
