---
name: theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance
desc: |
  At degree d, a fixed positive excess over d plus
  the limiting correction allows about d squared
  divided by ln d bits of offsets. Real size and
  ternary denominator have separate cutoffs.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), 737–748, finite-place rational Subspace Theorem on p. 741"
id: L15789
statement: |
  Assume the finite-place rational Subspace Theorem
  at infinity, two and three as in L15788. Use T(2u)=u,
  T(2u+1)=3u+2 on Z_2 with x Haar, J_t the odd count
  before t. For positive integral d and r in Z[1/3]
  put L(d,r)=lim_t E abs(d+J_t(3^d x+r)-J_t(x)) and
  kappa=lim_d (L(d,0)-d). Write theta=log_2 3 and
  gamma=1-theta/2. Fix 0<eta<1/3. Take 0<xi<=1 and
  define lambda>0 by d exp(-lambda)/(2 sqrt(pi)
  lambda^(3/2))=xi, n=d^2/lambda. Suppose
  lambda<=d^(1/3-eta). As d tends to infinity, the
  binary log number of r with L(d,r)<=d+kappa+xi,
  abs(r)<=2^h and 3^b r integral is
  min(h,gamma n)+theta min(b,n/2)+o(n/lambda)
  uniformly in such xi, real h>=0 and integral b>=0.
  Either cutoff may be infinite, omitting that test.
  For any fixed xi>0 and no cutoffs the binary log
  count is d^2/(ln d-(3/2)ln ln d-ln(2 sqrt(pi) xi)
  +o(1)). Restricting to integer offsets or to [0,1)
  multiplies the numerator by gamma or theta/2
  respectively. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15788]
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_proof|_proof]]: Locate offsets by their own heights. A short distance
forces some words to use few moves. On a common word,
read the real and ternary coordinates backwards through
the intervals of equal counts and parities.

[[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/_index|evidence/]]: Count the unused sign extensions and check the two
residue computations for affine inputs with denominator
dividing nine, including idle runs at the final date.

***

**For an affine map of large positive degree, a fixed
positive allowance above the limiting excess gives a
count with a second term.** Its dependence on the
allowance appears inside a logarithm.

## Statement

Assume the finite-place rational Subspace Theorem at
infinity, two and three as in
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_index|L15788]].
Use $T(2u)=u$, $T(2u+1)=3u+2$ on $\mathbb Z_2$, with $x$
distributed by Haar probability and $J_t$ counting odd
departures before date $t$. For positive integers $d$
and offsets $r\in\mathbb Z[1/3]$ put
$$
 \begin{split}
 D_t&=d+J_t(3^dx+r)-J_t(x),\qquad L_t=\mathbb E|D_t|,\\
 L(d,r)&=\lim_{t\to\infty}L_t,\qquad
 \kappa=\lim_{d\to\infty}(L(d,0)-d).
 \end{split}
$$
These limits exist and $\kappa\ge1$ by L15788.
Write $\theta=\log_2 3$, $\gamma=1-\theta/2$ and
$$
 \mathcal B_{d,\xi}
   =\{r\in\mathbb Z[1/3]:L(d,r)\le d+\kappa+\xi\}.
$$

**(a) Separate cutoffs.** Fix $0<\eta<1/3$. Allow
$0<\xi\le1$ to depend on $d$. Define $\lambda>0$ and
$n$ by
$$
 \frac{d e^{-\lambda}}{2\sqrt\pi\,\lambda^{3/2}}=\xi,
 \qquad n=\frac{d^2}{\lambda}.
$$
Suppose $\lambda\le d^{1/3-\eta}$. As $d\to\infty$,
$$
 \begin{split}
 &\log_2\#\{r\in\mathcal B_{d,\xi}:
                    |r|\le2^h,\ 3^b r\in\mathbb Z\}\\
 &\qquad=\min(h,\gamma n)+\theta\min(b,n/2)+o(n/\lambda)
 \end{split}                                                   \tag{1}
$$
uniformly in such $\xi$, real $h\ge0$ and integral $b\ge0$.
Either or both bounds may be infinite, in which case
the corresponding tests are omitted.

**(b) Fixed allowance.** For any fixed $\xi>0$,
$$
 \log_2\#\mathcal B_{d,\xi}
  =\frac{d^2}{\ln d-\tfrac32\ln\ln d-\ln(2\sqrt\pi\,\xi)+o(1)}.
                                                               \tag{2}
$$
For $\mathcal B_{d,\xi}\cap\mathbb Z$ multiply the
numerator by $\gamma$. For $\mathcal B_{d,\xi}\cap[0,1)$
multiply it by $\theta/2$.

## What it says

Without cutoffs the two contributions in (1) add to
$n$. At a fixed allowance the leading term is
$d^2/\ln d$. The error in (1) is small enough to
distinguish any two different fixed positive allowances
in (2).

## What it does not give

The error is additive in the log count. It can exceed
the displayed main term for a small box. We obtain
neither the count at $\xi=0$ nor a sharp lower bound
for the distance of each offset. A distinguished integer
input need not behave like a fair binary input.

## Comparison

[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
counts offsets at degree divided by radius tending to
$u\le1$. At radius $d+\kappa+\xi$ with fixed $\xi>0$
we have $u=1$, so its $s(1)=0$ gives only $o(d^2)$ for
the logarithm. Here the cost of describing the offsets
is controlled even when the relevant words have very
small probability.
[[theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/_index|L14685(b)]]
bounds the excess by a constant for a range of integer
offsets with binary log size of order $d$.

## Standing

Proved at tier 0, recorded by Plasma AI. The card author
(GPT-6) reconstructed the count from a working proof
on counting a degree slice and a written check of the
implication from the first tie estimates. That check
covered localization, the stopped walk, the common
word and the two backward counts. It assumed the
estimates themselves. The source records do not
establish the reader's model or independence. The
proof here uses a fixed slack before taking a limit
and bounds visits under a tilt at a deterministic move
count. No independent verification record is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the degree slice count
through the inversion for fixed allowance from the working
proofs at the stated inputs.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_index|L15788(a,c,d)]]
gives the limiting correction, the upper bound in a
box and both localization estimates at tier 0.
Its [[theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/_proof|proof (7) and (14)]]
supplies the move bound and the one-sided residual at
each group's deadline. These are used as given. The
localization estimates use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier on printed page 741.
The library checked the statement against the page
image. We inherit the premise through L15788(d), with
no effective threshold assumed.
L15406 and L14685 are comparisons.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_proof|proof]]
check the subtraction in (5) before comparing with the
deterministic count in (6). Keep unused signs until
after (9). The [[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/_index|finite checks]]
test the stopping loss, idle runs and decoding.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/evidence/main.py
~~~

## Roadmap

Determine the size of the degree slice at the exact
threshold $d+\kappa$.
