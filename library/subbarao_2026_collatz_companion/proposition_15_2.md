---
name: subbarao_2026_collatz_companion/proposition_15_2
title: "Proposition 15.2, positive weights at selected sites"
desc: |
  Subbarao turns signed differences into a positive distribution
  by summing to the first selected site and correcting for the
  next return. Its undiscounted mass measures every component.
tags: []
sources: []
created: 2026-12-28T02:50:29Z
updated: 2026-12-28T02:50:29Z
---

# Proposition 15.2, positive weights at selected sites

[[subbarao_2026_collatz_companion/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Subbarao, pp. 81–82, Definition 15.1 and Proposition 15.2.
On positive odd sites $Sx$ is the odd part of $3x+1$ and
$b(x)=3x/(3x+1)$. Let $A_s$ push mass along $S$ multiplying by
$b^s$ on departure, $s\ge0$. Put $u_i=A_1^i(1/x)$, where
$1/x$ denotes the initial mass function, and
$$
 J(x)=\lceil\log_3 x\rceil,\qquad
 w(x)=u_{J(x)}(x),\qquad
 c(x)=b(x)u_{\max(0,J(Sx)-1)}(x).
$$
Then $A_0 c=w$. For the shortcut $T$ put
$$
 V(x)=\max_{0\le i\le\lfloor\log_2 x\rfloor}
                  \{\log_2(T^i x)+i/64\}.
$$
Select the odd sites with $64(V(Sx)-V(x))>-1$. Let $F$
restrict mass to them and $H_s$ push to the first such site
with the same discounts, allowing a stop at time zero.
On these sites $\mathcal R_s=H_s A_s$ uses a positive
return time. Then
$$
 e_s=H_s(A_s w-w)+(I-\mathcal R_s)Fw,\qquad
             0\le5^{-s}e_0\le e_s\le e_0 .
$$
For a union $C$ of components the sum of $e_0$ there is
$\kappa d(C)$ with $\kappa=\tfrac12\ln(4/3)$ and natural
density among all starts.

## Argument and scope

Off the selected sites, $64V$ drops by at least one.
The selected sites form a sparse set by counting parity words.
The differences and $Fw$ have all logarithmic moments, using
the adjacent ternary row bound. Telescoping to the first
selected site gives nonnegative weights. A bound on distinct
departures before that visit gives the comparison. The mass
on each component uses the flux theorem in addition.

The [[../wiki/theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/_index|law at tilted minima]]
uses a different set of sites. It does not identify the two
distributions site by site.
