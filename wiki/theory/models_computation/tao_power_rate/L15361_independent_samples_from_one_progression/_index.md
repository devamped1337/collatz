---
name: theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression
desc: |
  A single parity word gives independent limiting tests for escape
  and for missing one across successive prefix lengths. The mass
  arriving at one on the central Gaussian scale is rho^(m+1)
  after m lifts. The delay alone separates earlier escapes
  from entry into other cycles. Neither is excluded.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L15361
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, binary logs,
  theta=log 3, gamma=1-theta/2, sigma=theta/(2 sqrt(gamma)).
  Let H_a be first time at a (infinite on misses), d_a the
  natural density visiting a, rho=d_1 and eta the escape density.
  Fix integer m>=1. For integers n tending to infinity put V=2^n,
  x_0(v)=v, L_0=S_0=n. For i=1,...,m put D_i=16L_(i-1),
  B_i=2^((2^200)D_i), R_i=B_i V, L_i=D_i+log R_i,
  S_i=S_(i-1)+L_i-gamma D_i. Also allow instead B_i=2^ceil(log n)
  throughout assuming the finite-place rational Subspace Theorem.
  Choose all b_i,c_i independently uniformly among integers
  B_i<=b_i<2B_i, 0<=c_i<R_i/8. Set x_i=x_(i-1)+2^D_i (b_i v+c_i).
  Write x_m=qv+r, X=2qV. Sample all V integers v with X/2<=x_m<X
  uniformly. For some fixed epsilon_m>0, q is odd and q<=X^(1-epsilon_m)
  eventually. The following limits hold in probability over parameters,
  also conditioned on gcd(q,6)=gcd(q,r)=1. The meeting components
  (arbitrary dates) and any fixed finite list of visit flags at
  x_0,...,x_m converge jointly in total variation to m+1 independent
  copies of the natural one-start law. For fixed a>=1 and real z,
  put U=gamma H_a(x_m)-L_m. Then Pr(U<=z sigma sqrt(S_m)) tends to
  rho^m d_a Phi(z) with Phi the standard normal CDF. Pr(U<=n/4)
  tends to rho^m d_a. Apart from vanishing mass, visitors with
  U>n/4 have n/2<=U<=(9 gamma-1)L_m. Put W_t=t-theta J_t(x_m)
  with J_t counting odd departures before t. Jointly over i=1,...,m
  the tests W_(D_i)<=L_(i-1)+ceil(sqrt(n)) and W_(D_i)<=D_i/8 agree
  with escape and missing one at x_(i-1) with probability tending to one.
  Their pairs are asymptotically independent across i with respective
  success probabilities eta and 1-rho. For either test the limit first
  in n then in m of the chance of any success is one if the indicated
  behavior exists and zero otherwise. For 0<=k<m set
  lambda_k=(16 gamma-1)L_k-n^(3/4). Apart from vanishing mass,
  U in [L_k,13L_k] is equivalent to a final hit with k the last
  earlier level missing one. Within that event U<lambda_k
  identifies entry of x_k into another cycle and U>=lambda_k
  identifies escape, up to vanishing mass.
  The limiting masses are d_a rho^(m-1-k) times 1-rho-eta and
  eta respectively. For m=a=1 the masses at U<=n/4 and in
  the two bands are rho^2, rho(1-rho-eta), and rho eta.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14131, L15360]
created: 2026-12-26T09:31:04Z
updated: 2026-12-26T09:40:41Z
---

# theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof|_proof]]: Average each new line against indicators of earlier events.
A copied visit to one transfers the time fluctuation. A copied
miss adds a linear delay. Prefix counts distinguish these cases
and separate escape from entry into any fixed cycle. The
size of the delay identifies the last earlier miss.

[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/_index|evidence/]]: Test nested parity words, first arrivals, count thresholds
and the mass split on finite product laws.

***

**One sample in a sparse progression gives several independent
limiting observations of orbit behavior. An earlier miss of one
delays the final arrival by order $\log X$.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. All logs
are binary. Write $H_a(x)$ for the first nonnegative date at
$a$, infinite on a miss, and $J_t(x)$ for the number of odd
sites at dates $0,\ldots,t-1$. Put
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 \sigma=\frac{\theta}{2\sqrt\gamma}.
$$
Two starts belong to the same component if their orbits meet,
possibly at different dates. Escape means tending to infinity.
Use $d_a$ for the natural density visiting $a$, $\rho=d_1$, and
$\eta$ for the natural density of escape.

**Construction.** Fix an integer $m\ge1$ and let integers $n$
tend to infinity. Start with $V=2^n$, $x_0(v)=v$, and
$L_0=S_0=n$. For $1\le i\le m$ use
$$
 \begin{aligned}
 D_i&=16L_{i-1}, & B_i&=2^{C_0 D_i}, & C_0&=2^{200},\\
 R_i&=B_i V, & L_i&=D_i+\log R_i,\\
 S_i&=S_{i-1}+L_i-\gamma D_i.
 \end{aligned}
$$
Alternatively set $B_i=2^{\lceil\log n\rceil}$ at every level,
assuming the finite-place rational Subspace Theorem for this
variant alone. Draw all $b_i,c_i$ independently and uniformly
in the integer ranges
$$
 B_i\le b_i<2B_i,\qquad 0\le c_i<R_i/8.
$$
Define
$$
 x_i(v)=2^{D_i}(b_i v+c_i)+x_{i-1}(v).
$$
Write $x_m(v)=qv+r$ without reducing $r$, and set $X=2qV$.
The modulus $q$ is odd and eventually $q\le X^{1-\epsilon_m}$
for some constant $\epsilon_m>0$.

For the chosen coefficients, sample uniformly over **all**
integers $v$ with $X/2\le x_m(v)<X$. This gives exactly the $V$
members of the class $r\bmod q$ in that interval. All limits
below for this sample hold in probability over the coefficients.
They still hold conditional on $\gcd(q,6)=\gcd(q,r)=1$.

**(a) Labels.** Attach to each start its component and the
indicators of ever visiting each site in any fixed finite set.
The joint law of the labels at $x_0,\ldots,x_m$ converges in
total variation to $m+1$ independent copies of the limiting
label law for one uniform start in $[1,Y]$ as $Y\to\infty$.

**(b) Time.** For fixed positive integer $a$ put
$U=\gamma H_a(x_m)-L_m$. With $\Phi$ the standard normal
distribution function, for every fixed real $z$,
$$
 \begin{aligned}
 \Pr(U\le z\sigma\sqrt{S_m})&\longrightarrow \rho^m d_a\Phi(z),\\
 \Pr(U\le n/4)&\longrightarrow \rho^m d_a,\\
 \Pr(U<\infty)&\longrightarrow d_a.
 \end{aligned}
$$
Except on vanishing mass, the visitors after the second cutoff
have $n/2\le U\le 9\gamma L_m-L_m$. Thus the central mass at
one is $\rho^{m+1}$ and the delayed mass is $\rho-\rho^{m+1}$.

**(c) Counts.** Read $W_t=t-\theta J_t(x_m)$ from the first
$D_m$ bits of the final departure word. Test
$$
 A_i=[W_{D_i}\le L_{i-1}+\lceil\sqrt n\rceil],\qquad
 B'_i=[W_{D_i}\le D_i/8].
$$
With probability tending to one, simultaneously for every $i$,
these are the indicators of escape and of missing one,
respectively, at $x_{i-1}$. Thus their limiting law together
with (a) reads each pair off the corresponding component.
The pairs are independent across levels in the limit, with law

| Pair | Probability |
|---|---|
| $(0,0)$ | $\rho$ |
| $(0,1)$ | $1-\rho-\eta$ |
| $(1,1)$ | $\eta$ |

In particular the limits for at least one positive test are
$1-(1-\eta)^m$ for escape and $1-\rho^m$ for missing one.
Taking $m\to\infty$ afterwards gives one if any positive start
has the indicated behavior and zero otherwise.

**(d) The final visit time alone.** For $0\le k<m$ split
$[L_k,13L_k]$ at
$$
 \lambda_k=(16\gamma-1)L_k-n^{3/4}.
$$
Up to vanishing probability, $U$ lies in this interval if
and only if $x_m$ visits $a$ and $k$ is the last earlier
level at which $x_k$ misses one. Within this event the lower
part identifies entry of $x_k$ into a cycle other than the
cycle of one, and the upper part identifies escape. Put
$t_k=d_a\rho^{m-1-k}$. Then
$$
 \begin{aligned}
 \Pr(L_k\le U<\lambda_k)&\longrightarrow t_k(1-\rho-\eta),\\
 \Pr(\lambda_k\le U\le13L_k)&\longrightarrow t_k\eta.
 \end{aligned}
$$
There is no restriction on the levels before $k$. In particular
for $m=1$ and target $a=1$, three finite tests of the first
visit time to one give the following limiting masses.

| Range of $U=\gamma H_1(x_1)-L_1$ | Limiting mass |
|---|---|
| $U\le n/4$ | $\rho^2$ |
| $n\le U<\lambda_0$ | $\rho(1-\rho-\eta)$ |
| $\lambda_0\le U\le13n$ | $\rho\eta$ |

## What it says

The low bits preserve a whole earlier departure word at each
lift. The new coefficients sample the next component without
bias from earlier labels in the limit. The time to a target
retains more information. Each earlier visit to one transmits
its time fluctuation to the next level. The last miss produces
a shift large enough to identify its level. All three tests
for $m=a=1$ can be decided by following $x_1$ through date
$\lfloor(L_1+13n)/\gamma\rfloor$. They classify the behavior
of the earlier start $v$ on final hits up to vanishing mass.

## What it does not give

The result fixes $m$ before taking $n$ large. It supplies no
finite decision procedure for all orbits, bound uniform in
growing $m$, or
estimate forcing $\eta=0$ or $\rho=1$. The two tests at a
single level are nested in the limit. The Gaussian assertion concerns
distribution functions at fixed arguments, with possible mass
delayed beyond that scale. It gives no moment convergence.

In (b) one cannot prescribe every multiplier in the large
range. Take $m=a=1$, $b_1=B_1=2^{C_0D_1}$, and draw $c_1$
without restrictions. By
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|L15370(c), the variance bound at the central deadline]],
the sample fraction with $U\le0$ has variance over $c_1$
with lower limit at least $2^{-36}\rho^4>0$. Under the
finite-place rational Subspace Theorem, part (b) there
gives mean square convergence to $\rho$ for the fraction
ever reaching one.

## Comparison

[[theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum/_index|L14309]]
gives independent first-site records and tilted minimum times at
fixed multiples $5^i v$ under the finite-place rational Subspace
Theorem. The polynomial arguments in
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
are also fixed. Here the coefficients grow and successive starts
share increasingly long prefixes. The time law concerns one
final visit, with variance contributed by all the preceding
levels on the central part.

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
tests for escape or a miss using a critical count on ordinary
starts. [[theory/models_computation/tao_power_rate/L14554_permutations_with_separated_fillings/_index|L14554]]
gets independent marks from different fillings of selected
positions. Part (c) reads several counts on one unchanged word.

The shorter central window in
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
has width of order $\sqrt{\log X}$ for a fixed target $a$ prime to three.
Its count also requires $T^t x>2^{(H_a(x)-t)/16}a$ before
arrival. The question of extending that strict lower bound
to arbitrary odd prime support is addressed by the
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|counterexamples in L15360]].
Part (d) counts first visits with no earlier height restriction
in bands displaced by order $\log X$ for fixed $m$.

The comparison used a targeted search on 2026-12-26 of the
ledger, the theory cards on power rates, and the research pages
on models and computation for independent samples, components,
copied prefixes, odd counts, and arrivals in progressions.
It makes no claim of priority. No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The large choice of
$B_i$, the sampling argument, and the two tests come from a
supplied working text. Its accompanying anonymous reader report
examined the parameter averaging, copied counts, and timing
argument. The source and report do not establish the writers'
models or their independence from each other or the card author. A separate
Astra reader derived the label law, Gaussian convolution, delay,
and tests, and proposed the smaller choice of $B_i$. Another
Astra reader checked the line estimate and the use of the delayed
odd count. A further Astra reader checked (a) through (c)
and derived the split in (d). The card author derived both
versions from the inputs below, including the conditioning,
the propagation of a delay, the joint limit with the labels,
and the two bounds separating the bands. The input theorems are used
at their recorded standing. No formal proof or independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
supplies the countable component law, the first site in a finite
set, and a positive mass at every tilted head.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives the ordinary first-hit time law at level zero.
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|L15360(a) and its proof §2]]
supply the weighted line estimate and the comparisons after
each lift. The large choice uses the residue bound of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
through that proof. Only the smaller choice uses
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
through the same proof, for a single form with fixed prime
support at each fixed test modulus. This imports the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimension. The library records the statement as
checked and imports the theorem. Part (d) uses the label law
in (a), the time estimates in the proof of (b), and the lap
and escape bounds in the proof of (c).

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof|proof of the sampling and timing laws]].
Run the [[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/main.py
```

## Roadmap

To exclude every escape it would suffice to make the chance
of any positive escape test tend to zero along a subsequence
for some fixed $m$. The analogous upper bound for the second
test would imply convergence to one for every start. The
sampling argument gives neither upper bound.

In (d) with $m=a=1$, if the upper band mass tends to zero
in probability along a subsequence, there is no escape. The
same estimate for the lower band would exclude every extra
cycle. This uses $\rho>0$ and positivity of each component, proved in
§5 of the proof. Neither vanishing estimate follows here.
