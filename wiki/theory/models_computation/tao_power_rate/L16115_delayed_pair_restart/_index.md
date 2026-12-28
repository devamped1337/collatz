---
name: theory/models_computation/tao_power_rate/L16115_delayed_pair_restart
desc: |
  A conditional entropy estimate removes prescribed trits
  for two rows. For neighbors it gives the joint clock,
  location, and phase law on permanent disagreement
  without an arithmetic hypothesis. No saving on the
  disagreement mass is obtained.
tags: []
sources: []
id: L16115
statement: |
  T halves evens and sends odd y to (3y+1)/2. J_t counts odd
  departures before shortcut date t. Logs are binary. For every
  P>0 some epsilon>0 works as follows. On integers y uniform in
  any interval of length >=2^(2s), prescribing any one class
  mod 3^b changes the joint sites and counts at s from
  y and 3^d y+I by O_P(s^(-P)) in total variation if
  0<=b<=epsilon s and d+log(2+abs(I))<=s^.7, b,d nonnegative
  integers and I integral. Here T may act on all integers.
  For positive x uniform on integers in [X,2X), write
  y_1=x,y_2=x+1, B=log X, theta=log 3, gamma=1-theta/2,
  N=floor(B/gamma), m=floor((B-B^.90)/gamma),
  m'=m-ceil(4B^.60), r_i=(2J_m(y_i)-m)/sqrt(N).
  Let tau be the first common date with equal sites and counts,
  infinity on failure. Let L be the limiting expected absolute
  count gap of neighbors on fair low bits, 1<=L<infinity.
  Both Pr(tau>m') and Pr(tau=infinity) are asymptotic to
  2L/sqrt(pi N). For any fixed finite label H with
  H(Ty)=sigma^(y mod 2) H(y) above a fixed cutoff, sigma
  a permutation, the natural law nu exists and is invariant
  under sigma. Given tau=infinity, (r_1,r_2,x/X,H(x),H(x+1))
  tends in law to independent factors: the pair of reals with
  density sqrt(pi)/2 abs(u-v) phi(u) phi(v) for standard normal
  density phi, a uniform point on [1,2], and two draws from nu.
  With X then K tending to infinity, the first visits through
  K have dates N+theta r_i sqrt(N)/(2 gamma) and counts
  N/2+r_i sqrt(N)/(2 gamma) to o_P(sqrt(N)) under that
  conditioning. On cyclic rows the estimates hold at cycle
  entry. Each component has a natural mass, positive and
  summing to one over components. All conclusions of L16025
  hold without its finite-place rational Subspace Theorem
  assumption. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L16025]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16115_delayed_pair_restart

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof|_proof]]: Use the entropy of one fresh parity word to average
over trit positions. Delay the two-row comparison and
project the label means before taking the last excursion
of the count difference.

[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence/_index|evidence/]]: Test the ternary lifts in both row orders, the drift
at ties, and strict ballot multiplicities.

***

**A two-row estimate on one ternary digit at a time gives
the clock and label laws for neighboring integers without
a Subspace Theorem assumption.**

## Statement

Use binary logs and $T(y)=(3^e y+e)/2$ for $e=y\bmod2$.
Write $J_t$ for the count of odd departures before date $t$
and $Z_t(y)=(T^t y,J_t(y))$.

### Removing an initial class

Here the inputs may be arbitrary integers. For each fixed
$P>0$ there is $\epsilon>0$ with the following property.
Take $y$ uniform on the integers of any interval of length
at least $2^{2s}$ and integral $d,b\ge0,I$ with
$$
 d+\log(2+|I|)\le s^{0.7},\qquad b\le\epsilon s .
$$
Conditioning on any one residue of $y$ modulo $3^b$
changes the law of $(Z_s(y),Z_s(3^dy+I))$ in total
variation by $O_P(s^{-P})$, uniformly.

### Permanent disagreement

Take $x$ uniform on the integers in $[X,2X)$, $y_1=x$,
$y_2=x+1$. Let $\tau$ be the first date of equal $Z_t$,
infinite if none. Put
$$
 \begin{gathered}
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad B=\log X,
 \quad N=\lfloor B/\gamma\rfloor,\\
 m=\lfloor(B-B^{0.90})/\gamma\rfloor,\qquad
 m'=m-\lceil4B^{0.60}\rceil,\quad
 r_i=(2J_m(y_i)-m)/\sqrt N .
 \end{gathered}
$$
On fair low bits of $x$, uniform modulo every power of two,
put $L=\lim_t\mathbb E|J_t(x+1)-J_t(x)|$. Then
$1\le L<\infty$ and in the integer experiment
$$
 \Pr(\tau>m')\sim\Pr(\tau=\infty)\sim\frac{2L}{\sqrt{\pi N}}.
                                                               \tag{1}
$$
For any fixed map $H$ from positive integers to a finite
set, with a fixed permutation $\sigma$ of that set satisfying
$H(Ty)=\sigma^{y\bmod2}H(y)$ above a fixed cutoff,
the natural label law $\nu$ exists and is $\sigma$-invariant.
Conditionally on $\tau=\infty$,
$(r_1,r_2,x/X,H(x),H(x+1))$ tends in distribution to
$$
 \frac{\sqrt\pi}2 |u-v|\phi(u)\phi(v)\,du\,dv
 \ \otimes\ dz\ \otimes\ \nu\ \otimes\ \nu,
 \qquad 1\le z\le2,                                          \tag{2}
$$
where $\phi$ is the standard normal density.

Under the same conditioning the first visits to
$\{1,\ldots,K\}$ have respective shortcut dates and counts
$$
 N+\frac{\theta r_i\sqrt N}{2\gamma}+o_{\Pr}(\sqrt N),
 \qquad
 N/2+\frac{r_i\sqrt N}{2\gamma}+o_{\Pr}(\sqrt N).              \tag{3}
$$
For any positive multiple of $\sqrt N$, the upper limit of
the probability of a larger error or a missing visit goes to
zero as $K\to\infty$, taking $X$ to infinity first.
On eventually periodic rows (3) holds at cycle entry,
with no $K$ limit. This bounds the joint event of that
type and an error. Components under meeting at possibly
different dates have positive natural masses summing to one.

### Application

The conclusions of [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025 on one product at any moving odd count]],
including the late type tags, hold without its Subspace
Theorem assumption. In particular, writing $\rho$ for the
mass reaching one, the probability of different visiting
outcomes times $\sqrt N$ tends to
$4L\rho(1-\rho)/\sqrt\pi$.

## What it says

At the late date $m$ a difference of counts usually
persists in the sense of (1). Conditional on permanent
disagreement the two scaled counts are dependent. Their
joint limit is independent of both the starting location in
the octave and the two label readings.

## What it does not give

There is no claim for growing shifts, arbitrary odd
moduli, or whole trajectories in the conditional limit.
No argument here forces $\rho=1$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_proof|L16045, §1]]
also gives the two-row trit comparison and permits a larger
range of initial offsets. The proof here includes the form
needed for the delayed comparison and the resulting law of
permanent disagreement.

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
treats all shifts and more general affine lists under an
arithmetic input. [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
and [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]]
include path and arrival laws under that input. The
two-row trit estimate here uses only conditional entropy,
and a short-prefix variance estimate supplies the required
mixing for neighbors. In particular there is no need to
compare labels at arbitrarily separated real scales.

**The search behind "new".** The comparison covers these
corpus arguments, the neighboring length tests, and the
local treatments of affine trits and finite phases.
It makes no claim of outside priority.

## Standing

Proved, tier 0. The card author (GPT-6) reconstructed the
argument from working notes on the neighboring threshold
and moving products, including the digit estimate with
additional trits and the exclusion of later counted meetings.
This is an author derivation. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The estimates (1)–(3), label laws,
and trit bound are proved directly.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 with no prescribed trits]]
supplies positivity of component masses.
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]]
supplies the formulation of the application and the deterministic
and integration steps identified in Section 9 of the proof.
Its conditional probability inputs are replaced here.

## How to verify

In the [proof](_proof.md) check the entropy loss after
conditioning, the sum over middle lengths, the credit change
when a floor is multiplied by three, and the passage from a
late difference to permanent disagreement. The
[[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/evidence/_index|finite tests]]
check digit reconstruction, ordered states, and the ballot
weights.

## Roadmap

The joint law leaves open how to bound the actual mass of
a visit paired with a miss.
