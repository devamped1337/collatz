---
name: gafni_tao_2026_exceptional_intervals/theorem_1_1
desc: |
  Under a zero-density bound with exponent A0, the prime number
  theorem holds off a set of density zero for intervals of length
  x^theta with theta > 1 - 2/A0. One may take A0 = 30/13.
tags: []
sources: []
created: 2026-12-26T08:22:44Z
updated: 2026-12-26T08:22:44Z
---

# gafni_tao_2026_exceptional_intervals/theorem_1_1

***

## Theorem 1.1(ii)

In the [journal edition](./_index.md), (1-2) and (1-3) on p. 222 define
$N(\sigma,T)$ as the number of zeros $\rho$ of the Riemann zeta function,
counted with multiplicity, with $\Re\rho\ge\sigma$ and $|\Im\rho|\le T$.
Write $A(\sigma)$ for the least exponent such that for every
$\epsilon>0$,
$$
 N(\sigma,T)\ll_{\sigma,\epsilon}T^{A(\sigma)(1-\sigma)+\epsilon}.
$$
If $N(\sigma,T)=0$ for every $T$, use $A(\sigma)=-\infty$.
Suppose $A(\sigma)\le A_0$ for all $1/2\le\sigma<1$, with $A_0>0$.
For each fixed $0<\theta<1$ satisfying $\theta>1-2/A_0$, Theorem 1.1(ii)
on p. 223 gives
$$
 \sum_{x<n\le x+x^\theta}\Lambda(n)\sim x^\theta
$$
as $x$ tends to infinity outside a set of density zero. Here $\Lambda$
is the von Mangoldt function.

The paragraph following the theorem uses Table 1 to take $A_0=30/13$,
hence $1-2/A_0=2/15$. The inequality for $\theta$ is strict.

**Read status: claims checked.** The statement and specialization agree
with the printed pages. The underlying proof has not been verified here.

## Application

For every fixed $2/15<\theta<1$ and $\delta>0$, the real $x\in[X,2X]$
at which the absolute error in the sum exceeds $\delta x^\theta$
occupy Lebesgue measure $o(X)$. Indeed for $X$ sufficiently large they
are contained in the exceptional set intersected with $[1,2X]$.
This is the input to
[[../wiki/theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|the short interval argument in L15400]].
The theorem by itself gives neither an estimate at $\theta=2/15$
nor a bound for every starting point.
