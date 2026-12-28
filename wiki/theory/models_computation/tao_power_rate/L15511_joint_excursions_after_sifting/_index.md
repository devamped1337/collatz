---
name: theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting
desc: |
  The log heights of a long non-descending segment converge
  to a Brownian excursion, also after simultaneous sifting.
  Without sifting the limit is independent of the normal prime
  counts. A paired profile couples a weighted row to the
  negative rational cycle with the same word.
tags: []
sources: []
id: L15511
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Take T(2v)=v, T(2v+1)=3v+2, theta=log_2 3 and x_j the successive
  odd sites starting at x_0=x, with m the number of shortcut steps
  through x_r. Let H interpolate log_2(T^i x/x)/sqrt((theta-1)m)
  at i/m for 0<=i<=m. Choose x uniformly from M>=3^((1-epsilon)r)
  consecutive odd positive integers given x_j>=x for 1<=j<=r.
  For sufficiently small fixed epsilon>0, as r tends to infinity
  H tends in law in C[0,1] to a standard Brownian excursion.
  This holds also given either roughness event in L15509 (1)
  for Z>=4r^2, ln Z=o(r). Without sifting and with max x<=exp(C0 r)
  for fixed C0, the same convergence holds jointly with the normal
  prime counts in L15510 (1), the limits independent, allowing
  epsilon to depend on the fixed number of dates.
  On the tilted row P of L15508 with theta r-m=o(sqrt m) the
  same excursion limit holds jointly with the path obtained from
  v=-C/D by replacing T^i x/x by |T^i v/v|, both limits the same
  excursion. Use parity of the numerator on rationals in lowest
  terms with odd denominator. For each bounded Lipschitz test of
  the path pair its conditional mean given G tends in L1 to its
  limiting mean. With the height bound on starts the row convergence
  is joint with the independent limiting normal vector of L15510 (3)
  under that result's hypotheses. Assuming also Rhin's inequality (7)
  as in L328, one may replace |T^i v/v| by |T^i v| in the row results.
  [map: shortcut T and its odd return]
status: proved
tier: 0
depends_on: [L328, L15508, L15509, L15510]
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_proof|_proof]]: Bound the number of good cuts in second moment with a moving
terminal height. Identify the interior bridge law and transfer
the resulting excursion by the profile comparisons.

[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence/_index|evidence/]]: Count good cuts with multiplicity, compare their second
moment with the convolution over two pieces, and check
the periodic rational log height bounds before taking logs.

***

**The joint restrictions on prime factors at the two ends and
in the displacement preserve the limiting height excursion.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and
three as in [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]. Use
$T(2v)=v$, $T(2v+1)=3v+2$, $\theta=\log_2 3$, and let
$x_j$ be the successive odd sites starting with $x_0=x$.
The shortcut time of $x_r$ is
$m=\sum_{j<r}v_2(3x_j+1)$. Interpolate linearly on $[0,1]$ with
$$
       \mathcal H(i/m)=\frac{\log_2(T^i x/x)}{\sqrt{(\theta-1)m}}
                       \qquad(0\le i\le m).
$$
Take $x$ uniformly from $M\ge3^{(1-\epsilon)r}$ consecutive
positive odd integers and condition on $x_j\ge x$ for all
$1\le j\le r$. For sufficiently small fixed $\epsilon>0$,
as $r\to\infty$ the path converges in law in $C[0,1]$ with
the uniform norm to a standard Brownian excursion $\mathcal E$,
the norm of a standard three-dimensional Brownian bridge
from zero to zero.

This also holds under the additional requirement that
$x_r>x$ and $x,x_r,(x_r-x)/2$ have all prime factors above
$Z\ge4r^2$ with $\ln Z=o(r)$, with or without requiring
$\gcd(x_r-x,|3^r-2^m|)=1$. No upper bound on the starts
is needed for these path assertions.

Without sifting, under the additional bound $\max x\le e^{C_0r}$
for fixed $C_0$, the convergence is joint with that of the prime
counts in [[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_index|L15510 (1)]]. The limiting
normal vector and excursion are independent. Allow $\epsilon$
to depend on the fixed number of dates.

### A fixed duration

Use the weighted row of L15508 with $0<a=\theta r-m=o(\sqrt m)$.
On odd-denominator rationals take parity from the reduced
numerator. Put $v=-C/D$ and let $\mathcal V$ be the interpolated
path obtained using $\log_2|T^i v/v|$ in the numerator.
Then
$$
       (\mathcal H,\mathcal V)\Longrightarrow(\mathcal E,\mathcal E).
$$
For each bounded Lipschitz test $F$ of this pair,
$$
 \mathbb E_P\left|
 \mathbb E_P(F(\mathcal H,\mathcal V)\mid G)-
 \mathbb E F(\mathcal E,\mathcal E)\right|\to0 .
$$
Under the hypotheses of L15510 (3), including its height bound
and choice of $\eta$, the joint limit with its prime counts
is the product of this pair law and the indicated normal law.

For the same row conclusions with $\log_2|T^i v|$ in place of
$\log_2|T^i v/v|$, assume also Rhin's inequality (7) as used in
L328. In particular, at $H=\max(m,r)\ge2$ it gives
$|m\ln2-r\ln3|\ge H^{-133/10}$.

## What it says

Under the fixed-duration weight, a single parity profile
approximates both log paths with vanishing uniform error.
One can retain a prescribed continuation after the odd endpoint.
The paths stop at that endpoint. The two paths have the same
random limit even though one orbit starts at a positive integer
and the other at a negative rational.

## What it does not give

The sifted assertion uses the subexponential range. Bounds
within constant factors at an exponential cutoff do not yield
the needed profile approximation. The normal limits are for
the unsifted experiment. No limit for a single fixed start
as $r$ increases is asserted.

## What was on file and what is new

[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|L14064]]
identifies an excursion before first contact. Its tightness
argument for positive bridges keeps the terminal height bounded.
[[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index|L14526]]
transfers a first-contact path law using parity profiles. Here
the terminal height may grow throughout $a=o(\sqrt m)$. The
sieve preserves the path law even on an event whose probability
tends to zero.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for Brownian excursion,
paired profiles, prime valuations, simultaneous roughness,
and non-descent with primes. The comparison is internal.
No outside literature search or priority claim is made.

## Standing

Proved at tier 0 with the stated inputs. An Astra working
argument coupled the two paths. Separate Astra readers examined
that argument and supplied the growing-endpoint extension
independently of the card author. The Astra card author read
the full path argument, derived the bridge limit and the
conditional transfers, and separated the assumption needed
for absolute heights. The readings confer no verification tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]
gives the weighted profile and exact gcd law at modulus one.
[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|L15509]] gives relative profile
transfer through both sifting conditions and the duration
concentration in its proof. [[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_index|L15510]]
gives the conditional mean comparison for prime counts. All
three are used at tier 0. The bridge argument below adapts
the method of L14064 and gives the needed estimates directly.
For absolute rational heights only,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 gives a bound for $|\theta-m/r|$ from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition (7)]],
whose statement is checked and proof unverified in the library.
We use the published assumption through that normalization.
Neither the external logarithmic bound nor the Subspace Theorem
is derived here.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_proof|proof]] check the second
moment for good rotations at a growing endpoint and the
identification of the middle bridge. The
[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/evidence/_index|finite checks]]
count good rotations with multiplicity and test the height
identities by exact arithmetic.

## Roadmap

The argument requires a terminal height negligible on the
square-root scale. The sifted comparison uses a relative
estimate for profile masses before normalization.
