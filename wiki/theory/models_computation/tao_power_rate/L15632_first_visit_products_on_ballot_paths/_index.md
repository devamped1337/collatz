---
name: theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths
desc: |
  With one first-visit date and one exact ballot
  height, reciprocal weights retain the limiting
  product law. The error also sums over either
  coordinate. No arrival-time moment is assumed.
tags: []
sources: []
id: L15632
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2. Write J_t for odd
  departures before t, D_t=2J_t-t, M_t=max_(0<=i<=t) D_i,
  tau(x) for first visit to one including zero, infinity
  on a miss. On visitors set Q(x)=x 3^(J_tau(x)) 2^(-tau(x)).
  Let mu be the weak limit on [0,1] of the sum of unit
  atoms at Q(x) over visitors through X divided by X.
  For integers t,h>=0 let V_(h,t) sum mass 1/x at Q(x)
  for tau(x)=t, M_t=0, D_t=-h. Put g=ln(4/3)/2,
  P_t(h)=2^(-t)(binom(t,(t-h)/2)-binom(t,(t-h)/2-1)),
  with invalid indices zero. Let e_(h,t) be the norm of
  V_(h,t)-g P_t(h) mu testing against functions with both
  supremum norm and Lipschitz constant at most one.
  Then (t+h^2)e_(h,t) tends to zero as t+h^2 tends to
  infinity, sum_t e_(h,t) tends to zero as h tends to
  infinity, and sqrt(t) sum_h e_(h,t) tends to zero as
  t tends to infinity. For t=h mod 2 and h/sqrt(t) tending
  to v>0 finite as t tends to infinity, t V_(h,t) tends
  in this norm to 4g v phi(v) mu with phi the standard
  normal density. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856, L13863, L15631]
created: 2026-12-26T22:59:32Z
updated: 2026-12-26T22:59:32Z
---

# theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/_proof|_proof]]: Keep the first-visit product in the signed
recursion. An exact relation between the excess
and the date controls arbitrarily late visits.

[[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence/_index|evidence/]]: Enumerate first visits to one and compare four
product tests against the signed recursion with
exact rational arithmetic.

***

**The first visit to one can be specified simultaneously
by its exact date and a ballot height while retaining
the distribution of the product along the path.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Write $J_t$ for the number of odd departures before $t$,
$D_t=2J_t-t$, $M_t=\max_{0\le i\le t}D_i$, and $\tau(x)$
for first visit to one, including zero and taking
infinity on a miss. Let $V$ be the visitors, of natural
density $\rho$. For $x\in V$ set
$$
     Q(x)=x3^{J_{\tau(x)}(x)}2^{-\tau(x)},\qquad
     \mu=\lim_{X\to\infty}\frac1X
               \sum_{\substack{x\le X\\x\in V}}\delta_{Q(x)}
$$
with weak limit on $[0,1]$ of total mass $\rho$.
Put $g=\ln(4/3)/2$. For integers $t,h\ge0$ define
$$
 \begin{aligned}
     P_t(h)&=2^{-t}\left(\binom t{(t-h)/2}
                            -\binom t{(t-h)/2-1}\right),\\
     V_{h,t}&=\sum_{\substack{\tau(x)=t\\M_t(x)=0,\ D_t(x)=-h}}
                          \frac{\delta_{Q(x)}}x,\\
     e_{h,t}&=\|V_{h,t}-gP_t(h)\mu\|_{\rm BL}.
 \end{aligned}
$$
The kernel is zero for negative dates or heights, and
binomial coefficients with invalid indices are zero.
The bounded Lipschitz norm takes the supremum of the
absolute integral against functions with supremum norm
and Lipschitz constant both at most one. Then
$$
 \begin{aligned}
 (t+h^2)e_{h,t}&\longrightarrow0 &&(t+h^2\to\infty),\\
 \sum_{t\ge0}e_{h,t}&\longrightarrow0 &&(h\to\infty),\\
 \sqrt t\sum_{h\ge0}e_{h,t}&\longrightarrow0 &&(t\to\infty).
 \end{aligned}                                                \tag{1}
$$
In particular if $t\equiv h\bmod2$, $t\to\infty$,
$h/\sqrt t\to v\in(0,\infty)$, then
$tV_{h,t}\to4gv\phi(v)\mu$ in this norm, with $\phi$
the standard normal density.

## What it says

Just one sequence of finite sums recovers the basin
density. As $h\to\infty$ through integers,
$$
 \frac{h^2}{4g\phi(1)}
   \sum_{\substack{M_{h^2}(x)=0,\ D_{h^2}(x)=-h\\
                  T^{h^2}x=1,\ T^{h^2-2}x\ne1}}\frac1x
         \longrightarrow\rho .
$$
The two summed errors also allow arbitrary subsets
of dates at one height or of heights at one date.

## What it does not give

The estimate does not give a relative error at fixed
height, a power rate for (1), or a lower bound forcing
$\rho=1$. The product convergence cannot hold in total
variation since each row is finite and $\mu$ is atomless.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
fixes the odd count in its reciprocal limit.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives exact dates on initial intervals without this barrier.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
includes later visits in its ballot sums. The first
visit restriction here requires removing the odd
predecessor of two in the signed recursion.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library cards were searched for
first visit at an exact time, first-visit product,
ballot, killed walk, $P_t(h)$, and $D_t=2J_t-t$.
The comparison concerns this corpus. No outside
search was made.

## Standing

Proved, tier 0. The card author (GPT-6) developed
the product recursion and derived the three errors
including domination without a moment assumption.
A separate reader (GPT-6), independent of the author,
checked the source argument, including the trit test,
normalization, and summation over dates. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]]
retains the maximum, excess, and site in the trit estimate.
[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]]
gives the natural product law, absence of atoms, and
the positive lower bound on the products.
[[theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/_index|L15631]]
supplies the killed walk convolution method and shifted
kernel estimate in its proof. The author checked the
first two tier 0 statements and took their proofs as
given, and derived the kernel argument of the third.

## How to verify

In the [proof](_proof.md) check the two terms at $y=2$,
the domain of the shifted kernel in (6), and the
summation bounds before passing through the series.
The [[theory/models_computation/tao_power_rate/L15632_first_visit_products_on_ballot_paths/evidence/_index|finite checks]]
compare first visits with the convolution for four
product tests.

## Roadmap

The three limits are proved. The size of a possible
rate depends on the time remaining after the tilted
minimum.
