---
name: theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites
desc: |
  Bound divisibility at fixed primes for polynomials in several
  states of one path. A local count also controls exact relations
  at separated dates. On nearly flat blocks the coefficient
  threshold matches a counting construction in a specified range.
  Neither bound excludes escape.
tags: []
sources:
  - "Corvaja and Zannier (2005), On the length of the continued fraction for values of quotients of power sums, p. 741, Subspace Theorem"
id: L15315
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logs, T(2v)=v, T(2v+1)=3v+2, x_t=T^t x for positive integer x,
  m_t=log x_t, and mu_t=min_{t<=j<=N} m_j. Dates and N are
  nonnegative integers. Fix integers d,r>=1, a real A>=1,
  a finite set S of primes, and 0<e<1.
  Put B=binom(d+r,r), C=binom(d+r,r+1), b=B+1,
  n=2b(32b)^(d-1), F=b(32d+n), delta(e)=e/(64nb).
  For r dates in [0,N] put H=max m_t, E=min mu_t over those
  dates and D=H-E. Require diameter <=AH. For a nonzero integer
  polynomial P in r variables of total degree <=d put h=log of
  its largest absolute coefficient and z its value on the tuple.
  Write V(z)=sum_{p in S} v_p(z) log p for z nonzero.
  Mark every maximizing date if some such test has either
  (i) z nonzero and V(z)>B h+C D+e H, or
  (ii) z=0, h<=delta(e)H, E>F D+e H, and all pairwise
  date distances >C D+e H.
  For each fixed L>0 and all sufficiently large M, in any
  interval of length LM the marks with M<=m_t<=2M lie in
  O(1) intervals of radius (2A+3)M, uniformly in x,N.
  For fixed x with x_t tending to infinity, the union in
  [0,N] of neighborhoods
  of radius R m_t about all marks has O(m_N)+o(N) dates
  for each fixed R>0.
  For S nonempty and a>0 let h_a be the least h at a tuple
  with z nonzero and V(z)>=a. Fix 0<=theta<1/4, eta>0,
  sigma>0. On any block 0<=t<=floor(Lm) with
  abs(m_t-m)<=theta m throughout, for all large m outside
  O(m) integer centers in the block, simultaneously for all
  tuples in the block within Am of the center and all a>0,
  h_a>=max(a/B-(2d theta/(r+1)+eta)m, a-dH-log B).
  For r=1 at every site h_a<=max(a/B,a-dH)+log(min S).
  Put u=min(1,sigma)/4. If 2F theta+u(1+theta)<min(1-theta,sigma)
  then outside the same exceptions h_a<=a/B+log(min S) for
  pair distances >=sigma m and 0<a<=B delta(u)m/2.
  Both local count constants are independent of fixed L and S.
  The size thresholds may depend on both. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-25T22:02:25Z
updated: 2026-12-25T22:02:32Z
---

# theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_proof|_proof]]: Separate products of Taylor coefficients by binary valuation.
Translate toward one later state at infinity and pair each
ordinary coefficient with its original at the finite places.
At an exact zero a leading coefficient or a derivative saves
one of the required factors.

***

**The number of monomials controls the coefficient size needed
for high divisibility at nearby sites of one orbit.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary logs
and $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. For any start
$x$ and integer horizon $N\ge0$ write
$$
 x_t=T^t x,\qquad m_t=\log x_t,\qquad
 \mu_t=\min_{t\le j\le N}m_j .
$$
All dates are integers. Fix integers $d,r\ge1$, real $A\ge1$,
a finite set of primes $S$, and $0<e<1$. Put
$$
 \begin{aligned}
 B&=\binom{d+r}{r}, & C&=\binom{d+r}{r+1}=\frac{dB}{r+1},
 & b&=B+1,\\
 n&=2b(32b)^{d-1}, & F&=b(32d+n), & \delta(e)&=\frac{e}{64nb}.
 \end{aligned}
$$

For an ordered tuple of $r$ dates $a_j$ in $[0,N]$ put
$$
 H=\max_j m_{a_j},\qquad E=\min_j\mu_{a_j},\qquad D=H-E .
$$
Test tuples of diameter at most $AH$. For any nonzero integer
polynomial $P$ of total degree at most $d$ in $r$ variables set
$h=\log\|P\|_\infty$ using the coefficient maximum and put
$z=P(x_{a_1},\ldots,x_{a_r})$. Write
$V(z)=\sum_{p\in S}v_p(z)\log p$ for $z\ne0$.

Mark every date of height $H$ in the tuple if either condition
holds for some $P$.

- **(i)** $z\ne0$ and $V(z)>Bh+CD+eH$.
- **(ii)** $z=0$, $h\le\delta(e)H$, $E>FD+eH$, and
  $|a_j-a_k|>CD+eH$ whenever $j\ne k$.

**Local bound.** For each fixed $L>0$ and all sufficiently
large $M$, the marks of heights in $[M,2M]$ in any interval of
length $LM$ lie in $O_{d,r,A,e}(1)$ intervals of radius
$(2A+3)M$. The threshold may depend on $L,S$ as well. This is
uniform in the start and horizon.

**On one escape.** If $x$ is fixed and $x_t\to\infty$, then
for every fixed $R>0$ the integer dates in
$$
 [0,N]\cap\bigcup_{t\text{ marked}}[t-Rm_t,t+Rm_t]
$$
number $O(m_N)+o(N)$ as $N\to\infty$.

**Nearly flat blocks.** Take $S$ nonempty and $p=\min S$.
For a given tuple let $h_a$ be the least $h$ with $z\ne0$ and
$V(z)\ge a$. Here $a>0$ is a real precision. A constant prime
power suffices for existence. Fix $0\le\theta<1/4$, $\eta>0$,
and $\sigma>0$. On a block $0\le t\le\lfloor Lm\rfloor$ suppose
$|m_t-m|\le\theta m$ throughout.

For each fixed $L>0$ and all sufficiently large $m$, discard
$O_{d,r,A,\theta,\eta,\sigma}(m)$ integer centers in this block.
For every remaining center, every tuple of dates in the block
within $Am$ of the center, and every $a>0$,
$$
 h_a\ge\max\left\{\frac{a}{B}-
      \left(\frac{2d\theta}{r+1}+\eta\right)m,
      \ a-dH-\log B\right\}.                                \tag{1}
$$
In one variable at every site and every precision,
$$
 h_a\le\max\{a/(d+1),a-dH\}+\log p .                          \tag{2}
$$
For any $r$ put $u=\min(1,\sigma)/4$. Suppose
$2F\theta+u(1+\theta)<\min(1-\theta,\sigma)$.
Outside the same exceptions, for tuples with pairwise date
distances at least $\sigma m$,
$$
 h_a\le a/B+\log p\qquad(0<a\le B\delta(u)m/2).              \tag{3}
$$
The size threshold may depend on $L,S$.

## What it says

For $a=\epsilon m$ and $0<\rho<\epsilon/B$, take
$\rho+2d\theta/(r+1)<\epsilon/B$. Choosing $\eta$ smaller
than the gap gives $h_a>\rho m$ by (1).
The matching upper estimate in (3) requires both separation and
small precision. In one variable (2) includes the transition at
$a=(d+1)H$. For a fixed escape the neighborhood count is $o(N)$
along any horizons with $m_N=o(N)$.

## What it does not give

The exceptional proportion on a block tends to zero by taking
the upper limit in $m$ first and then letting $L$ grow. For one
fixed $L$ the estimate can cover the entire block. It does not
establish that arbitrarily long blocks exist. Exact branch
identities such as $2x_{t+1}=3x_t+1$ at odd inputs have short
gaps. The result supplies no test forcing a mark on an escape
and gives no exclusion of cycles.

## What was on file and what is new

[[theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows/_index|L14540]]
already gives a local cover independent of $L$ in its proof for
polynomials of one variable with a small coefficient exponent.
It also allows short incoming paths in a narrow band. Its
selection by bounded integer combinations is useful here.
[[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|L14341]]
gives a refined affine estimate on incoming paths under rare
gains. Under that hypothesis
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_index|L14034]]
treats one binary rational height at every precision, and
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
allows affine tests across several paths.

Here (i) gives the coefficient cost $B$ with no height cap.
Several states can occur in one monomial, and (ii) tests exact
zeros even for equal sums of dates. L13851 charges distinct
nonzero normalized displacements. L14544 and L14545 use
determinants for matches, and L14546 controls the schedule of
repeated words. The present tests require no repeated word.

**The search behind "new".** The ledger, theory, research, and
library pages were searched on 2026-12-25 for L14540, L14070,
polynomial divisibility, polynomial tests, polynomial precision,
separated sites and dates, flat blocks, and binomial coefficients
with upper argument $d+r$. No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes supplied
the separation and translation arguments and a flat block test.
The [proof](_proof.md) derives the bounds together by pairing
coefficients at all places. It includes the one-variable
construction on both sides of the transition. No independent
verification tier is claimed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier (2005), page 741, is imported
at read status **claims checked**. At infinity and the primes in
$S\cup\{2,3\}$ it bounds the product for each fixed dimension
in the local proof. The neighborhood bound, (1), and (3) use
that result. The construction in (2) is elementary.

## How to verify

Check the separation of valuations for arbitrarily large fixed
powers of the reference. Follow the same ordinary coefficients
through the change of basis. For a zero, use a sum of coefficients
only at infinity. Sum the rank inequalities after taking limits.
In (2) check which coefficient may equal the tested integer.

## Roadmap

A contradiction by local counting would need arbitrarily many
separated violations at large heights for one choice of the test
parameters, with the interval multiplier fixed before taking
each height limit. The proof gives no way to force them.
