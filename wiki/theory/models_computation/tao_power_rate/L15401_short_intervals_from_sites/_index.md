---
name: theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites
desc: |
  The prime comparison for one orbit site already forces the
  prime number theorem in almost all short intervals. Two first
  entrance sites give the same converse. The equivalence with
  full records uses the balanced meeting certificate.
tags: []
sources: []
id: L15401
statement: |
  Fix the positive generalized shortcut map of L15400 with
  gamma=1-(1-1/ell) log_ell m>0. For integer X tending to
  infinity compare x uniform on primes or integers in (X,2X].
  Let N=log_ell X. For 0<=alpha<1 the following are equivalent.
  (1) At each fixed alpha<a<1, L=floor(X^a), the mean over
  integers X<=y<=2X of abs((pi(y+L)-pi(y)) ln(X)/L-1)
  tends to zero. (2) The full joint comparison (2) in L15400
  holds at alpha for every allowed choice of parameters.
  (3) For each fixed alpha<b<1 and n=floor(bN/gamma) the laws
  of T^n x have total variation distance o(1).
  (4) For each fixed alpha<b<1 and K=floor(X^(1-b)) the laws
  of the pair of first entrance sites in [1,K] from x and
  x+X have total variation distance o(1), using a miss symbol.
  Even dropping D=1 and the certificate, each observation in
  (3) and (4) at fixed 0<b<1 admits an estimator of x within
  X^(b+o(1)) with probability 1-o(1) under both laws, and
  convergence for either observation at b implies (1) for
  every fixed b<a<1. [map: positive generalized shortcut T]
status: proved
tier: 0
depends_on: [L15400]
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_proof|_proof]]: Control the count and additive offset along the descent.
Recover the start up to a power error and compare smoothed
prime counts. Overlapping intervals fix the normalization.

[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/evidence/_index|evidence/]]: Check inverse candidates for a site and two entrances
in finite intervals. Compare the actual signed mass after
shifting with the error allowed by each observation.

***

**The comparison for one site at a prescribed date forces
the same short-interval prime estimate as the comparison for
the full record.**

## Statement

Let $X\to\infty$ through the integers, $D_X=(X,2X]\cap\mathbb Z$,
and compare uniform $x$ on its primes with uniform $x$ on its
integers. Use the map, count $J_t$, and parameters $p,\ell,m,\gamma$
of [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]. Thus $\gamma=1-p\log_\ell m>0$, $p=1-1/\ell$, and
$N=\log_\ell X$. Let $Y_K(z)$ be the first site of the orbit in
$[1,K]$, including the initial site if applicable. Use a separate
symbol if the orbit never enters.

For every fixed $0\le\alpha<1$ the following are equivalent for
each fixed map satisfying the certificate and $D=1$ in L15400.

1. For each fixed $\alpha<a<1$ and $L=\lfloor X^a\rfloor$,
   the mean over integers $X\le y\le2X$ of
   $|(\pi(y+L)-\pi(y))(\ln X)/L-1|$ tends to zero.
2. The uniform joint comparison (2) of L15400 holds at $\alpha$
   for every allowed choice of fixed parameters.
3. For each fixed $\alpha<b<1$ and $n=\lfloor bN/\gamma\rfloor$,
   the laws of $T^nx$ differ by $o(1)$ in total variation.
4. For each fixed $\alpha<b<1$ and $K=\lfloor X^{1-b}\rfloor$,
   the laws of $(Y_K(x),Y_K(x+X))$ differ by $o(1)$ in total
   variation.

The implications from 3 or 4 to 1 hold even without the
certificate and $D=1$. More precisely, either comparison at a
single fixed $b\in(0,1)$ implies the prime estimate for every
fixed $a\in(b,1)$. Each observation admits an estimator of $x$
with deterministic error bound $X^{b+o(1)}$ outside a set of
probability $o(1)$ under both laws, even without the comparison.

## What it says

The observation in 3 omits the departure count. The observation
in 4 omits both counts and both entrance dates. Neither contains
a partition label. In each case one can recover the start with
error negligible compared with a window of length $X^a$ whenever
$a>b$. A bounded test averaged on that window can therefore
be evaluated from the observed sites with small mean error.

## What it does not give

The two entrance sites are observed jointly. The argument gives
no converse from two marginal comparisons, or from one invariant
set of fixed cutoff. The equivalence makes no assertion at
$a=\alpha$ or $b=\alpha$.

The drift hypothesis alone cannot guarantee agreement of the
site laws. With $\ell=2$, $m=3$, $r_1=5$, divisibility by five
is preserved in both directions by $T$. At every date the
probability of a multiple of five is zero on prime starts for
large $X$ and tends to $1/5$ on integer starts. The same test on
the first entrance site separates the laws, since Section 4 of
the proof gives entrance with probability tending to one.
Here $D=5$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]] gives a threshold for losing an initial
residue class, including a lower bound from one endpoint.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] includes first entrances on progressions.
Here the competing sample is all primes in the interval.
Recovering the start to a power of $X$ turns either orbit
comparison into a statement on ordinary prime counts. With
two entrances, the translate by $X$ forces two separate
choices of inverse multipliers to give consistent estimates
of the same start.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library pages were searched for uniform
primes, prime starts, prime inputs, primes and first visits,
short intervals, $Y_K(x)$, $Y_K(x+X)$, $\pi_E(X)$, $2/15$,
and $13/15$. No corresponding recovery of the short-interval
prime estimate from these observations was found. No outside
literature search or priority claim is made.

## Standing

Proved at tier 0. The statement and the two estimators come
from an Astra working text. A separate reader (GPT-6), independent
of the writer and of the card author, checked the recovery
argument with prior exposure to related orbit estimates.
That reading took the prime number theorem as given and
identified the obstruction at $r_1=5$. The card author read
the entire argument and derived both estimators, the transfer
of averages, and a separate normalization by overlapping
intervals that needs no prime number theorem input.
A further Astra reader checked this normalization along with
the working text and both estimators. No independent verification
record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]] at tier 0 gives
the implication from 1 to 2, and specifies the map and the
joint records. The numerical specialization of that claim
is unused. The affine formula and word bijection in
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|Section 4 of its proof]] hold without either
meeting hypothesis and supply the only orbit input for the
converses.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_proof|proof]] check the unconditional union over
possible offsets, the endpoint ambiguity for $m=2$, and the
count of both true and competing pairs in (3). In Section 5
keep the number of scales fixed until the limit in $X$.
The [[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/evidence/_index|finite checks]] test the estimators,
their ambiguity bounds, and the shifted laws.

## Roadmap

For the full family, a smaller threshold in 3 or 4 would
improve the short-interval estimate by exactly the same
range of exponents. This statement alone gives no particular
smaller exponent.
