---
name: theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths
desc: |
  A lower bound on the prescribed probabilities moves
  the sharp upper threshold for an entropy bound at one
  target. Near equality controls prediction from the
  distant future and the joint law at interior dates.
  The estimates allow exceptional positions.
tags: []
sources: []
id: L15431
statement: |
  Take T(2x)=x and T(2x+1)=3x+2 on positive integers.
  For any law on length-n forward parity words ending
  at one target let A be the maximum over suffixes of
  theta times the odd count minus the length, including
  zero, theta=log_2 3. Assume E A=o(n). Put r=1/theta,
  f(p)=H_2(p)-theta p in bits. Prescribe p_i in [a,b]
  with 0<a<=b<=1/2 and assume total absolute error o(n)
  in the individual bit marginals. Then entropy is at
  most sum_i f(p_i)+o(n) for all such laws exactly when
  (3b)^r (1-a)^(1-r)<=1. Failure occurs on uniform sets
  of strict arrivals of one count sum_i p_i between
  integers prime to six, with targets allowed to vary.
  In the allowed range, equality to o(n) implies that
  every fixed pattern has vanishing mean absolute error
  in conditional probability given the whole parity
  suffix after a growing gap, against the independent
  product means. After o(n) common deletions any fixed
  number of surviving positions has joint law uniformly
  within o(1) in total variation of the product.
  These conclusions also hold for constant p_i=p in
  [p_0,1/2], p_0>0, assuming only exact odd count np in
  place of marginal control. In this case near equality
  gives analogous conditional and joint limits for fixed
  residues and binary logarithmic phases, with the model
  specified below. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15430]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/_proof|_proof]]: An entropy inequality controls predictors using a distant
suffix. A mixture with a prescribed terminal path gives
counterexamples outside the stated range of marginals.

[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/evidence/_index|evidence/]]: Exact terminal paths for the sharpness construction
and checks on both local residue rules.

[[theory/models_computation/tao_power_rate/L15431_sharp_marginal_ranges_for_inverse_paths/interior|interior]]: The distant parity suffix also gives asymptotically no
prediction advantage on residues and logarithmic phases.
A finite matrix on the residues controls the dependence
on both initial coordinates.

***

**The sharp range of prescribed marginals depends on both
endpoints of the interval.**

## Statement

At each $n$ take one positive integer $y$ and any probability
law on starts $x$ with $T^n x=y$, where $T(2x)=x$ and
$T(2x+1)=3x+2$. Write $X_i=T^{i-1}x$, $e_i=X_i\bmod 2$
for $1\le i\le n$. Entropy is in bits and refers equally
to the law of starts or of parity words, since at a fixed
target they determine one another. Put
$$
 \theta=\log_2 3,\quad r=1/\theta,\quad
 f(p)=H_2(p)-\theta p,\quad
 A=\max_{0\le t\le n}
                  \left(\theta\sum_{i>n-t}e_i-t\right).
$$
Assume $\mathbb E A=o(n)$. This is automatic for
$\ln y=o(n)$ and also when $X_i>y$ throughout, since the
latter gives $A=0$.

### Entropy and prediction

Take $0<a\le b\le1/2$ and arbitrary $p_i\in[a,b]$.
Assume $\sum_i|\Pr(e_i=1)-p_i|=o(n)$. The bound
$$
                          H\le\sum_i f(p_i)+o(n)
$$
on entropy $H$ holds for all such laws and profiles if
and only if
$$
                          (3b)^r(1-a)^{1-r}\le1 .              \tag{1}
$$
In the allowed range equality to within $o(n)$ implies
the following.

* For any fixed parity pattern, let $g_i$ indicate its
  occurrence starting at $i$ whenever it fits, and $m_i$
  be the corresponding probability for independent bits of
  biases $p_i$. With $\mathcal F_j=\sigma(e_j,\ldots,e_n)$
  trivial beyond $n$,
  $$
    \lim_{d\to\infty}\limsup_{n\to\infty}\frac1n
      \sum_i\mathbb E
            \left|\mathbb E(g_i\mid\mathcal F_{i+d})-m_i\right|=0 .
                                                                  \tag{2}
  $$
* One may delete $o(n)$ positions so that for any fixed
  number of remaining positions the joint bit law is
  within $o(1)$ in total variation of the product law,
  uniformly over all choices. The same deletions work for
  every fixed number of positions.

When $\sum p_i$ is integral, equality can be attained to
$o(n)$ at every positive target prime to three, with exact
odd count and strict arrivals from starts prime to six,
meaning $X_i>2^{\sigma(n-i+1)}y$ at some fixed $\sigma>0$.
This follows from the construction in
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_proof|L15430, Section 6]] since $1/2$ lies below
the positive zero of $f$.

### Sharpness

When (1) fails there are profiles of integral sum $K$
and uniform laws on sets with exact count $K$ and the
required marginals to total error $o(n)$ for which entropy
exceeds $\sum f(p_i)$ by a positive multiple of $n$.
There are also such sets with entropy $\sum f(p_i)+o(n)$
on which the prediction and deletion conclusions fail.

Both examples allow starts and targets prime to six and
$X_i>2^{\sigma(n-i+1)}y$ for some fixed $\sigma>0$.
Targets may vary with $n$. If $3b(1-a)>1$ the same failures
are possible at $y=1$ with $A=0$, allowing repeated visits.
At any fixed $y$ prime to three with no logarithmic bound
on first visit times relative to the start, failure of
(1) suffices even for first visits, without requiring
strict heights.

### Exact counts and interior observations

Alternatively fix $p_0>0$ and take $p_i=p\in[p_0,1/2]$,
possibly varying with $n$. In place of the marginal
condition assume only that $\sum e_i=np$ almost surely.
The entropy bound and both conclusions at equality still
hold. This covers uniform sampling on the full count
rows and first-visit rows in
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] at targets prime to three with
$\ln y=o(n)$.

In this case, still assuming $\mathbb E A=o(n)$ and
$H\ge nf(p)-o(n)$, take any fixed positive integer
$M=2^a3^d Q$, $(Q,6)=1$. Observe
$$
                  (e_i,\ X_i\bmod M,\ \{\log_2 X_i\}).
$$
The braces denote the phase modulo one. Use the following
model, stationary on the integer time line.

* Start with independent bits $E_i$ of bias $p$. Modulo
  $2^a$ use the residue whose departure parities of length
  $a$ are $E_i,\ldots,E_{i+a-1}$. Modulo $3^d$ use
  $\sum_{j=1}^d3^{j-1}2^{-t_j}$ for the distances
  $t_1<\cdots<t_d$ to the last $d$ ones before $i$.
* Modulo $Q$ and on the circle start with independent
  uniform $R_i,U_i$ at one date, independent of all bits.
  Evolve by
  $$
        R_{i+1}=(3^{E_i}R_i+E_i)/2\bmod Q,\qquad
        U_{i+1}=U_i+\theta E_i\bmod1 .
  $$

For any fixed continuous test on a fixed window, (2)
holds for its value starting at $i$ and the corresponding
model mean. After $o(n)$ common deletions, the joint laws
at any fixed number of remaining dates approach the model
laws at those dates uniformly for each fixed continuous
test, also for tests by arcs of the circle. Deletions can
be common to all fixed moduli. Dates whose separations
grow become asymptotically independent. For each fixed
window test its empirical averages on a sampled path
approach the model mean in probability, simultaneously on
all intervals of length at least $\epsilon n$ for fixed
$\epsilon>0$.

## What it says

At the entropy bound, even a predictor tuned to each date
and given all parities after a growing gap has vanishing
advantage on average over the dates. For a typical interior
date in the exact-count case, the phase of the binary
logarithm is uniform in the limit. Thus the significand
$2^{\{\log_2 X_i\}}$ has limiting distribution function
$\log_2 t$ on $1\le t\le2$ at a uniformly sampled date.

## What it does not give

The deletions can include the endpoints and can depend
on the law. The estimates give no prediction bound at
a prescribed individual date. Nearby observations retain
the dependence in the model. The interval criterion
concerns prescribed probabilities bounded away from zero
and the stated control on $A$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
gives a sharp ceiling of $1/3$ on intervals starting at
zero, and extends the entropy bound with pair information.
Here a positive lower endpoint and $\mathbb E A=o(n)$
give a different sharp criterion using marginals alone.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
constructs families at all unit targets and bounds the
minimum size over targets. The present upper bound is
at one prescribed target.

[[theory/models_computation/tao_power_rate/L15050_parity_patterns_on_long_intervals/_index|L15050]]
treats pattern frequencies under weighted sampling.
[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
includes the maximizing pattern law at fixed count.
Here the entropy assumption allows arbitrary sampling
laws, and the prediction test uses the entire later
parity suffix after a gap.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for
odd marginals, prescribed profiles, conditional prediction,
inverse entropy, pattern frequencies, and interior residues.
The comparison is with this corpus. It makes no claim of
outside priority.

## Standing

Recorded at tier 0. An Astra writer developed the entropy,
prediction, and residue arguments. A separate Astra reader
examined these arguments and supplied the sharpness
construction. The author derived the statements from
weighted estimates, separated the two families by their
last two forward bits in the strict example, and worked
out the transfer to joint interior tests. No independent
verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]] supplies
the shifted weights with a penalty on $A$, the strict
profile construction and the reduction to long first
visits with odd fraction tending to $1/\theta$. The second
and third inputs are used for examples and attainment.

## How to verify

In the [proof](_proof.md) check that the signs in the
entropy inequality are fixed before summing each inverse
block. In the examples check both the count equation and
the two equal first-order entropy gains. For the
[interior law](interior.md) check the maximum over initial
states before transferring a block bound by conditional
expectation. The [finite tests](evidence/_index.md)
cover the terminal lifts and the local residue formulas.

## Roadmap

The strict counterexamples use moving targets. The exact
criterion for first visits to a given target under a
logarithmic time bound is left open.
