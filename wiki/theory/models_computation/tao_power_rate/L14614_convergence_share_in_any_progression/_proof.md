---
name: theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression/_proof
desc: |
  L14132 counts members of an invariant set in one half interval.
  Their odd parts have distinct images prime to three, and the
  transport of L13769 moves each image into the class with
  bounded growth and bounded multiplicity.
tags: []
sources: []
created: 2026-12-24T09:51:33Z
updated: 2026-12-24T09:51:33Z
---

# theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression/_proof

***

This page proves
[[theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression/_index|L14614]]
from the predecessor count of
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
and the transport of
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (b1)]].

**The transport.** For $d=1$ the map of L13769 is $T$, and its
condition $\gcd(B,d)=1$ holds for every $B\ge1$. It says that every
positive integer $w$ prime to three, odd or even, has a positive
integer $n(w)\equiv A\pmod B$ that reaches $w$ in at most $T_*$ steps
of $T$. Every positive integer $t$ satisfies $T(t)\ge t/2$, so
$n(w)\le2^{T_*}w=Dw$. One $n$ equals $n(w)$ for at most $T_*+1$
integers $w$, because $w$ is one of $n,Tn,\ldots,T^{T_*}n$.

## 1. The count

Let $E$ be invariant and nonempty, $b=\min E$, and let $X\ge4Db$ be
real. If $T^nx\in E$ for some $n\ge0$, then $x\in E$, by $n$ uses of
invariance.

**A target.** The integer $b$ is odd, since otherwise $b/2=T(b)$
would be a smaller member. So $y=T(b)=(3b+1)/2$ lies in $E$, is
congruent to two modulo three and is at most $2b$.

**Members prime to three.** Put $Z=X/(2D)$. Then $Z\ge2b\ge y$, and
L14132 gives at least $cZ/y$ integers in $(Z/2,Z]$ that reach $y$.
They belong to $E$. For each odd $v$ at most one of the numbers
$2^jv$, $j\ge0$, lies in $(Z/2,Z]$. So these integers have distinct
odd parts $v\le Z$. Each $v$ is a later site of the same orbit, so
$v\in E$ and $w=T(v)=(3v+1)/2\in E$. The integers $w$ are distinct,
congruent to two modulo three, and at most $2v\le2Z=X/D$.

**Into the class.** The integers $n(w)$ lie in the class
$K=\{x\ge1:x\equiv A\bmod B\}$, are at most $Dw\le X$ and reach
$w\in E$, so they belong to $E$. Each of them serves at most $T_*+1$
of the $w$. Therefore
$$
 \#(E\cap K\cap[1,X])\ \ge\ \frac{cZ}{(T_*+1)y}
    \ \ge\ \frac{cX}{4D(T_*+1)b} .                                \tag{1}
$$

**Relative densities.** Put $\delta=c/(4D(T_*+1)b)$ and $X_0=4Db$.
Since $\#(K\cap[1,X])=X/B+O(1)$, (1) gives lower natural density at
least $\delta B$ relative to $K$. Write $N(t)=\#(E\cap K\cap[1,t])$.
By partial summation
$$
 \sum_{\substack{x\in E\cap K\\x\le X}}\frac1x
   =\frac{N(X)}X+\int_1^X\frac{N(t)}{t^2}\,dt
   \ \ge\ \delta\ln\frac X{X_0}\qquad(X\ge X_0),
$$
while $\sum_{x\in K,\,x\le X}1/x=(\ln X)/B+O_B(1)$. So the lower
logarithmic density relative to $K$ is also at least $\delta B$. This
proves the claim.
