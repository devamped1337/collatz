---
name: theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights
desc: |
  Two exact heights on the first-visit row at
  a square date detect the first and second moments
  of the remaining time from tilted heads. The
  tests use only visitors to one. Neither moment
  is bounded here.
tags: []
sources: []
id: L15633
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2, J_t the number of
  odd departures before date t, D_t=2J_t-t, M_t=max_(0<=i<=t)
  D_i. Let tau_1 be first visit to one including zero,
  infinity on misses, V the visitors, rho their natural
  density, pi the limiting law on initial intervals of the
  site at the earliest minimum of 2^(i/128) T^i x over i>=0.
  Put g=ln(4/3)/2, P_t(h)=2^(-t)(binom(t,(t-h)/2)
  -binom(t,(t-h)/2-1)) with invalid indices zero.
  For m=1 take h=2n with even positive n. For m=2 take
  h=n with arbitrary positive n. At t=n^2 sum 1/x for
  tau_1(x)=t, M_t(x)=0, D_t(x)=-h and divide by g P_t(h)
  to get R_m(n). Write W_m(n)=sum_(z in V) pi(z)
  min(1,(tau_1(z)/n)^m), I_m=sum_(z in V) pi(z) tau_1(z)^m.
  As n tends to infinity R_m(n) tends to rho. For absolute
  b,C>0, b W_m(n)-C/n^m <= rho-R_m(n) <= C W_m(n)+C/n^m.
  The limit of n^m(rho-R_m(n)) is finite if I_m is finite,
  and is plus infinity otherwise. A lower bound
  R_m(n)>=rho-O(n^(-m)) on one unbounded subsequence
  is equivalent to finite I_m and implies tau_1(x)=o(x^(1/m))
  on V. For 0<a<=m the bound R_m(n)>=rho-O(n^(-a)) on all
  admissible n implies tau_1(x)=O(x^(1/a)) on V. Some such
  positive power rate holds iff tau_1(x)=O(x^B) on V for
  some B>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13863, L15631, L15632]
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/_proof|_proof]]: Cut first visits at the first tilted minimum.
Compare the two resulting kernel ratios.
At the peak, a squared estimate on the signed
terms absorbs an error linear in the delay.

[[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence/_index|evidence/]]: Compare direct first visits with a split at an
auxiliary set of sites. Check the ratios giving
the two limiting coefficients.

***

**The deficit in a single ballot row tests the second
moment of the delay when the height is at the maximum
of the limiting profile. Twice that height tests the
first moment.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Write $J_t$ for odd departures before date $t$,
$D_t=2J_t-t$, $M_t=\max_{0\le i\le t}D_i$, $\tau_1(x)$
for first visit to one including zero, infinity on
a miss, and $V$ for its basin, of natural density $\rho$.
Let $\pi$ be the limiting law on natural initial
intervals of the site $z$ at the first date minimizing
$2^{i/128}T^i x$ over $i\ge0$. These possible sites
are called heads.

Put $g=\ln(4/3)/2$ and
$$
 P_t(h)=2^{-t}\left(\binom t{(t-h)/2}
                          -\binom t{(t-h)/2-1}\right),
$$
with invalid indices zero. For $m=1,2$, put $t=n^2$.
Use $h=2n$ and even positive $n$ for $m=1$,
$h=n$ and arbitrary positive $n$ for $m=2$. Set
$$
 \begin{aligned}
    R_m(n)&=\frac1{gP_t(h)}
       \sum_{\substack{\tau_1(x)=t\\ M_t(x)=0,\ D_t(x)=-h}}\frac1x,\\
    W_m(n)&=\sum_{z\in V}\pi(z)\min(1,(\tau_1(z)/n)^m),\\
    I_m&=\sum_{z\in V}\pi(z)\tau_1(z)^m.
 \end{aligned}
$$
Both sums over $z$ use the original head masses, without
conditioning on $V$.

As $n\to\infty$ over the indicated dates, $R_m(n)\to\rho$.
For absolute $b,C>0$,
$$
       b W_m(n)-C n^{-m}\le\rho-R_m(n)
                              \le C W_m(n)+C n^{-m}.            \tag{1}
$$
The scaled deficit $n^m(\rho-R_m(n))$ has a finite
limit if $I_m<\infty$, given by (9) of the proof.
Otherwise it tends to $+\infty$.

Consequently $R_m(n)\ge\rho-O(n^{-m})$ on one unbounded
subsequence is equivalent to $I_m<\infty$. In this case
$\tau_1(x)=o(x^{1/m})$ as $x\to\infty$ in $V$.

For $0<\alpha\le m$, the one-sided bound
$R_m(n)\ge\rho-O(n^{-\alpha})$ for all admissible $n$
implies $\tau_1(x)\ll x^{1/\alpha}$ on $V$.
A bound with some $\alpha>0$ holds exactly when
$\tau_1(x)\ll x^B$ on $V$ for some $B>0$.

## What it says

At $h=n$ the first derivative of the limiting
height profile vanishes. This makes a quadratic
loss in the remaining time visible. The additive
term in (1) covers the finite signed correction
from the first part of the orbit.

## What it does not give

The tests are relative to the unknown density $\rho$.
They do not assert that either moment is finite or that
every positive integer reaches one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15027_delay_moments_at_four/_index|L15027]]
uses reciprocal sums at four to detect delay moments.
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
compares a parity sum to truncated delay including
nonvisitors.
[[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_index|L15552]]
varies the weight at first-visit dates. Here the
reciprocal weight is unchanged. Two different
ballot heights at square dates give the two orders
of delay, with signed limiting coefficients.

**The search behind "new".** On 2026-12-26 the
ledger, theory, research, and library cards were
searched for first visit, delay moments, tilted head,
truncated delay, ballot, $M_t=0$, and $P_t(h)$.
The comparison concerns this corpus. No outside
search was made.

## Standing

Proved, tier 0. The card author (GPT-6) developed
the two comparisons and derived the square estimate,
the truncations, and both limiting coefficients.
A separate reader (GPT-6), independent of the author,
checked the source argument and derived the joint
one-step identity used for the coefficients.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
identifies the head masses and their size on heads
prime to three.
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
bounds the product away from zero.
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_index|L15631]]
supplies the initial row, its signed decomposition,
and the square bound.
[[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_index|L15632]]
identifies the two leading limits by the constant test.
The first two tier 0 statements were checked for scope
and taken as inputs. The author derived the two row
arguments.

## How to verify

Check the large remaining dates in Section 1 of the
[proof](_proof.md), the absorption in (7), and the
cross term in (9). The
[[theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence/_index|finite checks]]
test the splitting identity at auxiliary cuts and the
exact ratios for single steps.

## Roadmap

The comparisons and criteria are proved. A power rate
would require a bound on first-visit times in the basin
of one.
