---
name: theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials
desc: |
  For a fixed real polynomial on an escaping shortcut
  orbit, almost every vector dilation gives the Poisson
  pair count in dimension at least two. Averaging one
  coefficient also gives a scalar result.
tags: []
sources: []
id: L15810
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the positive integers. On any
  unbounded orbit x_i put X_i=x_{f(i)} for a prescribed injection
  of nonnegative dates with max_{i<n} f(i)=O(n^(1+delta)),
  0<=delta<1/5000. Put g=1/10000-delta/2.
  Choose frequencies for dimension r in either case.
  (a) For r>=2 fix a nonconstant real polynomial P and a
  bounded real array c_ij. Put y_ij=P(X_i)-P(X_j)+c_ij.
  (b) For r>=1 first fix an integer k>=1 and any real array
  v_ij. For Lebesgue almost every real u take
  y_ij=u(X_i^k-X_j^k)+v_ij.
  After the frequencies, hence after u in (b), fix any mask
  of ordered pairs i!=j, translations t_ij and a corner z in
  the r-dimensional unit torus. Keep these data fixed across
  prefixes. For each such choice the following holds for
  Lebesgue almost every alpha in R^r. The exceptional set
  may depend on the choice.
  For intervals I,J in [0,1] let U_n consist of masked pairs
  with 0<=i,j<n, i/n in I, j/n in J. For every 0<=b<g
  allowing this mask, the count in U_n with alpha y_ij+t_ij
  mod one in B equals V #U_n + o(V n^2), uniformly in I,J
  and axis-parallel boxes B starting at z in any coordinate
  orientations, of volume V>=n^(-1-b). In (a), for each
  0<=h<g this applies to boxes with shortest side at least
  n^(-(1+h)/2). In (b) there is no further side restriction.
  Require |y_ij|>=lambda on the mask for some fixed lambda>0.
  Drop this condition in (a) if deg P>=2 or all c_ij=0, in
  (b) if k>=2, b(r-1)<1, or v_ij=R(X_i)-R(X_j) for a
  prescribed real polynomial R.
  Under the same frequency and mask conditions, for every
  s>0 the count in U_n with alpha y_ij+t_ij at sup distance
  less than s n^(-(1+b)/r) from the nearest integer vector
  equals (2s)^r #U_n/n^(1+b) + o(n^(1-b)) uniformly in I,J.
  In (a) for each fixed b and prescribed compact torus set F
  of upper box dimension less than r(g-b)/(1+b), this last
  error is uniform on adding a common shift from F to all
  t_ij. The exceptional set may depend on b and F.
  Countably many prescribed data sets can share the sets
  of full measure in the indicated order. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15808]
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/_proof|_proof]]: Bound the energy of rounded values. Compare nearby
real frequencies in Fourier blocks or average over
one coefficient before selecting the multiplier.

[[theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence/_index|evidence/]]: Check rounding, reciprocal gaps, parallel labels,
coefficient intervals and the strict cutoff for
small frequencies.

***

**On any unbounded shortcut orbit, each fixed nonconstant
real polynomial gives the Poisson pair count after almost
every vector dilation in dimension at least two.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Take any
unbounded orbit $x_i$. Prescribe distinct nonnegative dates
$f(i)$ for $i\ge0$ and put $X_i=x_{f(i)}$, where
$$
 \max_{i<n} f(i)=O(n^{1+\delta}),\qquad
 0\le\delta<1/5000,\qquad g=1/10000-\delta/2 .
$$
Choose the real frequencies $y_{ij}$ as in (a) or (b) below.
Then fix a subset of the ordered pairs $i\ne j$ of
nonnegative indices, called the mask. Write $U_n$ for the
pairs in it with $i,j<n$, $i/n\in I$, and $j/n\in J$, for
intervals $I,J\subseteq[0,1]$. Fix translations $t_{ij}$ and
a corner $z$ in the unit torus $\mathbb T^r=(\mathbb R/\mathbb Z)^r$.
Keep these data fixed across prefixes and independent of
the multiplier $\alpha$.

For each such choice the following holds for Lebesgue
almost every $\alpha\in\mathbb R^r$. At every $0\le b<g$
for which the mask is allowed, the count is
$$
 \#\{(i,j)\in U_n:\alpha y_{ij}+t_{ij}\in B\bmod1\}
          = V\#U_n+o(Vn^2).                                    \tag{1}
$$
For each allowed choice of exponents the error is uniform in
$I,J$ and axis-parallel boxes $B$ of volume $V\ge n^{-1-b}$
starting at $z$ in any coordinate orientations. Each side
is a circular interval of length at most one. A side of
length one is the full circle.

### (a) Each fixed polynomial

Let $r\ge2$. Prescribe a nonconstant real polynomial $P$ and
a bounded array of real numbers $c_{ij}$. Use
$$
            y_{ij}=P(X_i)-P(X_j)+c_{ij}.
$$
For each fixed $0\le h<g$, (1) applies to boxes with shortest
side at least $n^{-(1+h)/2}$. Require $|y_{ij}|\ge\lambda$
on the mask for some fixed $\lambda>0$. Drop this cutoff
if $\deg P\ge2$ or if all $c_{ij}=0$.

### (b) Almost every value of one coefficient

Let $r\ge1$. Fix a positive integer $k$ and an arbitrary array
of real numbers $v_{ij}$, with no size restriction. Use
$$
            y_{ij}=u(X_i^k-X_j^k)+v_{ij}.
$$
For Lebesgue almost every real $u$, one may then choose
any mask with $|y_{ij}|\ge\lambda$ for some fixed
$\lambda>0$, any translations and any corner. For each
choice (1) holds for almost every $\alpha$, with only the
volume restriction on the boxes. The exceptional set of
multipliers may depend on $u$ and these later choices.

The cutoff can be dropped if any of the following holds.

- $k\ge2$.
- $b(r-1)<1$, including all allowed scales in dimensions one and two.
- $v_{ij}=R(X_i)-R(X_j)$ for a prescribed real polynomial $R$.

### Cubes in both parts

With the same frequency and mask conditions, for every $s>0$
the count of pairs in $U_n$ satisfying
$$
             \|\alpha y_{ij}+t_{ij}\|_\infty<s n^{-(1+b)/r}
$$
is
$$
              \frac{(2s)^r}{n^{1+b}}\#U_n+o(n^{1-b}),          \tag{2}
$$
uniformly in $I,J$. The norm denotes distance to the nearest
integer vector in the supremum norm. For the full mask the
answer is $((2s)^r|I|\,|J|+o(1))n^{1-b}$.

In (a) fix $b$ and prescribe a compact set $F\subseteq\mathbb T^r$
of upper box dimension less than $r(g-b)/(1+b)$. Then (2)
holds uniformly on adding any common shift from $F$ to all
$t_{ij}$. The exceptional set may depend on $b$ and $F$.
The upper box dimension is the limit superior of
$\log N_F(a)/\log(1/a)$ as $a\downarrow0$, where $N_F(a)$
is the least number of sup balls of radius $a$ covering $F$.

One can take common sets of full measure for any countable
list of prescribed data, respecting the order of choices in (b).

## What it says

For example, take $f(i)=i$, $P(X)=X^2+\sqrt2 X$, and $r=2$.
With all pairs of distinct indices and no shifts, (2) gives
$(4s^2+o(1))n$ at radius $s/\sqrt n$. Part (b) allows one
to fix all but one nonconstant coefficient of a polynomial.
Even in one dimension one can add an arbitrary array of
errors inside the dilation before choosing that coefficient.

## What it does not give

The exceptional set in (a) may depend on the polynomial.
For $\alpha_1\ne0$, choosing $P(X)=X/\alpha_1$ after seeing
the multiplier forces the first coordinate to vanish modulo
one for every unshifted difference. At $b=0$ partition the
remaining coordinates into $O_{r,s}(n^{(r-1)/r})$ boxes of
diameter below $s n^{-1/r}$ in sup norm. Squaring their
populations, summing, and removing the diagonal gives
$\gg_{r,s} n^{1+1/r}$ pairs by Cauchy-Schwarz.

The error in (1) is measured against the full sample scale
even for a sparse mask. The pair count does not establish a
Poisson point process or decide whether any orbit escapes.

## What was on file and what is new

The local comparison covered the register under pair
correlations, real polynomials and additive energy.
[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] bounds exact equal sums. [[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_index|L15809]] gives pair counts
for rational polynomials in every dimension. It also
covers $P=aQ+c$ with $Q$ a nonconstant rational polynomial,
$a,c$ real, $a\ne0$, and no inner errors. The constant
cancels and scaling $\alpha$ by $a$ preserves null sets.
Its proof handles integer frequencies on fixed masks with
box tests and sample rectangles.

For general real coefficients we need control of
differences in unit intervals. In (a) two active Fourier
coordinates force parallel integer labels for nearby
products at large frequencies. In (b) averaging one
coefficient controls even one active coordinate in the
presence of arbitrary prescribed inner offsets.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
rounding step, cutoff conditions and order of exceptional sets
in the initial draft independently of the writers and the card
author. The card author checked the derivation and is
responsible for the final text.

**Dependency roles.** The [proof](_proof.md) adapts the
first fixed-polynomial row of [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] to rounded values in (a)
and uses that row directly on integer powers in (b).
The proof repeats the one-coordinate trace argument of
[[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_index|L15809]] and adapts its grid of box and prefix tests. No
estimate from that claim is needed as an input.

## How to verify

Check the scale of the rounding error, the contribution of
modes supported on one coordinate, and the order of the two
exceptional sets. For small frequencies in (b), check the
sum over the ranks of the sampled integers. From the
repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the finite
checks. They test proof steps on finite data and supply
no instance of an unbounded orbit.

## Roadmap

No mathematical obligation remains for this statement.
