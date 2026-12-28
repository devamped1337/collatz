---
name: theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates
desc: |
  Along a long segment with no descent, counts of distinct
  prime factors at a fixed number of distinct odd dates and
  in the displacement have independent normal limits. The
  empirical distribution over one such segment tends to the
  same normal law. The proof retains the exact cancellation.
tags: []
sources: []
id: L15510
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Take T(2v)=v, T(2v+1)=3v+2, U(x)=(3x+1)/2^v_2(3x+1) on
  positive odds. Set x_j=U^j(x), y=x_r, Z_r(v)=(omega(v)-log r)/
  sqrt(log r) with natural logs and distinct prime count omega,
  omega(0)=0. Fix k>=0. On any M>=3^((1-epsilon)r) consecutive
  positive odd starts with max x<=exp(C0 r) for fixed C0, take x
  uniform given x_j>=x for 1<=j<=r. For sufficiently small fixed
  epsilon>0 depending on k, as r tends to infinity Z_r at x,
  at k distinct prescribed x_j with 0<j<r, at y, and at (y-x)/2
  converge jointly to independent standard normals, uniformly
  in the dates. For sufficiently small absolute epsilon, the
  empirical cdf of Z_r on x_0,...,x_r converges uniformly in
  probability to the standard normal cdf.
  More precisely on each tilted row P of L15508, decreasing eta
  for k, allow the dates to depend on (Pi,G). Split the paired
  interval into k+1 predetermined pieces of length >>m, cutting
  between pairs. Keep pairs only in the first piece containing
  none of the chosen departures, observing the choice and all
  other bits. Call the refined profile Pi'. Use the same rule
  in P* of L15508. In the model take the selected sites before
  that piece by forward branches from X_p and those after it
  by inverse branches from Y_p on the revealed bits. The joint
  laws of Pi', G and the valuations at all primes 5<=p<=Z of
  the k+2 sites and L=(y-x)/G differ in total variation by o(1)
  from their P* counterparts for Z>=1, log Z=o(r), without a
  height bound. If max x<=exp(C0 r) this cutoff condition is
  necessary, and the vector of Z_r at those sites and L converges
  to independent standard normals in the sense that every bounded
  Lipschitz test has conditional mean given Pi',G tending in L1
  to its Gaussian mean. In the last coordinate omega(L) may be
  replaced by omega(y-x)-omega(G), or at z=0 by omega((y-x)/2).
  [map: positive odd return U of shortcut T]
status: proved
tier: 0
depends_on: [L15508, L15509]
created: 2026-12-26T10:00:24Z
updated: 2026-12-26T10:00:24Z
---

# theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_proof|_proof]]: One unused piece of the word permits reading all selected
sites from the two ends. Sieve the remaining primes for
each short valuation record. A covariance calculation then
gives the normal laws and the empirical distribution.

[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence/_index|evidence/]]: Compare every pair of interior dates to direct iteration
at three sample lengths. Check the same-side exceptional
primes and the displacement test by counting joint roots.

***

**The number of distinct prime factors has an asymptotically
normal empirical distribution along a typical segment conditioned
to stay at or above its start.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and
three as in [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]. Use
$T(2v)=v$, $T(2v+1)=3v+2$, and let $U$ be its first return
to odd positive integers. Write
$$
 x_j=U^j x,\quad y=x_r,\quad
 Z_r(v)=\frac{\omega(v)-\log r}{\sqrt{\log r}}
$$
using natural logs and counting distinct prime factors of
positive integers. Set $\omega(0)=0$.

Fix $k\ge0$ and $0<j_1<\cdots<j_k<r$, allowing these dates
to vary with $r$. As $r\to\infty$, choose $x$ uniformly among
$M\ge3^{(1-\epsilon)r}$ consecutive odd positive starts with
$\max x\le e^{C_0r}$ for fixed $C_0$. Condition on the event
$\mathcal N_r$ that $x_j\ge x$ for $1\le j\le r$. For sufficiently
small fixed $\epsilon>0$ depending on $k$,
$$
 (Z_r(x),Z_r(x_{j_1}),\ldots,Z_r(x_{j_k}),Z_r(y),Z_r((y-x)/2))
              \ \Longrightarrow\ N(0,I_{k+3})                   \tag{1}
$$
uniformly in the dates. For sufficiently small absolute
$\epsilon>0$, writing $\Phi$ for the standard normal distribution
function,
$$
 \sup_{t\in\mathbb R}\left|
 \frac1{r+1}\sum_{j=0}^r {\bf1}_{Z_r(x_j)\le t}-\Phi(t)\right|
       \longrightarrow0\quad\text{in conditional probability}.   \tag{2}
$$

### Fixed durations and the weighted law

Use $P,P_*,\Pi,G,L$ and the parameters of L15508, decreasing
$\eta$ if necessary for $k$. Choose $k$ distinct intermediate
indices in increasing order as any function of $(\Pi,G)$.
Split the paired interval in advance into $k+1$ pieces of length
$\gg m$ each, cutting between pairs. One may take equal lengths
up to rounding and moving each cut by at most one place. For
other such partitions fix a common positive lower bound on the
relative lengths when choosing $\eta$.

A site of index $j<r$ departs at the $(j+1)$st one. Select the
first piece containing none of the $k$ chosen departures.
Retain its pairs, reveal all other bits, and record the chosen
piece as part of this refined profile $\Pi'$. In $P_*$ do the
same with the model word and $G_*$. At each prime use $X_p$
for $x$, $Y_p$ for $y$, and $L_p$ for $L$. For a chosen site
before the piece apply the known branches forward from $X_p$.
After it apply the known branches backwards from $Y_p$.
Use the indicated bits in both computations, with two and
three invertible.

For all primes $5\le p\le Z$ keep the valuations of the
$k+2$ sites and $L$. Their joint law with $(\Pi',G)$ under $P$
differs in total variation by $o(1)$ from this model under $P_*$
whenever $Z\ge1$ and $\log Z=o(r)$. No upper bound on the starts
is needed here. With $\max x\le e^{C_0r}$ this cutoff condition
is necessary for total variation convergence.

Under that upper bound replace the last coordinate of (1) by
$Z_r(L)$ and call the resulting vector $\mathbf Z$. For each
bounded Lipschitz function $F$ and $\mathbf N\sim N(0,I_{k+3})$,
$$
 \mathbb E_P\left|\mathbb E_P(F(\mathbf Z)\mid\Pi',G)
                           -\mathbb E F(\mathbf N)\right|\to0.    \tag{3}
$$
One may use $\omega(y-x)-\omega(G)$ in place of $\omega(L)$
in its definition, or $\omega((y-x)/2)$ when $z=0$.

## What it says

The dates can approach either end and can be adjacent. On a
fixed row one can first use the profile and exact gcd to choose
the dates. Formula (3) permits any uniformly bounded multipliers
depending on those data, even on the refinement. A weighted
sample can favor a large common factor. Subtracting its prime
count removes this arithmetic contribution to the displacement.

## What it does not give

The conditional estimate averages over the observed letters
and gcd. An exceptional individual profile can determine all
the letters. There is no joint assertion of independent normal
counts at a growing number of sites. The empirical result (2)
uses only the one-site and two-site laws. No assertion in (1)
or (2) conditions on simultaneous roughness.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14379_revealing_the_largest_odd_prime/_index|L14379]]
observes valuations at the start to predict a component label.
[[theory/models_computation/tao_power_rate/L14455_recovery_from_large_divisors/_index|L14455]]
uses large divisors at successive sites to identify the start.
Here the observations cover all primes up to a subexponential
cutoff on a row with every prefix multiplier above one. The
limit also describes a typical empirical distribution after
summing durations.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for Erdős–Kac, prime counts,
prime valuations, prime factors along an orbit, and the
displacement $(y-x)/2$. This is a comparison with the corpus.
No outside literature search was made.

## Standing

Proved at tier 0 under the stated input. An Astra working
argument supplied the valuation sieve and the choice of an
unused interval. Other Astra readers separate from the writer
and card author checked the records, moving indices, and normal
limit. The Astra card author read the full argument and derived
the transfer and limits from the residue estimate. The readings
give no independent verification tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15508_joint_residues_on_rising_words/_index|L15508]]
supplies the fixed row and the local model. Its proof gives
the prime estimates and the bound for disjoint outcomes on
residues of subexponential modulus.
[[theory/models_computation/tao_power_rate/L15509_rough_endpoints_and_displacement/_index|L15509]]
supplies the grouped sieve inequalities in its proof and the
transfer from actual non-descent to a mixture of rows. Both
are used at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/_proof|proof]] check the position
of the unused piece before revealing any pair orders, the
summation over active sets, and the removal of primes dividing
same-side translations. The
[[theory/models_computation/tao_power_rate/L15510_prime_counts_at_moving_odd_dates/evidence/_index|finite tests]]
compare the two readings with direct iteration and count
the local zero tests.

## Roadmap

The conditional mean estimate gives
[[theory/models_computation/tao_power_rate/L15511_joint_excursions_after_sifting/_index|independence of the limiting height path]]
from the normal counts. The comparison of valuation records
has a sharp cutoff under the stated height bound.
