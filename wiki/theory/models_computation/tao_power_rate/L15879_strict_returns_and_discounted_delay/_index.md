---
name: theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay
desc: |
  At one even date the critical strict return count
  has an extended limit after scaling. Finiteness tests
  the number of cycles and a discounted entry time on
  each. A smaller normalization detects finiteness of
  the cycle list alone.
tags: []
sources:
- "Pierre Dusart, Estimates of some functions over primes without R.H., arXiv:1002.0442 (2010), Proposition 5.1"
id: L15879
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2, binary log,
  theta=log 3, gamma=1-theta/2, J_i the number of odd
  departures in i steps, D_i=2J_i-i and M_i=max_(0<=j<=i) D_j.
  At even p>=4 put X_p=2^(gamma p), F_p(X) the count of
  1<=x<=X with D_p=0 and D_i<0 for 0<i<p, Z_p=p F_p(X_p)/X_p.
  Let C run over positive cycles other than {1,2}, with least
  period P, m odd departures, Delta_C=2m-P and lambda_C=P-theta m.
  Let H_C contain exactly the positive z prime to three eventually
  entering C with 2^(i/16) T^i z >= z for every i>=0.
  For z in H_C let r_z be its first entry time, including zero,
  and R_z=M_(r_z)(z)-D_(r_z)(z). For each fixed 0<v<=1 the
  limit of p^(3/2) F_p(v X_p)/X_p exists in [0,infinity].
  At v=1 it is zero iff there are no extra cycles and finite
  iff there are finitely many extra cycles and for each C
  sum_(z in H_C) (1+r_z) 2^(-lambda_C R_z/Delta_C)/z is finite.
  In the finite case the measures placing mass p^(3/2)/X_p at
  x/X_p for the starts counted at v=1 converge weakly on [0,1]
  to an atomless singular measure, possibly zero.
  Always Z_p=o(sqrt p/log p). For finitely many cycles Z_p
  tends to zero. For infinitely many cycles the minimum of
  Z_p over even integers M<=p<=2M is unbounded as M runs
  over positive integers. In this last case, assuming
  sum_(q prime <= y) ln q < (1+1/36260)y for every real y>0
  (Dusart, Proposition 5.1), the same intervals have
  limsup_(M to infinity) min_(p even in [M,2M]) p^(-25/306) Z_p > 0.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13856, L13889, L14147, L14158, L14207, L15504, L15652, L15654, L15878]
created: 2026-12-27T02:26:09Z
updated: 2026-12-27T02:26:09Z
---

# theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/_proof|_proof]]: Retain the affine offset and running maximum at a
strict arrival. Cut at the earliest tilted minimum
and sum over laps to a record. For the smaller
normalization use a stopped walk and group the
records by the logarithm of their size.

[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence/_index|evidence/]]: Compare reflected signed sums to direct arrivals
with four offset cuts. Check finite tilted minima,
the relative size at a cut, and the lap criterion
on symbolic words of positive excess.

***

**At the critical size a single date tests a discounted
entry time. A smaller normalization separates finite
cycle lists from infinite ones.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$.
Let $J_i$ count odd departures through $i$ steps,
$D_i=2J_i-i$, and $M_i=\max_{0\le j\le i}D_j$.
For even $p\ge4$ set
$$
 \begin{aligned}
 X_p&=2^{\gamma p},\qquad Z_p=p F_p(X_p)/X_p,\\
 F_p(X)&=\#\{1\le x\le X:D_p(x)=0,\ D_i(x)<0\ (0<i<p)\}.
 \end{aligned}
$$
All limits in $p$ use even dates.

For each extra cycle $C$, meaning any positive cycle
other than $\{1,2\}$, let $P$ be its least period and
$m$ its number of odd sites. Put
$\Delta_C=2m-P$ and $\lambda_C=P-\theta m$. Use the set
$$
 \mathcal H_C=\{z\ge1:3\nmid z,\ T^r z\in C\text{ for some }r\ge0,
                   \ 2^{i/16}T^i z\ge z\text{ for all }i\ge0\}.
$$
For $z\in\mathcal H_C$ write $r_z$ for its first entry
date to $C$, allowing zero, and
$R_z=M_{r_z}(z)-D_{r_z}(z)$.

For each fixed $0<v\le1$ the limit
$$
             B(v)=\lim_{p\to\infty}p^{3/2}F_p(vX_p)/X_p
$$
exists in $[0,\infty]$. We have $B(1)=0$ exactly when
there are no extra cycles. We have $B(1)<\infty$ exactly
when there are finitely many extra cycles and each satisfies
$$
              \sum_{z\in\mathcal H_C}
                 \frac{1+r_z}{z}\,2^{-\lambda_C R_z/\Delta_C}
                          <\infty.                             \tag{1}
$$
In this finite case the measures placing mass $p^{3/2}/X_p$
at $x/X_p$ for each start counted by $F_p(X_p)$ converge
weakly on $[0,1]$ to an atomless singular measure, possibly
zero, with distribution function $B(v)$ for $v>0$.

Always $Z_p=o(\sqrt p/\log p)$. With finitely many cycles,
$Z_p\to0$. With infinitely many cycles the minima
$\min_{M\le p\le2M,\ p\ {\rm even}}Z_p$ are unbounded over
positive integers $M$. In this last case assume in addition
$\sum_{q\le y,\ q\ {\rm prime}}\ln q<(1+1/36260)y$
for every real $y>0$. Then
$$
 \limsup_{M\to\infty}\ \min_{\substack{M\le p\le2M\\p\ {\rm even}}}
                         p^{-25/306}Z_p>0.                     \tag{2}
$$

## What it says

An earlier drop of the odd excess below its maximum
requires extra laps before a strict return is possible.
Each lap gains $\Delta_C$ in excess and discounts a
start's relative size by $2^{-\lambda_C}$. This explains
the factor in (1). Even if some series in (1) diverges,
a finite list of cycles still forces $Z_p\to0$.

## What it does not give

The test does not decide convergence of the series
on a hypothetical extra cycle. It neither excludes
such a cycle nor detects an escaping component.
The numerical power in (2) uses the stated prime bound.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]]
uses reciprocal weights in a logarithmic window.
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]]
gives a strict profile at a positive shift on the
square root scale.
[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_index|L15654]]
tests finiteness of the cycle list by a sum over dates.
Here the cutoff is tied to one unshifted date. The
[proof](_proof.md) also gives a uniform estimate for
arrivals with both a size condition and a ballot barrier,
retaining the affine offset in an arbitrary interval.

**The search behind "new".** On 2026-12-27 the comparison
covered the ledger, theory, research, and library cards
for strict returns, strict arrivals, discounted delay,
ballot heights, tilted minima, and $25/306$. No outside
search was made.

## Standing

Proved, tier 0. Working arguments supplied the arrival
estimates, discounted criterion, and second normalization.
The GPT-6 card author read these arguments in full and
rederived them here, including the interval comparison,
the summation over heads, and the conditional power via
the explicit logarithm bound. No independent verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** All claim inputs are tier 0.
[[theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/_index|L15878]]
gives existence at each fixed cutoff.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
supplies the comparison of ternary classes retaining
the maximum, adapted to translated intervals in §2.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
gives the central lower count and
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
the closed null range for first-visit products.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction before a first visit and on one lap.
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]]
bounds the reciprocal tail of the heads at tilt $1/16$.
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652]]
gives the record count, cycle bounds, and stopped comparison.
[[theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/_index|L15654]]
gives the strict reduction and the lower bound per record.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
allows finite truncation at tilt $1/128$ in §6.
[[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|L15504]]
gives the logarithm estimate for (2) alone at $A=P,K=m$
under [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart, Proposition 5.1]].
The library records **claims checked**. The author read
the result page, the input statements, and the indicated
proof steps for the class comparison, head tail, stopping,
and record bounds. The underlying digit estimate, uniform
arrival theorem, null range, density and product estimates,
logarithm estimate, and published prime bound are taken
as given.

## How to verify

In the [proof](_proof.md) check the first reverse failure,
the offset shift on an odd predecessor, the use of the
earliest tilted minimum, and domination after grouping
by head and record. In the last two sections check that
the stopped estimate extends to zero shift and that
each group of records uses its own scale. The
[[theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence/_index|finite checks]]
test the reflected expansion, the offset and size
identities, and the record conditions.

## Roadmap

Both tests are proved. A vanishing subsequence on the
larger scale would exclude extra cycles. Boundedness on
the smaller scale would imply a finite cycle list.
