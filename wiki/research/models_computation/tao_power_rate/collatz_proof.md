---
name: research/models_computation/tao_power_rate/collatz_proof
title: Convergence to one from positive integers
desc: |
  An incomplete proof reduces both escape and extra cycles to
  one strict inequality at a fixed minimum. A critical parity
  count would suffice. The entrance and pair estimates explain
  where the present bounds lose the needed information.
tags: []
sources: []
created: 2026-12-24T09:20:22Z
updated: 2026-12-27T05:30:29Z
---

# Convergence to one from positive integers

***

**The proof is incomplete.** The target is that every positive
integer reaches one under
$$
                   T(2u)=u,\qquad T(2u+1)=3u+2.
$$
The argument below reduces both kinds of failure to a strict
inequality at one fixed minimum. The comparison errors tend to
zero. The strict inequality in (2) remains unproved. A second
way to finish would be to prove the lower bound in (5) directly
from the parity words of the positive integers.

## From a missed visit to one fixed minimum

For positive odd $x$ let $Sx$ be the odd part of $3x+1$.
An odd unit is an odd integer prime to three. Every $Sx$ is a
unit. Write $L_z=\min\{j\ge1:S^jz<z\}$, with value infinity
when the set is empty.

If a start misses one, take the **least odd site on its tail
after one odd return**. This gives a unit $z>1$ with $L_z=\infty$.
Conversely such a $z$ misses one. Its orbit either repeats,
giving a cycle disjoint from one, or tends to infinity, since a
sequence of distinct positive integers leaves every finite set.
The minimum may precede entry into a cycle. An argument confined
to cycle minima must still exclude escape.

For integers $n\ge3$ set $m=\lceil\sqrt n\ln n\rceil$. At both
$k=n$ and $k=n+1$ use this same $m$ and put
$$
 \begin{aligned}
 G_k(x)&=\sum_{0\le i<k}v_2(3S^ix+1),\\
 B_{k,m}(z)&=\sum_{\substack{x\ \mathrm{odd},\ 0<x<4^k\\
                 G_k(x)\le2k-m,\ \min_{0\le j\le k}S^jx=z}}1/x,\\
 P_n(z)&=B_{n+1,m}(z)-B_{n,m}(z),\\
 F_d^*(z)&=\sum_{\substack{x\ \mathrm{odd},\ 0<x<4^d,\ S^dx=z\\
                         S^ix>z\ (0\le i<d)}}1/x .
 \end{aligned}
$$
Set $F_d^*=0$ for negative indices and for $-\infty$. Write
$F_d$ for the first visit sum without the size cutoff.
For each fixed odd unit $z>1$ the
[[research/models_computation/tao_power_rate/record_flux|first entrance law (2) and its lower bound]]
and the [[research/models_computation/tao_power_rate/increment_errors|cutoff estimate (11)]]
give $F_d^*(z)\to f(z)\gg1/z$. In particular the following
ratios are defined eventually.

The [[research/models_computation/tao_power_rate/minimum_increments|first visit comparison (7)]]
and [[research/models_computation/tao_power_rate/increment_errors|summed errors (1) and (2)]]
give
$$
 P_n(z)=F^*_{n+1}(z)-F^*_{n+1-L_z}(z)+o_z(1),\qquad
 \lim_n\frac{P_n(z)}{F^*_{n+1}(z)}
   =\begin{cases}0& L_z<\infty,\\1& L_z=\infty.\end{cases}       \tag{1}
$$
For finite descent even $\sum_{n\ge3}|P_n(z)|$ is finite.
For infinite survival the mean absolute deviation of the ratio
from one over $N\le n<2N$ is $O_z(N^{-1/2})$.

**Missing inequality.** Prove for every fixed odd unit $z>1$ that
$$
                   \liminf_n P_n(z)/F^*_{n+1}(z)<1.            \tag{2}
$$
By (1) this would exclude the minimum extracted above and finish
the proof. The saving can depend on $z$. A bound along one
moving sequence need not control any prescribed fixed minimum.
A bound for every sufficiently large odd unit would exclude
escape, since the minima of successive tails of an escaping
orbit tend to infinity. Smaller cycle minima would still need
to be checked.

## Which mass has to disappear

Put $\kappa=\tfrac12\ln(4/3)$ and let $\rho$ be the natural
density of starts visiting one. At fixed $z$, $f(z)/\kappa$ is
the limiting probability that the first odd site at most $z$
equals $z$ for a start drawn uniformly from the positive integers
through $X$ as $X\to\infty$. This becomes a global
minimum at $z$ exactly when $L_z=\infty$. Thus
$$
         \kappa(1-\rho)
            =\sum_{\substack{z>1\ \mathrm{odd\ unit}\\L_z=\infty}}
                     f(z).                                     \tag{3}
$$
For a justification without interchanging depth and target limits,
sum the finite entrance identity in
[[research/models_computation/tao_power_rate/record_flux|the record calculation (5)]]
and use tightness of the tilted minimum. Multiples of three have
zero entrance mass. The bound $f(z)\gg1/z$ makes $\rho=1$
sufficient even for an individual orbit.

The preceding record identity gives an obstruction to (2).
Of the integers through $B$, the fraction that are odd units
and reach $z$ as a strict record, allowing the start itself,
is
$$
                 \frac{f(z)}{3\kappa}+O((\log_2 B)^{-25/206})
                        \qquad(B\ge z^4)
$$
by the [[research/models_computation/tao_power_rate/record_flux|entrance estimate (8)]].
It has the same positive limit whether or not $z$ later descends.
Increasing the entrance cutoff cannot supply the missing loss.

There is also an exact obstruction to using only first descents
of large inputs. Take $q$ a large multiple of $16$ and set
$$
          z=6q-5,\qquad u=8q-7,\qquad w=9q-7.
$$
Then $z<u<w$, $Tz=w$ and $Tu=2z$. Swap the outputs at $u,w$
and leave every other edge unchanged. This creates the cycle
$z,w,2z,z$. Both changed inputs equal one modulo eight, so
both outputs have valuation one. The time to the next odd site
from every odd input is preserved. For every $x>w$ the entire
path through first descent is unchanged, since either altered
input is already smaller than $x$. The first entry into $[1,B]$
for any $B\ge w$ is likewise unchanged for all starts, including
misses. Yet a set of density $\gg1/w$ enters the new cycle,
by the original first odd entrance at $w$ and $3\nmid w$.
The altered rule violates the exact odd affine equation.
This example tests an implication and gives no exception for $T$.

## A single count that would suffice

For $x$ uniform on $1,\ldots,2^b$, let $J_t(x)$ count odd
departures in $t$ steps. Put $\theta=\log_2 3$,
$\gamma=1-\theta/2$, $N=\lfloor b/\gamma\rfloor$ and
$$
 U_b(s)=\Pr(2J_N(x)\le N-s\sqrt N),\qquad p=\Phi(-1),
$$
where $\Phi$ is the standard normal distribution function.
For a cycle $C$ write $p_C$ for the fraction of odd sites in
a lap, $a_C=(1-\theta p_C)/\gamma$ and $\delta_C$ for its
basin density. Let $\delta_e$ denote the density of escaping
starts and $\delta_c$ the sum of the extra cycle densities.

The [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|critical count calculation in L13790, including the atom at zero]]
gives $\lim_b U_b(s)=\sum_C\delta_C\Phi(-s/a_C)$ for $s=0,1$.
For the cycle through one, $a_C=1$. For an extra cycle, multiplying
the step ratios along a lap gives
$1/\log_2(10/3)\le p_C<1/\theta$, since every odd site is at
least three. Thus $0<a_C\le a_*=(1-\theta/\log_2(10/3))/\gamma<1$.
Consequently
$$
 \begin{aligned}
 1-2U_b(0)&\longrightarrow\delta_e,\\
 2pU_b(0)-U_b(1)&\longrightarrow
    \sum_{C\ \mathrm{extra}}\delta_C\big(p-\Phi(-1/a_C)\big).
 \end{aligned}                                                  \tag{4}
$$
Writing $d=p-\Phi(-1/a_*)>0$, the second limit lies between
$d\delta_c$ and $p\delta_c$. Adding $p$ times the first line
to the second gives
$$
      d(1-\rho)\le p-\lim_b U_b(1)\le p(1-\rho).
$$
In particular a single permanent $z$ would force a shortfall
$\gg1/z$ by (3). To prove (2) for all targets at once it suffices
to show
$$
                         \limsup_b U_b(1)\ge p.                \tag{5}
$$
The limit formula leaves the weights in (4) unknown. The first
$b$ parities are fair by the parity bijection, whereas $N>b$.
The [[theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_index|interval observation bounds in L14556]]
estimate, for a typical start, the logarithm of the number of
inputs sharing its observed record up to an error $o(b)$.
For one interval this needs no Subspace Theorem. Such a bound
does not give the probability of the entire lower tail.
Using independent parities all the way to $N$ would assume the
required lower bound.

## Retaining the exact odd step

Let $h(x)$ indicate that $x$ never visits one. Set
$$
 D_b=\sum_{1\le n<2^b}|h(n+1)-h(n)|,\qquad
 A_b=\#\{1\le n<2^b:h(n)=h(n+1)\ne h(3n+2)\}.
$$
The triple at $2n,2n+1,2n+2$ has values $h(n),h(3n+2),h(n+1)$.
It gives one change for unequal endpoints and either zero or two
for equal endpoints. The edge from one to two gives none. Hence
$$
                         D_{b+1}=D_b+2A_b.                     \tag{6}
$$
If a start misses one then $0<\rho<1$ by (3) and the positive
first entrance mass at one. Assuming the finite-place rational
Subspace Theorem, the
[[research/models_computation/tao_power_rate/minimum_pairs|fixed shift law (2) at infinite time]]
gives $D_b\sim C\rho(1-\rho)2^b/\sqrt b$ for a fixed $C>0$.
It follows that
$$
 \sum_{b=B}^{2B-1}-\ln\left(\tfrac12+A_b/D_b\right)
             =\ln(2^B D_B/D_{2B})\to\tfrac12\ln2.              \tag{7}
$$
Thus a strictly larger upper limit on the left, whenever $D_b$
is eventually positive, would suffice for a contradiction.
For example $2A_b\le(1-(1+\varepsilon)/b)D_b$ eventually,
for some fixed $\varepsilon>0$, would give this by
$-\ln(1-u)\ge u$. The first order asymptotic alone gives
$2A_b/D_b\to1$ with no such error estimate.

**Loss of information in (6).** Change just $T(5)$ to $10$ and
use the new indicator of missing one. For the original $T$ this
is the indicator of missing one or passing through five. It has
a single defect, at five. It has positive mean because the
predecessors of five have positive density. Its complement
contains all predecessors of $32$, also of positive density.
Only the middle value at $n=2$ is wrong in the triple rule.
But the endpoints there have values zero and one, since three
visits five. Either middle value gives exactly one change.
Thus (6) holds at **every** scale with the original formula
for $A_b$, and the pair law for marks still gives (7) by
`pair_mark_increment` in `paper/parts/p02_two_starts/pair_law.tex`.
Estimating (6) without recovering that lost middle value cannot
establish the desired strict gain.

Even [[research/models_computation/tao_power_rate/sparse_defects|arbitrarily small reciprocal weight of the defects]]
allows the same leading disagreement. In frequency space the
[[research/models_computation/tao_power_rate/arc_energy|arc estimate and common limiting measure (5)]]
give the same limit per unit variance for the normalized energy
of the first differences against every fixed continuous weight.
These comparisons use the same Subspace Theorem input. The exact
equation for the generating series in that argument retains the
individual middle values.

## What each remaining case would require

* **Escape.** In a starting interval $[X,2X]$ count odd starts
  first reaching one common larger odd target at a single time
  $t\le X^{0.98}$ and odd count $j$, with
  $0<t-\theta j<(\log_2 X)^{-1/9}$. The
  [[research/models_computation/tao_power_rate/paradoxical_peak|single time estimate (2) and (6)]]
  forces the maximum count to be $\gg X/\sqrt{\log_2 X}$ for
  every large $X$ on escape. A little-oh bound along any
  unbounded sequence would exclude escape. The contribution
  from a fixed small site followed by a long rising path is
  precisely what the available upper bound leaves.
* **Extra cycles.** The
  [[research/g0_cycles/odd_prime_support/peak_support|prime estimate at a maximum]]
  forces the product of the distinct prime divisors of the last
  $\lfloor\ln X/\sqrt{\ln\ln X}\rfloor$ odd sites through the
  maximum odd site $X$ to exceed $X^2$ for all sufficiently
  large $X$. The
  [[research/models_computation/tao_power_rate/minimum_cycle_mass|lower bound on first visits at a cycle minimum]]
  holds even at depths shorter than the lap. Neither gives
  a competing upper bound on those primes or the visit mass.
  Even a contradiction for all sufficiently large cycles would
  need an effective treatment of the rest.

## A shorter arithmetic comparison

A lower bound in (5) requires the exact positive representative
of each parity word or another way of enforcing the same input
range. For a word
of length $N$ with odd dates $i_1<\cdots<i_j$ numbered from zero,
its representative satisfies
$$
 3^j x\equiv-\sum_{r=1}^j 2^{i_r}3^{j-r}\pmod{2^N}.
$$
Expansion of the steps proves necessity. Conversely the parity
map on residues modulo $2^N$ is bijective. After fixing the
first $l$ bits of the start, changing bit $l$ toggles the
departure parity at date $l$ because the multiplier numerator
is odd. Thus the congruence selects exactly the desired word.
Count words with $2j\le N-\sqrt N$ whose least positive
representative is at most $2^b$. The required number is at
least $(p-o(1))2^b$ along a subsequence. This formulation keeps
the odd affine equation at every site and permits exact splitting
by a suffix. Counting all representatives loses the restriction.

One can keep the restriction and replace the common prefix with
an error tending to zero. The
[[research/models_computation/tao_power_rate/adjacent_intervals|adjacent interval comparison (1) to (5)]]
does this for a band of just $\lceil\theta\sqrt N\rceil$ binary
digits. It gives uniform sums over $1\le y\le3^j$ paired with
$y+3^j$ and an explicit weight on the date of the next odd
departure after $K-j$ odd steps, $K=\lfloor(N-\sqrt N)/2\rfloor$.
Writing $\Delta_b$ for that page's signed sum $D_b$, one has
$$
 d_0(1-\rho)\le\liminf_b\Delta_b\le\limsup_b\Delta_b\le p(1-\rho)
$$
for an explicit $d_0>0$. Its first part detects extra cycles,
and each input counted in that part has already repeated.
Its second part detects escape. The two parts can use distinct
subsequences.

The next target is a nonpositive lower limit for each part.
In the first, restrict to paths that close before the cutoff and
use the exact lap equation when comparing the two dates. In the
second, the comparison of the original starting intervals cancels
the cyclic contribution in the limit. An absolute bound on both
changes loses the sign of the difference. No estimate here
establishes that cancellation for the remaining terms.
