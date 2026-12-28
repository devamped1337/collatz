---
name: theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets
desc: |
  A count for unshifted powers controls the number of intervals
  needed for arbitrary moving targets. This bounds all integer
  endpoints at fixed cost for rational walks, and high Fourier
  moments even after sparse random deletion. It gives no linear
  bound for positive three-halves walks.
tags: []
sources: []
id: L15427
statement: |
  Fix beta>1, rho=1/(10 beta), 0<delta<rho/2, eps=delta/8,
  lambda=1/beta, I=[rho(1-lambda),2 beta rho].
  Put F(L)=min_(u in I) #{0<=i<L : ||beta^i u||>=delta},
  ||.|| distance to Z. For integer N>=1, K>=0 and arbitrary
  real targets a_i, the points x of any unit interval with
  at most K dates 0<=i<N satisfying ||beta^i x-a_i||>=eps
  are covered by intervals of length beta^(-N) numbering
  exp(O((1+K)(1+sum_(r>=0,2^r<=N) 1/(1+F(2^r))))).
  Assume the infinite sum converges. For arbitrary real b_i
  the set W_b(z)=#{i>=0 : ||lambda^i z-b_i||>=eps/2}<=K
  is covered on the whole line by exp(O(1+K)) unit intervals.
  For large A, exp(-A W_b) has uniformly bounded integral
  and sum on every one-separated set. If a random deletion
  set contains each finite set S with probability <=p^|S|
  for sufficiently small p, almost surely at every large |z|
  the retained zero-target count at eps/2 is at least half
  the original zero-target count at 2eps. Constants depend
  only on beta, delta and A where applicable.
  For algebraic beta with Mahler measure M>beta and delta
  sufficiently small, summability holds. Conditional on the
  retained dates take independent real digits with two atoms
  at fixed separation and masses uniformly bounded below.
  For the law of their almost surely convergent sum with
  weights lambda^i, every sufficiently high integer power of
  the Fourier modulus in cycles has integral and one-separated
  sum on |xi|>T <<exp(-c B(ln T)) a.s. for all large T.
  These powers of the law under convolution have bounded
  continuous densities. Here c>0 and
  B(s)=(ln s)^2 divided by ln ln s only when M=beta^2.
  For coprime A>D>=2 all integers ending any integer walk
  D x_(i+1)=A x_i+a_i with ln(1+|x_0|)+sum_i ln(1+|a_i|)
  <=K number at most exp(O_(A,D)(1+K)). For positive walks
  from 1 with A=3,D=2, |a_i|<=2 and at most K nonzero a_i
  the number of endpoints is exp(Theta(K)) as K grows.
  [map: real phases and integer walks]
status: proved
tier: 0
depends_on: [L15426]
created: 2026-12-26T07:58:45Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_proof|_proof]]: Predict a longest run satisfying the target tolerances.
Charge overlapping predictions to disjoint marks in each
parity class. Reverse a finite orbit to cover the line,
then estimate deletions, high moments and walk endpoints.

[[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/evidence/_index|evidence/]]: Check predictor overlaps and terminal intervals with rational
arithmetic. Verify the reverse identity for integer walks.

***

**At fixed cost there are only exponentially many integer endpoints
in the $3/2$ walk model, even across all path lengths. A covering
bound for arbitrary real targets gives this and a Fourier moment
estimate.**

## Statement

Fix $\beta>1$, $\lambda=1/\beta$, $\rho=1/(10\beta)$,
$0<\delta<\rho/2$, $\epsilon=\delta/8$. Use distance to the nearest
integer and write
$$
 I=[\rho(1-\lambda),2\beta\rho],\qquad
 F(L)=\min_{u\in I}\#\{0\le i<L:\ \|\beta^i u\|\ge\delta\}.
$$
Let $N\ge1$, $K\ge0$ be integers. All dates start at zero.
Constants in the covering bounds depend only on $\beta,\delta$.

**Finite cover.** For arbitrary real targets $a_i$, the points
$x$ in a unit interval with at most $K$ dates $i<N$ satisfying
$\|\beta^i x-a_i\|\ge\epsilon$ admit a cover by intervals of
length $\beta^{-N}$ numbering at most
$$
 \exp\left(O\left((1+K)
      \left(1+\sum_{r\ge0,\ 2^r\le N}\frac1{1+F(2^r)}\right)\right)\right).
$$

**Whole line.** Assume
$$
                      \sum_{r\ge0}\frac1{1+F(2^r)}<\infty .     \tag{1}
$$
For arbitrary real $b_i$, put
$W_b(z)=\#\{i\ge0:\|\lambda^i z-b_i\|\ge\epsilon/2\}$.
Then $\{z:W_b(z)\le K\}$ is covered by $\exp(O(1+K))$ unit
intervals. For all sufficiently large $A$,
$$
 \int_{\mathbb R} e^{-A W_b(z)}\,dz+
 \sup_X\sum_{z\in X} e^{-A W_b(z)}\ll_{\beta,\delta,A}1,
$$
where $X$ ranges over sets with pairwise distances at least one
and $e^{-A\infty}=0$.

**Deletion.** Still under (1), let $\mathcal D$ be any random
set of dates with $\Pr(S\subseteq\mathcal D)\le p^{|S|}$ for all
finite $S$, with $p$ sufficiently small in terms of $\beta,\delta$.
Almost surely for all large $|z|$,
$$
 \#\{i\notin\mathcal D:\|\lambda^i z\|\ge\epsilon/2\}
 \ge\tfrac12\#\{i\ge0:\|\lambda^i z\|\ge2\epsilon\}.
$$

**Fourier moments.** For real algebraic $\beta$ of Mahler measure
$M>\beta$, (1) holds for all sufficiently small $\delta$.
Take such a $\delta$ and the deletion hypothesis above, including
the option of no deletion. Conditional on the dates let $\mu$ be
the law of an almost surely convergent sum of independent real digits
$\sum_{i\notin\mathcal D}\lambda^i X_i$. Each retained digit has
two atoms at a common fixed separation $r>0$, each of mass at least
a fixed $\eta>0$. Put $B(s)=(\ln s)^2$ divided by $\ln\ln s$ only
for $M=\beta^2$. For some $c>0$ and all sufficiently large integers
$m$, almost surely at all large $T$,
$$
 \int_{|\xi|>T}|\widehat\mu(\xi)|^m\,d\xi
 +\sup_X\sum_{\xi\in X,\ |\xi|>T}|\widehat\mu(\xi)|^m
       \ll \exp(-c B(\ln T)).
$$
Use cycles for frequency. The constants can depend on the base,
tolerance and digit parameters. The starting $T$ may be random.
In particular $\mu^{*m}$ has a bounded continuous density.

**Integer walks.** Fix coprime integers $A>D\ge2$. Count distinct
integer endpoints over all finite walks
$$
 D x_{i+1}=A x_i+a_i,\qquad
 \ln(1+|x_0|)+\sum_i\ln(1+|a_i|)\le K
$$
with integer $x_i,a_i$. Their number is at most
$\exp(O_{A,D}(1+K))$. In particular positive walks from one with
$A=3,D=2$, $|a_i|\le2$ and at most $K$ nonzero $a_i$ have
$\exp(\Theta(K))$ distinct endpoints as $K$ grows.

## What it says

The cost of a cover for a prescribed target sequence is controlled
entirely by an unshifted count on one fixed interval. With (1) the
cost is uniform in the time horizon. This also gives an integrable
high moment over all frequencies for the geometric digit model of
[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_index|L13720]]
at ratio $2/3$, after the fixed rescaling for its starting date.

## What it does not give

The number of endpoints does not control the largest endpoint or
the length of a walk. The linear length estimate in
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516(c)]]
remains a different requirement. These are auxiliary integer walks,
with no requirement that the corrections follow a shortcut orbit.
The Fourier result gives no sharp moment threshold and requires a
small upper bound on the deletion probability.

## What was on file and what is new

L13720 studies the growth exponents of truncated Fourier sums.
An exponent of zero by itself allows unbounded sums.
[[theory/models_computation/L14478_mahler_counts_in_rational_bases/_index|L14478]]
counts floors under a different fractional part test, with a larger
tolerance.
[Cheng, Fang, Ma and Zhang, Lemma 7.3(iii)](https://arxiv.org/abs/2612.39357v1)
bound the number of columns per row exponentially in a cost that
includes neutral conjugates in their (4.11). In particular an
unshifted rational bound has a close precedent. The argument here
uses just $F$, allows arbitrary targets and gives a deletion estimate.

**The search behind "new".** On 2026-12-26 I checked the ledger,
theory, research and library for phase targets, zero-target counts,
one-separated sets, Fourier exponents, number of endpoints, cheap
endpoints and the $3/2$ walk. I found no matching general bound there.
The cited outside comparison uses the statement and cost definition.
I made no general literature search or priority determination.

## Standing

Author-recorded, tier 0. The source was an Astra argument on
arbitrary targets and deletion. An Astra reader with prior exposure
to related problems examined the proof independently of the writer
and of me. As Astra author of this card I rederived both proofs,
extended the moment tail to separated sets and derived the integer
walk application. The source reading did not cover these extensions.
I did not derive the outside comparison. No independent verification
tier is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15426_clusters_of_algebraic_powers/_index|L15426]]
gives (1) and the quantitative count in the Fourier tail for
algebraic bases. This includes (1) for the integer walk application.
The covering implication and deletion comparison use no algebraic
input.

## How to verify

The [proof](_proof.md) gives the description of a point, the cost of
overlapping predictions and the passage to the whole line.
The [finite checks](evidence/_index.md) test exact interval choices
and the reverse walk identity, without estimating any asymptotic
constant.

## Roadmap

To reach L13516(T) by way of walks, one would need to bound
length even when just one endpoint survives. For the Fourier question,
determining which lower moments are integrable is separate.
