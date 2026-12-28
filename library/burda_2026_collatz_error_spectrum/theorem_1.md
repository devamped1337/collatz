---
name: burda_2026_collatz_error_spectrum/theorem_1
title: "Theorem 1. The error spectrum"
desc: |
  A missing positive interval detects finiteness of the positive cycles.
tags: []
sources: []
created: 2026-12-25T19:39:54Z
updated: 2026-12-25T19:39:54Z
---

# Theorem 1. The error spectrum

[[burda_2026_collatz_error_spectrum/_index|Source digest]]

***

Use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Over $n\ge0$ steps from $x$ with $p$ odd inputs put

$$
\Delta=\log_2\frac{2^n T^n x}{3^p x}.
$$

Close the set of these errors in the real line, first requiring
all $n+1$ sites to be distinct and then dropping that restriction.
The first closure is compact. It has zero Hausdorff measure for
each gauge $r(\ln(1/r))^s$, $s<1/2$, and Hausdorff dimension at
least the positive root $s_0$ of

$$
(3/16)^{s_0}+(3/128)^{s_0}+(1/64)^{s_0}=1.
$$

The second closure has the same nullity for finitely many positive
cycles, counted up to rotation. For infinitely many it is
$[0,\infty)$ (pp. 1–2). Indeed, simple segments split at the least
site. If that site tends to infinity the total error tends to
zero by Lemma 3. Full laps of a fixed cycle add a discrete set of
errors. Infinitely many cycles give positive lap errors tending
to zero, so their multiples approximate every nonnegative real.

Reducing modulo the error of the ordinary cycle changes the
threshold to a single extra cycle. See
[[../wiki/theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]].
