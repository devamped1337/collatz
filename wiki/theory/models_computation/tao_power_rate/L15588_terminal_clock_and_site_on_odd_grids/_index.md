---
name: theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids
desc: |
  After q odd returns on one prescribed numerator class, the
  time and final site have a joint approximation with sharp
  uniform error of order one over the square root of q.
  A moving cutoff changes the weights of orbit components.
tags: []
sources: []
id: L15588
statement: |
  Use binary logs. On positive rationals of odd numerator and
  odd denominator let g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x) and
  G_q(x)=sum_(0<=i<q) g(S^i x). For q a positive integer put
  p_q(h)=2^(-h) binom(h-1,q-1) for h>=q, zero otherwise.
  Use the left-continuous real density f of L13786. For any
  positive odd B, any a modulo B and integers k>=0,d let
  X_(k,d) consist of x>0 with B 3^k x odd integral congruent
  to 2^(-d) a modulo B. No reduction is required.
  There is an absolute delta>0. As q tends to infinity, take
  x uniform on X_(q,0) in the interval specified below.
  (a) On any interval in [0,2^(delta q)] of length at least
  2^(-delta q), Pr(G_q=h,S^q x=y) equals 2 p_q(h) f(y)
  with summed absolute error O(q^(-1/2)) over all integers h
  and y in X_(0,h).
  (b) On (0,X/3^q] with X>=3^q 2^(-delta q), the same estimate
  holds on replacing f(y) when w_h=X 2^(-h)>1 by the indicator
  of 0<y<=w_h divided by w_h. Both errors are uniform in all
  choices including B,a and both orders are optimal uniformly.
  (c) In (b) at B=1 let C(y) be the component of y under
  T(2u)=u, T(2u+1)=3u+2, identifying integers whose paths meet
  at possibly unequal dates. Let D be the natural component
  probabilities from L14130, Pi the component law under masses
  2 f(y) on the positive odds. The joint law of G_q and C(S^q x)
  equals p_q(h) times D for h<log X and p_q(h) times Pi for
  h>=log X, with summed absolute error o(1) uniformly in X.
  The component marginal differs in first norm by o(1) from
  Phi(lambda) D + (1-Phi(lambda)) Pi where Phi is the standard
  normal distribution function and lambda=(log X-2q)/sqrt(2q).
  [map: odd returns on positive odd rationals]
status: proved
tier: 0
depends_on: [L13786, L14130]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof|_proof]]: Keep the duration when comparing initial densities, sum
over long gaps on one grid, then stop at the first width
at most one and control the variation of the stopped clock.

[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/_index|evidence/]]: Compare reduced odd returns to inverse intervals and
test the time primitive, scaled numerator grids and
coupling of compositions at the width cutoff.

***

**The duration of a fixed number of odd returns selects the
grid on which to sample the terminal density. A large enough
initial interval changes that density to a uniform one.**
The change occurs when the initial width, multiplied by
the slope of the observed word, passes one.

## Statement

Write $\log=\log_2$. On positive rationals with odd numerator
and denominator let
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 G_q(x)=\sum_{i=0}^{q-1}g(S^i x).
$$
Let $p_q(h)=2^{-h}\binom{h-1}{q-1}$ for integers $h\ge q\ge1$,
zero at earlier times. Use the left-continuous density $f$ of
$\sum_{i\ge1}3^{i-1}2^{-H_i}$, where $H_i$ is the sum of
the first $i$ independent gaps of probabilities $2^{-g}$,
$g=1,2,\ldots$.

For any odd integer $B>0$ and residue $a\bmod B$ use the grids
$$
 \mathcal X_{k,d}=\{x>0:B3^kx\text{ odd integral},
                     \ B3^kx\equiv 2^{-d}a\bmod B\}
 \qquad (k\ge0,\ d\in\mathbb Z)
$$
with integral $k$. Factors of three in $B$ and cancellation
in the displayed fractions are allowed. Take $q\to\infty$.
There is an absolute $\delta>0$ for the following statements.
The bounds are uniform even when $B,a$ and the interval vary
with $q$.

**(a) Bounded initial range.** Take $x$ uniform on
$\mathcal X_{q,0}\cap I$ for any interval
$I\subset[0,2^{\delta q}]$ of length at least $2^{-\delta q}$.
Then
$$
 \sum_{h\in\mathbb Z}\ \sum_{y\in\mathcal X_{0,h}}
 \left|\Pr(G_q(x)=h,S^q x=y)-2p_q(h)f(y)\right|
 \ll q^{-1/2}.
$$
All actual pairs lie on these grids. For $B=1$ the comparison
is a product of probabilities. In general even the total of
the comparison weights at $h$ can differ from $p_q(h)$.

**(b) Moving upper endpoint.** Take $x$ uniform on
$\mathcal X_{q,0}\cap(0,X/3^q]$ for any real
$X\ge3^q2^{-\delta q}$. The same summed error bound holds
with $f(y)$ replaced by
$$
 F_h(y)=
 \begin{cases}
 {\bf1}_{0<y\le w_h}/w_h,&w_h=X2^{-h}>1,\\
 f(y),&w_h\le1.
 \end{cases}
$$
In both (a) and (b) the supremum of the summed error over
the permitted choices is $\asymp q^{-1/2}$.

**(c) Component probabilities.** In (b) take $B=1$, so the
initial numerator is uniform on the positive odds through
$X$ and the final value is an odd integer. Under the shortcut
$T(2u)=u$, $T(2u+1)=3u+2$, write $C(y)$ for the component
of $y$, identifying positive integers whose paths meet at
any dates. Let $D$ be the law of the component under natural
density, and $\Pi$ its law under masses $2f(y)$ on the
positive odd integers. Uniformly over $X$ as above,
$$
 \Pr(G_q(x)=h,C(S^q x)=c)
 =p_q(h)\big({\bf1}_{h<\log X}D(c)+{\bf1}_{h\ge\log X}\Pi(c)\big)
       +o_{\ell^1(h,c)}(1).
$$
Consequently, writing $\Phi$ for the standard normal distribution
function and $\lambda=(\log X-2q)/\sqrt{2q}$,
$$
 \mathcal L(C(S^q x))
 =\Phi(\lambda)D+(1-\Phi(\lambda))\Pi+o_{\ell^1}(1).
$$
This last approximation has qualitative error. The two
probabilities could agree, in particular if every positive
integer reaches one.

## Comparison

[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
samples the terminal density with arbitrary odd denominator
for smooth enough initial densities, summing over the clock.
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof|L13810, Sections 1 to 3]]
keeps the clock in a comparison at successive powers of
three. Its signed time differences are used there to
study entry to the cycle of one.
[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_proof|L14330, Sections 1 and 2]]
keeps prescribed trits and compares with a shorter experiment
on actual sites. The result here gives explicit joint
weights for every odd denominator and residue, with the
optimal uniform order and a change of law at the width cutoff.

The conditioning differs from
[[theory/models_computation/tao_power_rate/L15464_predicting_the_fair_inverse_bits/_index|L15464]],
which averages over readings of a stationary real and ternary
pair. Here the numerator class can be chosen in advance even
when its probability among all classes is arbitrarily small.
The result concerns a prescribed return number. A first
entrance to a target can occur on a different clock.

[[theory/models_computation/tao_power_rate/L13859_forgetting_on_a_rational_grid/_index|L13859]]
and [[theory/models_computation/tao_power_rate/L13860_simultaneous_forgetting_on_a_rational_grid/_index|L13860]]
compare different sampling windows on rational grids under
the Subspace Theorem. Their comparison includes later paths.
Here we use the explicit terminal law at one return depth.
The comparison covers the nearby proofs on grids and
integer sampling and the claim registers. No external
priority is claimed.

## What it does not give

The lower example varies the denominator. It does not give
a matching lower bound for each fixed denominator. Part (c)
gives no rate. An absolute error for the full distribution
need not control the clock conditional on a single terminal
site of very small mass.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied proof
derives the time primitive and the first crossing argument.
A separate derivation for a fixed initial interval obtained
a qualitative Gaussian approximation on prescribed classes.
The earlier reports do not establish the separation of all
source readers from the writers. The card author derived
the word lifts, grid and cutoff estimates from the supplied
proof and applied the two cited results at their stated
standing. Two readers using the GPT-6.3 Astra model worked
independently of the source writers and card author. One
checked the two terminal laws. The other read the source,
all three parts here and the uses of both inputs, and
supplied the comparison of row totals at fixed duration.
Neither reading establishes a higher tier. No formal proof
or independent verification record is filed.

The two inputs are used at tier 0. L13786 gives the real
frequency estimate, convergence to the pointwise stationary
density, its bounds and its normalization on the odd grid.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the natural component probabilities for (c). The
other comparisons record related arguments.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof|proof]],
check the preserved numerator congruence after a gap and the
single count of each scaled numerator in the tail. At the
cutoff check the subtraction of bad mass and the variation
of the clock **after** summing over stopping times.

The [[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/_index|finite checks]]
test these arithmetic identities and the composition coupling.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/main.py
~~~

## Roadmap

A separate estimate for a rare terminal site would need
to control the error relative to its mass.
