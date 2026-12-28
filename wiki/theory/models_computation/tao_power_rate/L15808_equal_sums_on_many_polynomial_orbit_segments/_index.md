---
name: theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments
desc: |
  Bound the number of equal sums after applying a real
  polynomial to distinct sites from many shortcut segments.
  The exponent is explicit and allows varying coefficients
  of bounded degree or a retained sample.
tags: []
sources: []
id: L15808
statement: |
  Let T(2x)=x,T(2x+1)=3x+2 on positive integers. Take N
  sites in consecutive segments of T, requiring all sites
  distinct, even across segments. Retain any M of the sites.
  For a nonconstant real polynomial P let E count ordered
  quadruples in the retained sites with P(x)+P(y)=P(z)+P(w),
  allowing repetitions. Use one of two regimes.
  (1) At most N^0.49 segments, b=1/10000,
      h(v)=1/(330(v+26)).
  (2) At most N^(1-tau) segments, fixed 0<tau<=1/40,
      b=tau/6000, h(v)=4 tau/(65(v+2)).
  For fixed P and 0<=delta<2b, M>=N^(1-delta), set
  g=b-delta/2. On a full sample M=N, P may instead vary
  with bounded degree d. Then put g=min(b,h(v)), where
  v counts sign changes in the list of nonconstant
  coefficients by increasing degree, ignoring zeros.
  In either case E << M^3 N^(-g), uniformly in start
  heights, with constants depending on the fixed P,delta
  or on d, and in (2) on tau. For any two such samples
  the number of distinct sums of one value each is at least
  a constant times sqrt(M_1 M_2 N_1^g_1 N_2^g_2).
  For four samples and any real t, the number of ordered
  solutions of P_1(x_1)+P_2(x_2)=P_3(x_3)+P_4(x_4)+t
  is at most the geometric mean of the four energy bounds,
  uniformly in t. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_proof|_proof]]: Select a set with few compatible differences and
estimate the information in a gap between two sites.
Iterate over scales using rotation denominators.

[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/arithmetic|arithmetic]]: Bound the occupation of low heights by parity coding.
Use two integrals of opposite signs to control rational
approximations to the binary logarithm of three.

[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence/_index|evidence/]]: Check arithmetic and iteration margins, rotation
spacing and mixed equalities with integer and rational
computations.

***

**Powers of $N$ can be saved in the count of equal sums
even when the sites come from $N^\sigma$ separate segments,
for every fixed $\sigma<1$. The estimate applies after a
polynomial change of the sites, including with coefficients
chosen after the sites.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Take $N$ sites in a union of segments of consecutive iterates.
Require all $N$ sites to be distinct, including across segments.
Keep any $M$ of the sites, forming the set $U$. For a nonconstant
real polynomial $P$ write
$$
 E(P,U)=\#\{(x,y,z,w)\in U^4:P(x)+P(y)=P(z)+P(w)\}.
$$
Values have their multiplicities and positions can repeat.

Use either row, with $\tau$ fixed where it occurs.

| Number of segments at most | $b$ | $h(v)$ |
| --- | --- | --- |
| $N^{0.49}$ | $10^{-4}$ | $1/(330(v+26))$ |
| $N^{1-\tau}$, $0<\tau\le1/40$ | $\tau/6000$ | $4\tau/(65(v+2))$ |

In either row
$$
                       E(P,U)\ll M^3N^{-g}
$$
in each of the following cases.

1. Fix $P$, $0\le\delta<2b$ and require $M\ge N^{1-\delta}$.
   Take $g=b-\delta/2$. The implied constant can depend on
   $P,\delta$.
2. Keep the full set $M=N$. Allow $P$ to vary with degree at
   most a fixed $d$. Take $g=\min(b,h(v))$ with $v$ the number
   of sign changes among the nonconstant coefficients in
   increasing degree, ignoring zeros. The implied constant
   can depend on $d$.

In the second row the constants may also depend on $\tau$.
All bounds are uniform in the starting heights.

Use subscripts for possibly different such samples and
polynomials, and set $E_i=E(P_i,U_i)$. For two samples
$$
 \#(P_1(U_1)+P_2(U_2))\gg
        (M_1M_2 N_1^{g_1}N_2^{g_2})^{1/2}.
$$
For four samples the number of ordered solutions of
$$
 P_1(x_1)+P_2(x_2)=P_3(x_3)+P_4(x_4)+t,\qquad x_i\in U_i,
$$
is at most $(E_1E_2E_3E_4)^{1/4}$ for any real $t$.

## What it says

One can take consecutive windows on any escaping orbit or
one lap of any positive cycle. In the first row a polynomial
chosen after a full sample still gives $g=10^{-4}$ if $v\le4$.
The second row applies to any fixed $0\le\sigma<1$ by taking
$\tau=\min(1/40,1-\sigma)$. At $\sigma=0.975$ a fixed polynomial
on the full sample gives $g=1/240000$.

## What it does not give

There is no uniform gain as $\sigma$ goes to one. With $N$
singleton segments, the sites can be an arithmetic progression
and the identity polynomial gives energy of order $N^3$.
The estimates give no contradiction to escape or to the
existence of a further positive cycle.

## What was on file and what is new

The register entries [[theory/wall/L13689_erdos_szemeredi_orbit_sumset_and_barriers/_index|L13689]] and [[theory/wall/L13882_sums_and_products_along_sparse_orbits/_index|L13882]] concern sums and
products under restrictions on the number of even steps.
[[theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/_index|L15806]] bounds the entropy of a weighted sum on general segments.
Here the frequency of a sum enters quadratically.

[Paper 357](https://rstation.ai/problems/collatz/papers/357)
already obtains a power saving for consecutive shortcut or odd
sites, also after positive injective perturbations of a fixed
power under its relative error condition. In particular it gives
some gain for any fixed polynomial on one shortcut segment.
Reflect its sign if needed and modify it at finitely many small
inputs to make it positive and injective, enlarging the constant
in that condition. Restoring those inputs costs $O_P(N^2)$
quadruples by bounded multiplicity. The results here give explicit
exponents, bounds for coefficients varying with the sample,
and joint control across many distinct segments. The proof
only treats the shortcut clock.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
energy proof, its arithmetic estimates and both choices of
parameters independently of the writers and the card author. The
card author checked the derivation and is responsible for the
final text.

**Dependency roles.** The [proof](_proof.md) uses the
[arithmetic estimates](arithmetic.md) proved here.
The other claims and paper are comparisons.

## How to verify

Check the arithmetic inequalities, the number of discarded
sites relative to the selected set and the dependence of the
slope spacing on the rotation denominator. In the entropy step
keep track of the conditioning in the two observations and the
multiplicity of the recovered slopes. Check each choice of
parameters in the last iteration. The [finite checks](evidence/_index.md)
test the arithmetic, exponent margins and mixed counts.

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence/main.py
```

## Roadmap

Finding a bound closer to the quadratic count of the diagonal
remains open here.
