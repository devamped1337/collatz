---
name: theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/_proof
desc: |
  Make the divisibility substitutions before stopping,
  then take differences of fair kernels at the same cells.
  Reflection gives the multiplier under survival and
  sampling without replacement gives the unrestricted ones.
tags: []
sources: []
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:39:06Z
---

# theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/_proof

***

For [[theory/models_computation/tao_power_rate/L15653_parity_at_a_prescribed_odd_count/_index|L15653]] use the argument of [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 §§1–5]]
with $p=N$ and $h/\sqrt N$ in a compact positive interval.
In particular the phase $\xi$ tends to $-\infty$ at order
$\sqrt N$. All comparisons below are against arbitrary
endpoint weights of absolute value at most one.

## 1. Initial even steps

For a fixed integer $j\ge0$, replace a count with weight
$2^j[2^j\mid x]$ by the count from $x=2^j y$.
With the normalization by $X$ this starts the recursion at
date $j$, height $j$ and log size $B-j$, since the prescribed
first $j$ departures are even. The spatial variable at
$(i,k)$ is still $W_i=B-\gamma i-\theta k/2$. For large
$N$ the prescribed dates are all before the first crossing
of $L=N^{1/10}$.

When dropping the constraint on $M_N$, omit the killing
and allow negative heights. At any state with remaining
duration $r=N-i$ the required count gives
$r-\theta J_r=W_i-\xi$. A state with $r<W_i-\xi$ has zero
contribution. Neither successor can contribute from such a
state, as the spatial decrease per step is at most one.
At all other states before the stop,
$r-1\ge\lfloor(W_i+\theta-1)/2\rfloor$ for large $N$.
Thus [[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] still controls the ternary class
replacement with the same error as in L15652. No path
remaining above $L$ at $N$ can attain the required height.

We have therefore proved the analogue of
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 (6)]] for each $j$, with the same terminal
test for every $j$ and the same strip $L-1<W\le L$. The
test drops $M_s(y)\le H$ in the unrestricted case. Applying
the recursion for each $j$ before taking their linear
combination gives errors smaller than any negative power of
$N$. An error only tending to zero in the limiting law
would be insufficient at the scales of (1) and (2).

## 2. Differences without the barrier

Reverse the last $d_0=\lfloor N^{1/5}\rfloor$ steps at a
stopping cell $(t,H)$, keeping the strict reversed strip
test as in L15652 §3. Dropping earlier strip tests has
exponentially small cost in $d_0$ for each cell, also for
the prescribed starts since $t\gg N$. There are only
$O(N^2)$ cells and the normalized terminal test is bounded
by one. For a fixed reversed word let $q=t-d_0$,
$K=H+O(d_0)$ be the earlier date and height. Write
$p_q(K)=2^{-q}\binom q{(q+K)/2}$ with zero on invalid indices.
The unrestricted earlier kernel for prescribed length $j$
is $p_{q-j}(K-j)$.

For $p_q(K)>0$ put $U=(q+K)/2$. For $d$ as on the card
and $q\ge d$ one has exactly
$$
 \sum_{j=0}^d(-1)^{d-j}\binom dj\frac{p_{q-j}(K-j)}{p_q(K)}
   =\frac{[z^d]\,(1+z)^U(1-z)^{q-U}}{\binom qd}.                 \tag{5}
$$
Condition fair signs on their sum $K$. Expanding the product
of the first $d$ signs, each written as twice the up indicator
minus one, gives the left side by exchangeability. Sampling
the $d$ signs without replacement gives the right side.
Only the fair kernels are exchangeable here. If the original
kernel is zero then every prescribed one is zero.

At fixed degree, replace $z$ by $z/\sqrt q$ in the polynomial
on the right. Its logarithm has first terms
$(K/\sqrt q)z-z^2/2$. Each coefficient of higher fixed degree
tends to zero for bounded $K/\sqrt q$. The coefficient of
degree $d$ in the polynomial after substitution is always
$O_d((1+|K|/\sqrt q)^d)$ by the same logarithmic expansion.
Since $q\gg N$, (5) multiplied by $N^{d/2}$ has a polynomial
bound in $1+|H|/\sqrt N$. When $q/N\to1$ and
$K/\sqrt q-v_C\to0$ for bounded $v_C$, the result is
$\mathrm{He}_d(v_C)+o(1)$, using
$\binom qd\sim q^d/d!$.

For completeness, the cycle and head cuts from L15652
still apply at this scale. The identities (4), (5), (7)
there use no barrier. Thus every retained $y$ repeats, and
for small $b_C$ its terminal height at the stop satisfies
$H\gg\sqrt N/b_C$. There are $O(1/b_C)$ possible cells for
each $y$. After the reversed restriction the weighted kernel
times $N^{(d+1)/2}$ is bounded by
$$
 C_d(1+|H|/\sqrt N)^d e^{-cH^2/N}
$$
by the binomial bound and (5). The polynomial is absorbed
by decreasing $c$. This is the same tail estimate as in
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|L15652 (11)]], including a bounded cost times $2^{-L}$
per $y$ in all cases. On each fixed cycle retain finitely
many tilted minima as there. Then $H=v_C\sqrt N+O(L)$
and $t=N+O(\sqrt N)$. The unrestricted binomial kernel times
$\sqrt N$ is $\sqrt{2/\pi}e^{-v_C^2/2}+o(1)$ by Stirling.
After multiplication by (5) at its stated scale, reverse
averaging gives the extra factor $\psi(z)$. There is no
remaining barrier on the suffix. The product integration
in L15652 §5 gives $H_w(\xi)$ and summability over all
sites, proving (1).

## 3. The difference under the barrier

Use $j=0,2$ and retain the killing. Here every contributing
cell has $H\gg\sqrt N$. Indeed the strip implies
$C_s(y)\ge-\xi$, and the bound $C_s(y)\le2C_0+\gamma s$
in L15652 gives $s\gg\sqrt N$. Now $p=N$ in (7) there.
The reversed steps cannot hit the boundary. At the earlier
nonnegative $K$ the two kernels by reflection in $-1$ are
$$
 B_0=p_q(K)-p_q(K+2),\qquad
 B_2=p_{q-2}(K-2)-p_{q-2}(K+4).
$$
For $q\ge2$,
$$
           B_2-3B_0=B_0\,\frac{K^2+2K-3q}{q(q-1)}.             \tag{6}
$$
In fact, for $U=(q+K)/2+1$, $V=(q-K)/2$ and
$f(z)=z(z-1)(z-2)$, the binomial ratios give
$B_2/B_0=4(f(U)-f(V))/((U-V)q(q-1))$ when $B_0>0$.
Expansion gives (6), also true when both vanish.

The multiplier in (6) times $N$ tends to $v_C^2-3$ up to
$o(1)$ on the retained cells. Its absolute value is bounded
by $O(1+H^2/N)$ on all cells. This preserves the argument
of §2, now with the reflected factor
$2\sqrt{2/\pi}\,v_Ce^{-v_C^2/2}$ of L15652 (9). It gives
(2) with the asserted summed error.

## 4. One prescribed row

At $d=1$ the weight is $(-1)^x$ and
$\mathrm{He}_1(v)=v$. Comparing (1) with [[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_index|L15652 (2)]]
at $p=N$ yields (3). Indeed for any fixed cycle all its
reverse heights are eventually at most $h$, and the
tail is uniformly small. For $N=l^2$, $h=l$ the normalized
denominator $\sqrt N\,\# S_l/X$ is bounded above and
bounded below by a positive constant by (1) at $d=0$,
using the term at $w=1$ for the lower bound. For each
endpoint the ratio of the main terms at $d=1$ and $d=0$
is $v_C=1/b_C$. This is one on the cycle of one and
strictly larger on any extra cycle. A fixed such cycle
contributes a uniform positive lower bound to the difference
by the positivity of $H_w$. Summing (1) proves (4).
