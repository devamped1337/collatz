---
name: subbarao_2026_collatz_companion/theorem_16_2
title: "Theorem 16.2, mass surviving in an odd interval"
desc: |
  Subbarao calculates the surviving mass through a window
  of dates proportional to the logarithm of the cutoff.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Theorem 16.2, mass surviving in an odd interval

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 86–88, under the row convergence and moment
estimates used in Chapters 14–16. Use the
[[subbarao_2026_collatz_companion/proposition_16_1|weights of Proposition 16.1]]
on the positive odds $I_X$ through $X=3^N$. Write $\tau_X$
for the first positive odd index outside $I_X$, with infinity
for no exit. Let
$$
 \begin{aligned}
 T&=\log_2 X,& L&=\lfloor T/8\rfloor,& K&=\lfloor4T\rfloor,\\
 c_*&=1/\log_2(4/3)+1/\log_2(3/2),&
 U_{X,h}&=\sum_{y\in I_X,\ \tau_X(y)>h} f_{I_X}(y).
 \end{aligned}
$$
For sufficiently large absolute $C$ and every $B>0$,
$$
 U_{X,h}=\kappa+O_B(T^{-B}),\quad
 L\le h\le c_*T-C\sqrt T\log T,\quad
                 \kappa=\tfrac12\ln(4/3).
$$
This includes $K$ for large $N$. On p. 86 the mass reaching
one before exit tends to $\kappa\rho$, with $\rho$ the density
reaching one. Thus the unresolved survivor mass tends to
$\kappa(1-\rho)$ without the stated error estimate on the
resolved part.

## Argument and scope

At date $L$ truncate the external valuation and the ternary
row. For a fixed initial word of valuations the binary
class determining that word is independent of the odd
modulus over a complete period. The boundary in the allowed
starting interval gives a positive part of a random walk
increment minus its previous maximum. Reflection leaves
the drift and an exponentially small correction. To pass
to later dates, the finite balance identity (16.6) controls
visits to exceptional words until the orbit is small. From
there the growth bound on the translated sites delays exit.
These estimates concern the odd clock and make no assertion
at its endpoint $c_*T$.

For a probability of collision under two initial draws,
p. 90 uses $U_{X,0}^2$ as denominator. Its limit is obtained
separately from the outward crossing in
[[../wiki/theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_index|L16212]].
Two draws conditioned on survival would instead use the
square of the surviving mass.
