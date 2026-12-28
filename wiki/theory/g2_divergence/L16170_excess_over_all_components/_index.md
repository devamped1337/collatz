---
name: theory/g2_divergence/L16170_excess_over_all_components
desc: |
  Positive variation across merging branches and all extra
  cycles has a finite bound using moving windows. The odd
  binary corrections to power 51/52 sum to below 0.995354
  when taking a supremum per escaping component and adding
  all extra cycles. Summability extends to the entropy exponent.
tags: []
sources: []
id: L16170
statement: |
  On positive integers use T(2v)=v, T(2v+1)=3v+2 and lg=log_2.
  Two starts belong to the same component if their futures meet,
  possibly at different times. An escape tends to infinity.
  Let B range over escaping components and P contain the odd
  sites of all cycles except {1,2}, once each. For g>=0 write
  A(g)=sum_B sup_(x in B) sum_(t>=0,T^t x odd) g(T^t x)
  + sum_(y in P) g(y). Put c(x)=lg(1+1/(3x)).
  (a) A(c^s)<b_s for s=1,51/52 respectively, with
  b_1=0.385966377024633 and b_(51/52)=0.995353122642496.
  Let M=9*2^30, n=floor(lg(x/9)), f(x)=(3x ln 2)^(-s),
  q=2999,2907 respectively. For k=(0,8,16,24,30) take
  W=(780,108,108,132,192), lambda=1 at s=1 and
  10^5 lambda=(103540,107553,107553,107138,106369)
  at s=51/52 in this order. Put
  P_s(x)=sum_k W_k lambda_k (f(x)/(2^s-1)
  +sum_(0<=t<n-k) f(T^t x))/q. Then the sum of
  max(0,[x odd] f(x)+P_s(x)-P_s(Tx)) over x>=M prime
  to three with T^i x>=M for 0<=i<=n+1 is <b_s.
  (b) Let h be the binary entropy in bits of 1/lg 3. For h<=s<=1,
  Y>=2 put g(x)=x^(-s) min(1,(x/Y)^(1/4)). Then A(g) is
  O(sum_(n>=0) 2^((h-s)n) min(1,(2^(n+1)/Y)^(1/4))/(1+n)^(3/2))
  with absolute constant. In particular A(c^h) is finite. Disjoint
  escaping rays together with all extra cycles taken once have
  O(Y^h/(lg Y)^(3/2)) shortcut sites through Y.
  The same series bound as for A(g) holds with its first sum
  replaced by the sum over every escaping x of the positive
  part of [x odd]g(x)+Q(x)-Q(Tx), where B_j(x) sums g(T^i x)
  over 0<=i<j and Q(x)=8g(x)+sum_(k>=0) (B_k(x)
  +B_(floor(lg x)-k)(x))/(1+k)^2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T10:46:16Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16170_excess_over_all_components

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16170_excess_over_all_components/_proof|_proof]]: The positive edge differences of a sum over moving windows
control the cost of every escaping component and nontrivial lap.
An integer sieve gives explicit budgets. A centered walk estimate
supplies the tail at the entropy exponent.

[[theory/g2_divergence/L16170_excess_over_all_components/evidence/_index|evidence/]]: Verify the finite descent, the weighted octave sums with
geometric tails, the entry credit and the logarithm bounds.

***

**One bound covers the positive drops of a potential on merging branches and the costs of all extra cycles.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write $\lg=\log_2$ and $c(x)=\lg(1+1/(3x))$. Two futures that meet at possibly unequal dates belong to one component. Escape means tending to infinity. Let $P$ contain each odd site on cycles other than $\{1,2\}$ once. For $g\ge0$ put

$$
 A(g)=\sum_{B\ {\rm escaping}}\sup_{x\in B}
 \sum_{t\ge0:\ T^tx\ {\rm odd}} g(T^tx)+\sum_{y\in P}g(y).
$$

**(a)** For $s=1,51/52$ respectively,

$$
 A(c^s)<b_s,\qquad
 b_1=0.385966377024633,\qquad b_{51/52}=0.995353122642496.
$$

There is also a bound requiring only a finite lookahead at each site. Set $M=9\cdot2^{30}$, $n(x)=\lfloor\lg(x/9)\rfloor$, $f(x)=(3x\ln 2)^{-s}$ and $q_s=2999,2907$ respectively. In order of $k=0,8,16,24,30$ take $W=(780,108,108,132,192)$, all $\lambda_{1,k}=1$ and $10^5\lambda_{51/52,k}=(103540,107553,107553,107138,106369)$. Define

$$
 P_s(x)=\frac1{q_s}\sum_k W_k\lambda_{s,k}
 \left(\frac{f(x)}{2^s-1}+\sum_{0\le t<n(x)-k}f(T^tx)\right).
$$

Over all $x\ge M$ prime to three with $T^i x\ge M$ for $0\le i\le n(x)+1$,

$$
 \sum_x [\,{\bf1}_{x\ {\rm odd}}f(x)+P_s(x)-P_s(Tx)\,]_+<b_s,
 \qquad [z]_+=\max(z,0).
$$

**(b)** Write $h=-a\lg a-(1-a)\lg(1-a)$ with $a=1/\lg 3$. For $h\le s\le1$, $Y\ge2$ let $g(x)=x^{-s}\min(1,(x/Y)^{1/4})$. With an absolute constant,

$$
 A(g)\ll\sum_{n\ge0}\frac{2^{(h-s)n}}{(1+n)^{3/2}}
 \min(1,(2^{n+1}/Y)^{1/4}).
$$

The same upper bound holds if we replace the component sum in $A(g)$ by the sum over all escaping sites $x$ of $[{\bf1}_{x\ {\rm odd}}g(x)+Q(x)-Q(Tx)]_+$, retaining the cycle sum. Here

$$
 B_j(x)=\sum_{0\le i<j} g(T^ix),\qquad
 Q(x)=8g(x)+\sum_{k\ge0}\frac{B_k(x)+B_{\lfloor\lg x\rfloor-k}(x)}{(1+k)^2}.
$$

At $Y=2^l$ the bound is $O_s(2^{(h-s)l}l^{-3/2})$ for $s>h$ and $O(l^{-1/2})$ at $s=h$. In particular $A(c^h)<\infty$. On any family of mutually disjoint escaping rays together with all extra cycles counted once, the total number of shortcut sites through $Y$ is $O(Y^h/(\lg Y)^{3/2})$.

## What it says

At the two explicit powers, sum the signed expression inside the positive part along any finite segment of eligible departures. This gives the odd $f$ sum plus the initial potential minus the terminal potential. Even the positive parts of these totals fit in $b_s$ when segments have nonnegative weights with total usage at most one per departure, counting repetitions. At the next odd unit the initial potential pays for a possible earlier odd multiple of three.

For (b) the [proof](_proof.md) bounds the positive drops of a modified potential on every escaping edge, including merging branches. The two survival factors of a tilted walk and a middle point probability give the power $3/2$. On an escape the visit bound gives

$$
 \max_{0\le i\le t}T^i x\gg(t+1)^{1/h}(\lg(t+2))^{3/(2h)}.
$$

## What it does not give

The supremum allows any start in each component. Summing the costs of every start would charge a common future repeatedly. The peak bound allows later drops. Neither estimate excludes an escaping component or an extra cycle.

## What was on file and what is new

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]] already gives the stronger $A(c)<0.136923$. Here the finite lookahead bounds positive variation even before deciding whether a site escapes. The fractional powers and the estimate at $h$ control small corrections that a first moment alone need not bound.

## Standing

Proved, tier 0. The derivation adapts the internal notes on open laps and entropy tails. It uses a finite descent certificate and rational upper bounds for the numerical constants. The entropy estimate uses the separate walk argument. The card author derived the finite variation inequalities, passage to component suprema and entropy estimate at the stated certificate inputs, without an independent enumeration. A GPT-6.3 Astra reader independent of the source writer and card author examined the source proof and code at the stated finite inputs. That reading did not include a replay or review of this version.

**Dependency roles.** None. The proof includes the finite and analytic inputs.

## How to verify

Check the endpoint signs in (5) through (7), the payment for an odd nonunit and the summation over disjoint departures. For (18) check the two survival bounds before summing over octaves. Run the [finite checks](evidence/_index.md) from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16170_excess_over_all_components/evidence/main.py
~~~

Check the descent sieve below $M$, the bounds on local credits and the finite octave sum against Appendix A. The infinite tail and the entropy endpoint require the proof.

## Roadmap

[[theory/g2_divergence/L16172_two_windows_for_escape/_index|L16172]] uses the first moment to force two clock readings. Exclusion of escape in [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] and exclusion of extra cycles in [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] remain open.
