---
name: research/models_computation/tao_power_rate/tail_minimum_deficit
title: Paradoxical segments at a tail minimum
desc: |
  A uniform bound on the logarithmic correction holds up to the
  first repetition. Rotation gives the frequency of odd counts
  admitting a paradoxical segment from a dyadic multiple of the
  minimum and a finite bound on gaps.
tags: []
sources: []
created: 2026-12-24T06:36:39Z
updated: 2026-12-27T05:30:29Z
---

# Paradoxical segments at a tail minimum

***

Use the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$. From an odd
$z>1$ put $x_0=z$, $g_i=v_2(3x_i+1)$, $x_{i+1}=(3x_i+1)/2^{g_i}$.
Write
$$
 \alpha=\log_2 3,\qquad G_j=\sum_{i<j}g_i,\qquad
 h_j=\sum_{i<j}\log_2(1+1/(3x_i)).
$$
Thus $T^{G_j}z=x_j$ and
$$
 \log_2(x_j/z)=j\alpha-G_j+h_j.                              \tag{1}
$$
The case $x_j\ge z$ for every $j$ gives the permanent row in
[[research/models_computation/tao_power_rate/fixed_minimum|the fixed minimum estimate]]
when $3\nmid z$. The argument here also permits $3\mid z$.

## A uniform deficit before repetition

For $j\ge1$ suppose $x_0,\ldots,x_{j-1}$ are distinct and $x_i\ge z$ for
$0\le i\le j$. Then for some absolute $\delta>0.093689$,
$$
       (G_j-j\alpha)_+\le h_j\ll z^{-\delta}.                 \tag{2}
$$
The first inequality follows from (1). For the second, take the
shortcut segment through $x_{j-1}$. Any repeated site there gives
a repeated odd site by that time, since both copies reach the next
odd site after the same number of halvings. By
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|L14098, Section 6]],
this segment has $O(X^\xi)$ sites at most $X$, for some
$\xi<0.906311$. Each shell $[2^b z,2^{b+1}z)$ therefore contributes
$O((2^b z)^{\xi-1})$ to $h_j$. Sum over $b\ge0$ to get (2)
with $\delta=1-\xi$. For an unspecified positive exponent the
elementary count in
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|the proof of L13784 (5)]]
suffices.

This answers the uniformity question in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/rozier_terracol_import/evidence/DERIVATION|the tail minimum calculation]]
on simple paths. It requires no bound on $j/z$. It covers every
prefix from an escaping permanent minimum and one full lap from
a cycle minimum. The exponent from L14098 uses the finite-place
rational Subspace Theorem and its integer vector checks.

## Which odd counts occur?

A segment with $j$ odd departures in $t$ shortcut steps is
paradoxical if $3^j<2^t$ and the endpoint is at least the start.
[[../library/rozier_terracol_2026_paradoxical_behavior/theorem_3_2|Rozier and Terracol, Theorem 3.2]]
give infinitely many such segments from dyadic multiples of a
permanent minimum. We count each $j\ge1$ once, using only segments
from $2^k z$ to $x_j$ of length $k+G_j$, with $k\ge0$ integral.

For $x_j\ge z$, such a segment exists exactly when
$$
       0<\lceil j\alpha\rceil-j\alpha\le w_j,\qquad
       w_j=\min(1,h_j).                                       \tag{3}
$$
Indeed the allowed lengths are the integers $t\ge G_j$ with
$j\alpha<t\le j\alpha+h_j$, by (1). The upper endpoint is
at least $G_j$, so the first candidate is
$\max(G_j,\lceil j\alpha\rceil)$. Irrationality gives (3).

## Finite windows and frequency

Let $A(a,H)$ count the successful $j$ in $a<j\le a+H$ for integers
$a\ge0$, $H\ge1$. Assume $x_j\ge z$ throughout this window.
For every continued fraction denominator $q$ of $\alpha$,
$$
 H w_{a+1}-3H/q-q\le A(a,H)\le H w_{a+H}+3H/q+q .             \tag{4}
$$
For $H=q$ drop both final errors of size $q$. In fact on any
block of $q$ consecutive indices the phases $\{-j\alpha\}$ lie
within circular distance $1/q$ of the corresponding points of a
translated grid of spacing $1/q$. Keep the first phase fixed and
replace the increment by $-p/q$ for the convergent $p/q$.
Trimming or enlarging a fixed arc by $1/q$ at each end gives
a count within three of $q$ times its length. Apply this to (3)
with the two extreme widths, using monotonicity. Split the
window into complete blocks and a remainder of length below $q$.

In particular take the first denominator $q\ge 24z$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_proof|the denominator bound of L328]],
$q<360(24z)^{13.3}$. One also has $q\ll z^{4.12}$ by the
irrationality estimate used in
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof|L14152]]
and proved in `lem_irrationality_log3_2` in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
Indeed with $p'/q'$ the preceding convergent and
$\lambda=1/\alpha$,
$$
     1/q>|q'\alpha-p'|=\alpha|q'-\lambda p'|
         \gg (p')^{-4.12}\gg z^{-4.12}.
$$
Since $w_1\ge 1/(4z)$ by
$\ln(1+u)\ge u/(1+u)$, every such block before descent contains
at least $q/(8z)$ successful odd counts.

For a permanent minimum put $w_\infty=\lim_j w_j$. The frequency
$A(a,H)/H$ tends to $w_\infty$ uniformly in $a$. In (4) discard
a fixed initial prefix until the lower width is within any chosen
tolerance of the limit. Take $H$ to infinity and then $q$ to
infinity. On escape (2) gives
$$
      1/(4z)\le w_\infty\ll z^{-\delta}.
$$
Moreover $j\alpha-G_j=\log_2(x_j/z)-h_j$ tends to infinity,
so the required exponents $k$ tend to infinity too. On an
eventually periodic path $h_j$ tends to infinity and every
sufficiently large odd count succeeds. These conclusions force
many segments under the permanent minimum hypothesis. Excluding
that hypothesis still requires an obstruction to their occurrence.
