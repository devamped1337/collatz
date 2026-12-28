---
name: theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows
desc: |
  A signed sum over a restricted range of durations detects
  escape at a single odd depth. Pairing the last increment
  with the current row also recovers the sum of the squared
  component deficits.
tags: []
sources: []
id: L15575
statement: |
  Use positive odd sites, Sx the odd part of 3x+1. For independent
  gaps of law Pr(g=j)=2^(-j), j>=1, write h_i for partial sums,
  Y_t=sum_(i=1..t) 3^(i-1)2^(-h_i), R_t(y)=3^t Pr(Y_t=y mod 3^t),
  R_0=1, r_t(y)=R_t(y)/y and a_n(y)=[y<=3^n](r_(n+1)(y)-r_n(y)).
  Set b(t)=.04824(log_2 t)^2, U_t=(3/2)^t 2^(-b(t)) and
  C_L(s)=min(L,max(0,s)). For each escaping component E under
  meeting at possibly unequal dates choose z in E. At integer
  level q sum p(x)/x over odds with S^j x=S^(j+q) z for some
  j>=max(0,-q), where p(x)=product_(i>=0) 3S^i x/(3S^i x+1).
  Write v_(E,q) for this sum, u_(E,q)=v_(E,q-1)-v_(E,q) and
  m_E=sum_q u_(E,q). The v are finite, the u absolutely summable
  over E,q and 0<m_E<=ln(4/3)/2.
  (a) For fixed integer k>=1 and finite L>=1, as N grows,
  sum_(y<U_N) a_(N-1)(y) C_L(r_N(y))^k tends to
  sum_(E,q) u_(E,q) C_L(v_(E,q-1))^k >= sum_E m_E^(k+1)/(k+1).
  The same limit holds on all odds. For k=1 and L at least
  sum_(E,q) |u_(E,q)| it is (sum_E m_E^2 + lim_n sum_y a_n(y)^2)/2.
  (b) For fixed integer k>=2, sum_y C_1(r_N(y))^k divided by N
  tends to sum_E m_E^k. This holds on Y(N)<y<U_N for any
  nonnegative Y(N)=o(N). On this band r_N may be replaced by
  the sum of (N_(t,d)(y)-sum_(j<d) N_(t-1,j)(y)/3)/w over
  1<=t<=N, y<(3/2)^t, d>=t+b(t), 1<=w=2^d y/3^t<=H(N),
  for any H(N) tending to infinity. Here N_(t,d)(y) counts
  gap lists with h_t=d and Y_t=y mod 3^t, including the empty
  list at t=d=0. Call this signed sum F_N(y).
  On all odds keep only t=N and y<U_N in F_N to obtain B*_N,
  zero elsewhere. There is no lower site cutoff.
  Then sum_y |B*_N(y)-a_(N-1)(y)| tends to zero. B*_N uses
  at most 4H(N) nonzero pairs (y,d) when H(N)>=1 and can
  replace a_(N-1) in (a). Without normalization sum_y B*_N(y)
  tends to sum_E m_E.
  On the stated band, the sums of F_N and C_1(F_N), each divided
  by N, also tend to sum_E m_E. The band sum of C_1(r_N) divided
  by N tends to ln(3/2)/2 + sum_E m_E. The pairing limits and
  the limits involving sums of powers or signed sums each vanish
  iff no orbit escapes, after subtracting ln(3/2)/2 in the last
  test.
  (c) Assume the finite-place rational Subspace Theorem and the
  three integer vector inequalities of L14098. With a=.906311,
  (b) holds also for Y(N)=N^(1/a). On that band, if log H(N)
  is o(log N), each t has O(H(N)^a) retained pairs (y,d)
  with nonzero numerator. B*_N uses O(H(N)^a) such pairs without
  a lower site cutoff if log H(N)=o(N). [map: odd return S]
status: proved
tier: 0
depends_on: [L13719, L13779, L13797, L15072, L15105]
created: 2026-12-26T19:31:47Z
updated: 2026-12-26T19:31:47Z
---

# theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_proof|_proof]]: Sum signed sources at a moving site, then over the first N
dates. A fixed escaping source eventually satisfies the
duration restrictions and a cyclic one loses its weight.

[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/_index|evidence/]]: Compare the duration counts against forward returns and test
both signs of the increment in the convexity inequality.

***

**One signed sum at a single odd depth detects escape. Any
diverging budget for the number of nonzero terms suffices.
Pairing the last increment with the current ternary row separates
the squared component deficits from the increment energy.**

## Statement

All sites are positive odd integers. Write $Sx$ for the odd part
of $3x+1$. Two sites are in one component if their orbits meet
at possibly different dates. In each component $E$ escaping to
infinity choose a ray $z_{E,j}=S^j z_{E,0}$ for $j\ge0$. Give
$x\in E$ level $\ell(x)=j-i$ if $S^i x=z_{E,j}$. This is unique
since the ray has no repetition. Put
$$
 p(x)=\prod_{i\ge0}\frac{3S^i x}{3S^i x+1},\qquad
 v_{E,q}=\sum_{x\in E,\ \ell(x)=q}\frac{p(x)}x,\qquad
 u_{E,q}=v_{E,q-1}-v_{E,q},\qquad m_E=\sum_{q\in\mathbb Z}u_{E,q}.
$$
The $v_{E,q}$ are finite, $\sum_{E,q}|u_{E,q}|<\infty$ and
$0<m_E\le c=\tfrac12\ln(4/3)$. Changing the ray only shifts
the indices in $E$.

Take independent positive integer gaps $g_i$ of law $2^{-g_i}$.
Use inverses of two in congruences. Set
$$
 \begin{aligned}
 h_i&=\sum_{j=1}^i g_j,& Y_t&=\sum_{i=1}^t3^{i-1}2^{-h_i},\\
 R_t(y)&=3^t\Pr(Y_t\equiv y\bmod 3^t),&
 r_t(y)&=R_t(y)/y,\qquad R_0=1,\\
 a_n(y)&=[y\le3^n](r_{n+1}(y)-r_n(y)),&
 C_L(s)&=\min(L,\max(0,s)).
 \end{aligned}
$$
Use $n\ge0$ and write
$b(t)=0.04824(\log_2 t)^2$, $U_t=(3/2)^t2^{-b(t)}$ for $t\ge1$.

**(a) Pairing.** For fixed integer $k\ge1$ and finite $L\ge1$,
$$
 \lim_{N\to\infty}\sum_{y<U_N}a_{N-1}(y) C_L(r_N(y))^k
 =\sum_{E,q}u_{E,q} C_L(v_{E,q-1})^k
 \ \ge\ \frac{\sum_E m_E^{k+1}}{k+1}.                          \tag{1}
$$
One can sum over all sites. For $k=1$ and $L\ge\sum_{E,q}|u_{E,q}|$ this gives
the clipped bilinear identity
$$
 \lim_{N\to\infty}\sum_y a_{N-1}(y) C_L(r_N(y))
   =\tfrac12\left(\sum_E m_E^2+D\right),\qquad
 D=\lim_{n\to\infty}\sum_y a_n(y)^2 .                           \tag{2}
$$

**(b) Durations.** For fixed integer $k\ge2$, $0\le Y(N)=o(N)$
and any $H(N)\to\infty$, write $I_N=(Y(N),U_N)$. Then
$$
 \begin{aligned}
 \lim_{N\to\infty}\frac1N\sum_y C_1(r_N(y))^k
 &=\lim_{N\to\infty}\frac1N\sum_{y\in I_N} C_1(r_N(y))^k\\
 &=\lim_{N\to\infty}\frac1N\sum_{y\in I_N} C_1(F_N(y))^k
 =\sum_E m_E^k.                                                  \tag{3}
 \end{aligned}
$$
Here $N_{t,d}(y)$ counts lists of $t$ positive gaps with
$h_t=d$ and $Y_t\equiv y\bmod 3^t$. Set $N_{0,d}(y)=[d=0]$.
For integers $t\ge1$ and $d\ge0$ put
$$
 w=\frac{2^d y}{3^t},\qquad
 B_{t,d}(y)=\frac{N_{t,d}(y)-\tfrac13\sum_{0\le j<d}N_{t-1,j}(y)}w .
$$
Take the signed sum before clipping,
$$
 F_N(y)=
 \sum_{\substack{1\le t\le N,\ y<(3/2)^t\\
                 d\ge t+b(t),\ 1\le w\le H(N)}} B_{t,d}(y).      \tag{4}
$$

**One depth.** Keep just $t=N$ in (4), tightening the upper
cutoff on $y$ to $U_N$. More explicitly, on all sites set
$$
 B_N^*(y)=[y<U_N]
 \sum_{\substack{d\ge N+b(N)\\1\le 2^d y/3^N\le H(N)}} B_{N,d}(y).
$$
There is no lower cutoff on $y$. For $H(N)\ge1$ at most
$4H(N)$ pairs $(y,d)$ contribute. With counting measure on
the positive odds,
$$
 \|B_N^*-a_{N-1}\|_1\to0,\qquad
             \lim_{N\to\infty}\sum_y B_N^*(y)=\sum_E m_E.       \tag{4a}
$$
The signed sum has no divisor. One can also replace $a_{N-1}$
in (1) and (2) by $B_N^*$.

**First moments on the band.** For the same $I_N$ as in (3),
$$
 \begin{aligned}
 \lim_{N\to\infty}\frac1N\sum_{y\in I_N}F_N(y)
 &=\lim_{N\to\infty}\frac1N\sum_{y\in I_N}C_1(F_N(y))\\
 &=\lim_{N\to\infty}\left(\frac1N\sum_{y\in I_N}C_1(r_N(y))
                  -\frac{\ln(3/2)}2\right)=\sum_E m_E.           \tag{4b}
 \end{aligned}
$$
The scalar tests (1) to (3), the signed sum in (4a) and
the three limits in (4b) each vanish
exactly when no positive orbit escapes.

**(c) Removing more low sites.** Assume the finite-place rational
Subspace Theorem and the three integer vector inequalities used
by L15072. With $a=0.906311$ one may take $Y(N)=N^{1/a}$ in
(3) and (4b). On this band, if $\log H(N)=o(\log N)$, each depth $t$
has $O(H(N)^a)$ retained pairs $(y,d)$ with nonzero numerator
in (4). For (4a) the bound $O(H(N)^a)$ holds without a
lower site cutoff whenever $\log H(N)=o(N)$.

## What it says

If $d_E$ is the relative density of $E$ among the odds, then
(7) in the proof identifies $m_E$ as the deficit
$$
 m_E=c d_E-\sum_{y\in E}\frac{\lim_t R_t(y)}{y(3y+1)} .
$$
The last increment may be negative. Formula (1) uses the value
after the change, so convexity gives a lower bound for the whole
sum. In (2) the squared increments account for the entire excess
over half the sum of squared component masses. These masses
include the product discount.

For example take $H(N)=\exp(\sqrt{\ln N})$ in (c). Only
$N^{1+o(1)}$ pairs with nonzero numerator, counted across
depths, can contribute to (4). This is a bound on the size
of the support.

At one depth the test (4a) needs no averaging, clipping or
background correction. The uncorrected row in (4b) includes
the density at the first depth where the site enters the sum.
This contributes $\ln(3/2)/2$ even when every orbit cycles.

## What it does not give

The support bound gives no algorithm of comparable running
time for finding all contributing pairs. The upper estimate
needed to force a zero limit remains open. The escape tests
allow additional cycles, even with positive basin density.
The first moment in (4b) needs its upper cutoff. For fixed
$N$ the sum of $C_1(r_N(y))$ over all odd sites diverges
by periodicity and positive mean of $R_N$ on the odds.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797]]
detects escape by a scalar deficit in a weighted sum at integer
sites. The proof of
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
already computes $D$ by merging signed sources. Here the second
factor in (2) clips the current density divided by height. It gives
the additional term from masses of whole components. Formula
(4) retains the durations in the signed sources. The input
truncation in L15105 cuts by starting integer. Formula (4a)
cuts by $2^d y/3^N$ and total duration at the output.

[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|L15320(3)]]
centers a harmonic sum over a full ternary period for binary
words of fixed length with varying odd count. Its uncentered
expectation has increment background $\ln(3)/2$. In (4b)
the odd depth is fixed and the upper site cutoff has logarithm
$N\ln(3/2)+o(N)$.
[[theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/_index|L15527(3)]]
uses positive weights at a fixed shortcut date with half the
departures odd. Its zeroth moment gives cyclic density. Here
(4a) uses a signed difference over varying durations and
recovers the sum of discounted deficits on escape.

[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_index|L15516]]
and [[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|L15517]]
group reciprocal weights by odd return labels and period
lists, with a variable bound on the input height.
[[theory/models_computation/tao_power_rate/L15482_positive_changes_on_a_delayed_path/_index|L15482]]
and [[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_index|L15483]]
use reciprocal masses at fixed shortcut dates. Their cyclic
terms and component densities differ from the discounted
quantities at fixed odd depth here.

**The search behind "new".** The ledger and related theory
pages were checked for ternary densities, discounted sources,
odd levels, harmonic endpoint energy and adjacent rows. No
literature priority claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied argument
proposed the clipped pairing and a duration restriction. A
separate critical reading of that text reported corrections.
Independence of that reader from the writer and the card author
is unestablished. The card author rederived both tests from
the summable sources below, including the clipped bilinear
identity and the cutoff in (c). A second reading of the
derivation suggested the one-depth test and the first-moment
correction. The card author derived (4a) and (4b) below from
the same sources and the ternary density law. The source and
image estimates are used at their recorded standing. No formal
proof or independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797, proof (1) to (5)]]
gives the duration arrays, absolute summability, path discounts
and positive component masses.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(b)]]
controls the entry values in square norm and gives first-norm
convergence on the ternary integers for (4b).
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105]]
identifies the signed row and its square limit.
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a)]]
bounds the number of even departures from below.
Only (c) uses
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]],
with its finite-place rational Subspace Theorem input and
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|the three vector inequalities of L14098]].
It bounds both visits to a short interval and the number of
image and count pairs.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_proof|proof]]
with attention to the index $N-1$ in (1), the first depth
included at fixed $y$ and the ratio $w$ of each transported
source. The [[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/_index|finite checks]]
compare duration counts with forward transport. From the
repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/evidence/main.py
```

## Roadmap

For [[theory/spine_potential/L529_no_divergent_orbit/_index|L529 on escape]]
it suffices to give a subsequence along which the signed
sum in (4a) tends to zero for one choice of $H(N)\to\infty$.
It also suffices to bound the lower limit in (1) from above by zero
for $k=L=1$, or to obtain $o(N)$ along some subsequence for
the last sum before division in (3) with $k=2$.
