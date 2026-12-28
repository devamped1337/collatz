---
name: theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits
desc: |
  On any escaping shortcut orbit the ordered pair count
  after almost every dilation agrees with the Poisson
  prediction. Prescribed shifts, sparse sampling and
  rational polynomials are permitted.
tags: []
sources: []
id: L15809
statement: |
  Let T(2x)=x,T(2x+1)=3x+2 on positives. Take any unbounded
  orbit x_i. Fix dimension r>=1, a nonconstant rational
  polynomial P, and distinct prescribed nonnegative dates f(i)
  with max_{i<n} f(i)=O(n^(1+delta)), 0<=delta<0.0002.
  Write a_i=P(x_{f(i)}) and g=0.0001-delta/2. Prescribe real
  vectors t_{ij} of dimension r, fixed across prefixes,
  independently of the multiplier. For Lebesgue almost every
  alpha in R^r, every 0<=b<g and s>0 and all intervals I,J
  in [0,1], the count of ordered 0<=i,j<n, i!=j, i/n in I,
  j/n in J, with sup distance of alpha(a_i-a_j)+t_{ij}
  to the nearest integer vector less than s n^(-(1+b)/r)
  is ((2s)^r |I| |J|+o(1)) n^(1-b).
  One full measure set suffices for any countable list
  of prescribed data, thus for all unbounded positive orbits
  and rational P with f(i)=i and t_{ij}=0. At r=1 for fixed
  b and prescribed compact F of upper box dimension below
  (g-b)/(1+b) on the circle, the error is uniform on adding
  any common shift from F to all t_{ij}.
  For m>=2 integer lists of length n with two additive
  energies O(n^(3-g_1)), O(n^(3-g_2)), set h=(g_1+g_2)/2.
  Use any mask of tuples whose sum D including a fixed
  integer offset is nonzero. For a torus box of volume V
  and arbitrary prescribed shifts for the tuples, count
  hits of D alpha plus the shift. The mean square on the
  unit cube around V times the mask size is
  O(n^(2m-1-h+eta) V^(1-eta)) for 0<eta<1, uniformly in
  the sizes of all integers. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15808]
created: 2026-12-27T00:30:17Z
updated: 2026-12-27T00:51:58Z
---

# theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/_proof|_proof]]: Estimate the second moment for translated boxes by
closed walks of frequencies. Use a mesh of sample
lengths and boxes to pass to almost every multiplier.

[[theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence/_index|evidence/]]: Count closed walks, compare a shifted block with its
Gram bound and check the obstruction at frequency zero.

***

**Any unbounded shortcut orbit has the Poisson pair count
after almost every dilation, even for a prescribed sparse
sample and a fixed rational polynomial of the sites. The
count survives a prescribed translation of each difference.**

## Statement

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$. Consider
any unbounded trajectory $x_i$. Take a fixed nonconstant rational
polynomial $P$ and an injection $f$ of the nonnegative integers
into themselves, with
$$
 \max_{i<n}f(i)=O(n^{1+\delta}),\qquad 0\le\delta<0.0002 .
$$
Set $a_i=P(x_{f(i)})$ and $g=0.0001-\delta/2$. In any fixed
dimension $r\ge1$ prescribe real vectors $t_{ij}\in\mathbb R^r$.
Use the same array for every prefix. The dates and translations
may depend on the orbit and are fixed independently of the
multiplier.

For Lebesgue almost every $\alpha\in\mathbb R^r$ the following
holds for all $0\le b<g$, $s>0$ and intervals $I,J\subset[0,1]$.
Count ordered pairs $0\le i,j<n$, $i\ne j$, with
$i/n\in I$ and $j/n\in J$ satisfying
$$
 \|\alpha(a_i-a_j)+t_{ij}\|_\infty < s n^{-(1+b)/r} ,
$$
where the norm denotes distance to the nearest integer vector
in the supremum norm. The count is
$$
 \big((2s)^r|I|\,|J|+o(1)\big)n^{1-b}.                         \tag{1}
$$
The intervals restrict the sample indices. They place no
condition directly on $f(i)/n$ or $f(j)/n$.

For each dimension a common full-measure set suffices for any
countable family of the prescribed data. In particular it works
for all positive starts with unbounded orbits and all nonconstant
rational polynomials at once for $f(i)=i$ and $t_{ij}=0$.

In dimension one, fix $b$ as above and prescribe a compact set
$F$ on the circle with upper box dimension less than
$(g-b)/(1+b)$. The error in (1) holds uniformly on replacing
all $t_{ij}$ by $t_{ij}+z$ for $z\in F$. The exceptional null
set may depend on $F$.

**Finite estimate.** Take $m\ge2$ lists of $n$ integers each.
Suppose two have additive energies bounded by $C n^{3-g_1}$
and $C n^{3-g_2}$ respectively, with repetitions counted by
index. Set $h=(g_1+g_2)/2$. For each tuple of indices let
$D$ be the sum of the selected integers plus a fixed integer
offset. Choose any subset $U$ of tuples with $D\ne0$ and a
translation $t_{\mathbf i}\in\mathbb R^r$ for each, independently
of $\alpha$. Count the hits of $D\alpha+t_{\mathbf i}$ modulo
one in an axis-parallel box of volume $V$. Then for $0<\eta<1$,
$$
 \int_{[0,1]^r}
   \big|\#\text{hits}-V\#U\big|^2\,d\alpha
 \ll_{m,r,\eta,C} n^{2m-1-h+\eta}V^{1-\eta}.                    \tag{2}
$$
The bound is independent of the sizes of the integers.

## What it says

With the full sample and $b=0$ in dimension one, the ordered
count at radius $s/n$ is asymptotic to $2sn$. Taking
$t_{ij}=t_i-t_j$ allows arbitrary prescribed translations of
the individual points. The result at $b>0$ concerns smaller
scales. A qualifying example of the dates is $f(i)=2i$.
Using $f(i)/n$ and $f(j)/n$ in place of the two index
conditions for $I=J=[0,1]$ would select a half prefix in
each variable and give one quarter of the stated main term.

## What it does not give

The quantifier over multipliers cannot be dropped. For $P(x)=x$
and zero translations, an integer multiplier sends every
difference to zero. Pair counts alone do not identify a Poisson
point process. The statement supplies neither an unbounded
trajectory nor a contradiction to one.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] controls exact coincidences of two sums.
[Paper 357](https://rstation.ai/problems/collatz/papers/357)
gives a power saving on a full segment for the sites themselves
and a class of perturbations. The question here concerns the
frequency of short differences after reduction modulo one,
including for subsequences and prescribed shifts. For the general energy criterion in one dimension see
[Aistleitner, Larcher and Lewko](https://arxiv.org/abs/1606.03591).
For joint energy of increasing sequences in higher dimensions
see [Bera, Das and Mukhopadhyay](https://arxiv.org/abs/2207.02584).
The proof here uses an estimate for translated boxes with
arbitrary masks of tuples and no height factor. It applies
to the sample in its given order and at the stated smaller
scales.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
integer frequency estimates, the transfer to sampled orbits and
the common shift bound independently of the writers and the card
author. The card author checked the derivation and is
responsible for the final text.

**Dependency roles.** The [proof](_proof.md) uses [[theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index|L15808]] for
the sampled polynomial energy. The mean square estimate and
the passage to almost every multiplier are proved directly.

## How to verify

Check the signs and shifts in the frequency expansion, the
trace calculation, the omission of frequency zero and the
bracketing of both sample indices and box sizes. For the last
assertion compare the covering exponent with the strict
second moment margin. The [finite checks](evidence/_index.md)
test counts and exact matrix identities.

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence/main.py
```

## Roadmap

Obtaining a comparable count for prescribed irrational
multipliers remains open here.
