---
name: theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits
desc: |
  Joint readings of the real and ternary fair offsets give
  sharp logarithmic loss and error probabilities for inverse
  bits. At a positive fraction of the effective length the
  ranked posterior tends to proportions of coalescing Brownian
  intervals. The limits average over the stationary pair.
tags: []
sources: []
id: L15464
statement: |
  For independent fair bits b_i let K_i count ones through i,
  K_0=0. Let Y,V be the real and ternary values of the sum of
  b_i 3^(K_i-1) 2^(-i) over i>=1. Read Y on a translated
  grid of width 2^(-H) and V modulo 3^q, with real H>0 and
  positive integral q. Either one may be infinite, meaning
  exact. Put theta=log_2 3, gamma=1-theta/2, n=min(H/gamma,2q).
  Use nats and let m be real length times ternary Haar
  probability. As n tends to infinity uniformly over these
  grids, the observed density Q against observed m divided
  by sqrt(n) at the sample tends in law to the density
  4x^2 exp(-x^2)/sqrt(pi) on x>0. With Q lifted to the space,
  int Q ln Q dm = (ln n)/2+1-ln 2-gamma_E/2+o(1), with
  gamma_E Euler's constant. Mutual information between
  readings has the same expansion less
  the two full marginal integrals of density times ln density
  against their volumes. Conditional entropy of the first k
  bits given the readings is -ln(1-t)/2+o(1) for k/n -> t<1,
  and is asymptotic to 1/(2n) for k=1.
  For 0<t<1 the ranked posterior of k bits tends in law in
  l^1 to ranked lengths of time 1-t classes within C_1(0),
  divided by its length. C_s(x) is the interval of all labels
  coalesced with x by time s for Brownian motions from every
  label on the line with variance rate 1/4. True prefix mass
  tends in law to the fraction containing zero. Minimum
  whole-prefix error e_k tends to one minus the expected
  largest fraction, and to one for liminf k/n>=1.
  For Z the smaller one-bit posterior, c=sqrt(3)/(2pi),
  D(r)=1-r+r^2, n E min(Z,r) -> 3c r(1-r)/D(r) uniformly
  on [0,1/2], and n Pr(Z>r) -> 3c(1-2r)/D(r)^2 inside it.
  For 1<=k=o(n), e_k is asymptotic to ck/n. With requests
  for bit i+1 flagged by d_i depending on the true past i
  bits, 0<=i<floor(min(H,q)/2), minimum expected mistakes
  given readings and true past equal (c+o(1)) times
  E sum_i d_i/min((H-i+theta K_i)/gamma,2(q-K_i)),
  uniformly over flags. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13779, L13786]
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_proof|_proof]]: Read the finite posterior as a partition by mergers. Compare
stationary observations to words on either side of the
effective length. The entropy bounds transfer the partition
law and give the single-bit logarithmic loss.

[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/evidence/_index|evidence/]]: Compare endpoint rectangles with adjusted states for
every word up to ten bits, four seeds, and all prefix
lengths. Check the entire posterior partition.

[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/short_prefixes|short_prefixes]]: Compute the intensity of a split into two large posterior
masses from three coalescing particles. Its entropy fills
the first-order allowance. This controls the hard decision
cost of every other split.

***

**With effective length $n$ the first inverse bit has minimum
error probability asymptotic to $\sqrt3/(2\pi n)$.**

## Statement

Let $b_i$ be independent fair bits,
$K_i=\sum_{j\le i}b_j$, $K_0=0$. Write $Y,V$ for the real
and ternary values of
$$
                    \sum_{i\ge1} b_i 3^{K_i-1}2^{-i}.
$$
These are the offsets for the affine branches of the shortcut
map $T(2u)=u$, $T(2u+1)=3u+2$, with $b_1$ the last branch
applied. Put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
             n=\min(H/\gamma,2q).
$$
The observation $\mathcal O$ consists of the interval of a
common grid $a+2^{-H}[j,j+1)$, $j\in\mathbb Z$, containing
$Y$, and $V\bmod3^q$. Allow real $H>0$, integer $q>0$ and
any real $a$. Either precision may be infinite, in which case
read that coordinate exactly. At least one must be finite.
All assertions hold as $n\to\infty$ uniformly in these
choices, in the sense of every sequence with the stated
length limits.

### Information

Let $m$ be real length times ternary Haar probability $m_3$.
Write $Q$ for the density of the observation against the
corresponding observation of $m$, lifted back to the product.
At finite precisions this is the cell probability divided by
$2^{-H}3^{-q}$. Let $f,R$ be the full marginal densities
of $Y,V$. Use nats, with $\gamma_{\rm E}$ Euler's constant.
Then
$$
 \begin{split}
 Q(Y,V)/\sqrt n&\ \Longrightarrow\
      4x^2 e^{-x^2}\mathbf1_{x>0}\,dx/\sqrt\pi,\\
 \Delta=\int Q\ln Q\,dm
      &=\tfrac12\ln n+1-\ln2-\gamma_{\rm E}/2+o(1),\\
 I(\text{real reading}\,;\text{ternary reading})
      &=\Delta-\int f\ln f\,dr-\int R\ln R\,dm_3+o(1).
 \end{split}
$$
For $B_k=(b_1,\ldots,b_k)$ the optimal logarithmic loss is
$$
 {\bf H}(B_k\mid\mathcal O)=-\tfrac12\ln(1-t)+o(1)
         \quad(k/n\to t<1),\qquad
 n\,{\bf H}(b_1\mid\mathcal O)\longrightarrow\tfrac12 .
$$

### Decisions without feedback

Rank the posterior probabilities of all $B_k$ in decreasing
order, padding by zeros. Write $e_k$ for the least probability
of any mistake when guessing the whole prefix from
$\mathcal O$. It is one minus the expected largest posterior
mass. Put
$$
 c_{\rm e}=\frac{\sqrt3}{2\pi},\quad D(r)=1-r+r^2,\quad
 Z=\min_{b=0,1}\Pr(b_1=b\mid\mathcal O).
$$
Then
$$
 \begin{split}
 n\,\mathbb E\min(Z,r)&\longrightarrow
              3c_{\rm e}r(1-r)/D(r) &&(0\le r\le1/2),\\
 n\Pr(Z>r)&\longrightarrow
              3c_{\rm e}(1-2r)/D(r)^2 &&(0<r<1/2).
 \end{split}
$$
The first convergence is uniform in $r$ in absolute error.
In particular $e_1=\mathbb E Z\sim c_{\rm e}/n$. More
generally $e_k\sim c_{\rm e}k/n$ for $1\le k=o(n)$.

For $k/n\to t\in(0,1)$ start Brownian motions of variance
rate $1/4$ from all points of the line, independent until
they meet and identical thereafter. Let $C_s(x)$ be the
interval of initial labels coalesced with $x$ by time $s$.
The ranked posterior converges in law in $\ell^1$ to the
ranked lengths of the time $1-t$ intervals inside $C_1(0)$,
divided by $|C_1(0)|$. Thus $e_k$ tends to one minus the
expected largest fraction. The posterior mass of the true
prefix tends in law to $|C_{1-t}(0)|/|C_1(0)|$.
For $\liminf k/n\ge1$ one has $e_k\to1$.

### Decisions given the true past

For $0\le i<\lfloor\min(H,q)/2\rfloor$ let the request
$d_i\in\{0,1\}$ for bit $i+1$ depend only on the first
$i$ true bits. Answer from $\mathcal O$ and those bits.
The least expected number of mistakes is
$$
 (c_{\rm e}+o(1))\,\mathbb E\sum_i
 \frac{d_i}{\min((H-i+\theta K_i)/\gamma,\,2(q-K_i))}.
$$
The relative estimate is uniform over the request functions,
including rare requests. With no requests both sides vanish.

## What it says

A fraction $t<1$ of the effective length has bounded total
logarithmic loss. Uncertainty about that prefix is concentrated
on a random partition of an interval. For small fractions the
split between its two largest pieces accounts for the entire
first-order entropy. This determines the cost of guessing
or abstaining at a fixed price $r$.

## What it does not give

The results average over the stationary pair. They give no
decision limit at a prescribed ternary target or under an
adversarial real error. For general requests the last formula
counts mistakes in expectation. It gives no sharp probability
of at least one mistake. Simultaneously exact readings are
outside the asymptotic regime.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_index|L14097]]
gives the order of whole-prefix error and of the probability
of any error for requests based on the true past. Its upper
bound allows a bounded real perturbation.
[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|L14688]]
uses both exact coordinates.
[[theory/models_computation/tao_power_rate/L14689_one_past_bit_split_between_two_places/_index|L14689]]
computes the separate information shares of the two places.
[[theory/models_computation/tao_power_rate/L15046_entropy_and_individual_collision_increments/_index|L15046]]
treats increments for the ternary marginal alone.
[[theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues/_index|L14320]]
uses initial and final residues under natural sampling.

The finite-word Maxwell law appears in
[[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]]
and the [[../library/freund_2026_ordinary_collatz_trajectories/maxwell|Freund result page]].
The affine version in
`paper/parts/p02_two_starts/word_values.tex` also gives its
finite entropy constant. Here the stationary pair is observed
at independently varying precisions. The transfer includes a
growing prefix in the posterior comparison. The ranked law
and the two-interval calculation yield the decision constants.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for inverse
bits, wrong bits, posterior entropy and masses, joint
observations, mutual information, word multiplicities,
coalescing Brownian motions and the decision constants.
This comparison concerns that corpus. No outside priority
claim is made.

## Standing

Tier 0. An Astra author supplied the statements and the
arguments in working notes. A separate Astra reader,
independent of that writer and of the card author, read
the source arguments and checked the scopes of the trajectory
inputs. The Astra card author read and rederived the proofs,
including the posterior transfer, the three-particle integral
and the decision bounds. The derivation here uses a shorter
negative-log estimate and obtains the ternary moment directly
from the density result. The cited input statements were
read and used without rederiving their proofs. The Freund
result page was read for comparison only. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives the ternary density and its $3/2$ moment.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the real density bound.
`eng_pair_lemma` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`
supplies the pair bound with rational translations and the
nonmeeting limit. `tracks_coalescing_rows` in
`paper/parts/p02_two_starts/several_tracks.tex` gives the
finite-dimensional path limit. The partner construction
following `word_two_laws` in
`paper/parts/p02_two_starts/word_values.tex` is derived
here with both dates retained.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_proof|proof]]
check that equality of adjusted states at the two dates
recovers the prefix partition. Check both directions of the
entropy comparison and the exceptional prefixes with one
exact reading. In the [[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/short_prefixes|short-prefix calculation]]
check the length bias, the three-particle determinant and
the use of the full prefix entropy to bound every other
decision. The [[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/evidence/_index|finite check]]
compares every posterior class to exact rectangle enumeration
through ten bits.

## Roadmap

For adaptive requests, can one identify a sharp probability
of any error under the same grid observation? The sum of
conditional decision costs alone leaves the overlap of error
events undetermined.
