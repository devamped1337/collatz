---
name: theory/g2_divergence/L16180_escape_energy_on_thin_windows
desc: |
  An escape forces almost logarithmic energy growth on frequency
  sets approximable by few arcs with small local leakage. These
  include some nowhere dense sets. A separate condition on lag
  differences works for every positive-measure set.
tags: []
sources: []
id: L16180
statement: |
  For T(2x)=x,T(2x+1)=3x+2 fix a positive odd p with x_t=T^t p
  tending to infinity. For t>=0 let b_t=x_t mod 2 and let w_t be the
  product of 3x_i/(3x_i+1) over odd sites before t. Set c_t=w_t b_t.
  Take F=sum_{0<=t<N} c_t z^t or sum_{t>=0} exp(-t/N)c_t z^t.
  Write J_E(F)=integral_E |F|^2 dm with m normalized circle length.
  (a) Let measurable E contain a compact K of positive length up to
  null sets. Along integer N tending to infinity take unions U_N of
  o(log N/log log N) arcs with m(K minus U_N)=o(1) and
  sup_I m(I intersect (U_N minus E))=O(N^(-2)) for arcs I of length
  1/N. In particular symmetric difference <=N^(-2) with K suffices.
  Then J_E(F) >>_{K,p,eps} (log N)^(1-eps) for every 0<eps<1.
  The hypotheses may instead hold for E union its complex conjugate.
  In the original hypotheses, writing n=log_2 N, d=floor(n/(10000 ln n)),
  for 0<delta<eps/4 there are smooth f vanishing off U_N and analytic
  polynomials P with P(0)=1, degree <=n/4, absolute Fourier sum of P-f
  tending to zero and sup norm of f <=d^delta.
  (b) For truncations at the first odd site above R>=p as R grows,
  extend the first N bits by zero. Fix an integer h>=1 and put
  d_t=b_t-b_{t-h}, D=sum d_t^2, Z=sum d_t z^t, a=lim w_t>0.
  Then D >> log N and ||(1-z^h)F-aZ||_2=o(sqrt(D)).
  Suppose along such lengths the d_t contain k>=cD disjoint copies
  starting at v of one fixed nonzero pattern P0 of coefficients 0,+1,-1,
  c>0, with zero guards on both sides of length tending to infinity,
  and sum_j |sum_v d_{v+j}|^2=O(k^2). For every measurable E of positive
  length, liminf 4J_E(F)/k >= a^2 (integral_E |P0| dm)^2 >0.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
- L16179
created: 2026-12-27T10:47:24Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16180_escape_energy_on_thin_windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16180_escape_energy_on_thin_windows/_proof|_proof]]: Construct an analytic predictor using a positive kernel near the holes
and a fixed smooth cutoff outside. A repeated memory state on an
escape forces prediction errors. A separate correlation test uses weak
convergence of translated differences.

[[theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence/_index|evidence/]]: Check finite exit energies, lag differences on edited tails,
kernel coefficients and the moment of separated copies.

***

**The parity sequence of a fixed escape forces energy growth even
on some nowhere dense frequency sets. A separate test using repeated
patterns in the lag differences permits any set of positive length.**

## Statement

Let $T(2x)=x,T(2x+1)=3x+2$ on positive integers. Fix positive odd
$p$ with $x_t=T^t p\to\infty$. For $t\ge0$ put
$$
 b_t=x_t\bmod2,\qquad
 w_t=\prod_{0\le i<t,\ b_i=1}\frac{3x_i}{3x_i+1},
 \qquad c_t=w_tb_t.
$$
Use normalized length $m$ on the unit circle. For measurable $E$
set $J_E(F)=\int_E|F|^2\,dm$ and use either reading
$$
 F(z)=\sum_{0\le t<N}c_t z^t
 \quad\text{or}\quad
 F(z)=\sum_{t\ge0}e^{-t/N}c_t z^t.
$$

**(a) Approximation by arcs.** Suppose $E$ contains a compact set
$K$ of positive measure up to null sets. Along the integer lengths
$N\to\infty$ under consideration suppose $U_N$ is a union of
$o(\log N/\log\log N)$ arcs with
$$
 m(K\setminus U_N)=o(1),\qquad
 \sup_{I:\ m(I)=1/N}m(I\cap(U_N\setminus E))=O(N^{-2}),
$$
where $I$ ranges over arcs. In particular
$m(K\triangle U_N)\le N^{-2}$ suffices. For each $0<\epsilon<1$,
$$
 J_E(F)\gg_{K,p,\epsilon}(\log N)^{1-\epsilon}.
$$
The same conclusion holds if the hypotheses apply to
$E\cup\overline E$ with the bar denoting complex conjugation.

For the given $U_N$, let $n=\log_2 N$, $d=\lfloor n/(10000\ln n)\rfloor$
and $0<\delta<\epsilon/4$. There are smooth $f$ vanishing off $U_N$
and analytic polynomials $P$ with
$$
 P(0)=1,\qquad \deg P\le n/4,\qquad
 \sum_{j\in\mathbb Z}|\widehat{P-f}(j)|=o(1),\qquad
 \|f\|_\infty\le d^\delta.
$$

**(b) Lag test.** Use the first reading with $N$ the first shortcut
date of an odd site above $R\ge p$, as $R\to\infty$. Extend the bits
on $[0,N)$ by zero. For a fixed integer $h\ge1$ set
$$
 d_t=b_t-b_{t-h},\qquad D=\sum_{t\in\mathbb Z}d_t^2,\qquad
 Z(z)=\sum_{t\in\mathbb Z}d_t z^t,\qquad a=\lim_{t\to\infty}w_t>0
$$
using the original weights for $a$. Then
$$
 D\gg_{p,h}\log N,\qquad \|(1-z^h)F-aZ\|_2=o(\sqrt D).
$$
Along such lengths suppose a fixed nonzero pattern
$P_0(z)=\sum_{i=0}^s e_i z^i$ with $e_i\in\{0,1,-1\}$ has
$k\ge cD$ disjoint copies $d_{v+i}=e_i$ for some fixed $c>0$.
Require zeros immediately on both sides of each copy for a common
length tending to infinity, and
$$
 \sum_{j\in\mathbb Z}\left|\sum_v d_{v+j}\right|^2=O(k^2).
$$
For every fixed measurable $E$ of positive measure,
$$
 \liminf\frac{4J_E(F)}k\ge a^2\left(\int_E |P_0|\,dm\right)^2>0.
$$

## What it says

Removing a central fraction $2^{-4^j}$ of each surviving interval
at level $j\ge1$ from a closed arc of positive length gives a
nowhere dense example for (a) at all lengths. In that case the
first reading at exit has energy at least a constant times
$(\log\log R)^{1-\epsilon}$ because $N>\log_2(R/p)$. Part (b)
permits residual differences outside the selected copies as long
as the displayed sum over shifts stays bounded by a multiple of
$k^2$.

## What it does not give

There is no assertion that an escape has the copies and correlation
bound of (b). A positive-measure set need not come with the rate of
arc approximation required in (a). Neither argument handles every
escape and every positive-measure set simultaneously.

## What was on file and what is new

The working note on arc energy gives a stronger fixed-arc rate
with a Diophantine input and a separate test with exceptional
starts on arbitrary measurable sets. Here the start is fixed,
the frequency set may have empty interior and the approximating
arcs may vary with the observation length.
The local estimate charges only the worst leakage on an arc of
length $1/N$. Part (b) tests correlations against selected copies
even if the full difference sequence has persistent short lags.

## Standing

Proved, tier 0. The statement and argument come from the working
note *Reflected poles, frequency windows with holes, and the
descent clock*. The card author constructed the polynomial
predictor, counted errors by parity coding and proved the lag test
by weak convergence. A GPT-6.3 Astra reader independent of the
source writer and the card author examined the source argument and
the accompanying code. The reading used the finite calculations as
inputs. No independent verification record or formal proof is
filed.

**Dependency roles.** The distinct-departure estimate in
[[theory/g2_divergence/L16179_poles_from_reflected_cycles/_index|L16179]]
keeps the weights bounded below on an escape. Its parity coding
identifies starts from matching bits.

## How to verify

Check the Fourier approximation in absolute sum norm and the
variation of the weights over the predictor memory. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover modified periodic
tails, exits, kernel coefficients, differences and a pattern at
powers of eight. They cannot certify an infinite escaping path.

## Roadmap

An extension to arbitrary positive-measure sets would need further
control of the approximation error or of the differences on actual
paths. To resolve
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
one would still need an incompatible restriction on escapes.
