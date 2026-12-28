---
name: theory/g2_divergence/L16190_carry_words_and_one_window
desc: |
  At integer resolution r the clock at odd departures gives
  at most O(r N^2) distinct words of length N over all starts.
  One interval of phases detects escape, with a frequency gap
  and a deadline after cycle entry.
tags: []
sources: []
id: L16190
statement: |
  Take T(2v)=v, T(2v+1)=3v+2 on positive integers. Write lg=log_2,
  theta=lg 3, x_t=T^t x, and t_j for successive dates with x_t
  odd, indexed from zero. Escape means x_t tends to infinity.
  (a) For integers r,N>=1 put K_r(t)=rt+floor(r lg(x_t/9)).
  Over all starts x and all starting indices the increments
  K_r(t_(j+1))-K_r(t_j) give O(r N^2) distinct length-N words
  including repetitions, with an absolute constant.
  (b) At r=1 write the increments as 1+D_j(x) with binary D_j.
  Put u_j(x)={lg(x/9)+j theta}, I0=[0,1/8), I1=[1/2,5/8).
  Escape is equivalent to D_j=0 whenever u_j lies in I0.
  On escape D_j=1 whenever u_j lies in I1. Otherwise the
  frequency among all j of u_j in I0 and D_j=1 tends to
  (S-m)/(8m)>(theta-1)/8 for eventual least lap length S
  and odd count m. After entry a violation occurs within
  4B+54 odd steps for largest odd lap site B, or within 53
  tests on the cycle through one.
  (c) As n tends to infinity the sum over 1<=x<=n and 0<=j<n
  of 8 D_j(x) ([u_j in I1]-[u_j in I0])/(n x(x+1)) tends to
  the sum of 1/(x(x+1)) over all escaping starts.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16188, L16189]
created: 2026-12-27T11:51:02Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16190_carry_words_and_one_window

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16190_carry_words_and_one_window/_proof|_proof]]: Select odd sites meeting every sufficiently costly simple segment.
Near a rational phase, only one residue class can change its floor
choices, and it can switch at most once. The cumulative correction
bounds a test on one fixed phase interval.

[[theory/g2_divergence/L16190_carry_words_and_one_window/evidence/_index|evidence/]]: Check carry words, shifted dates and controls on the shortcut rule.

***

**A start escapes exactly when its extra bit is zero at every
odd index whose phase lies in $[0,1/8)$.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Write
$x_t=T^t x$, $\lg=\log_2$, $\theta=\lg 3$. Let $t_j$ be the
successive dates with $x_{t_j}$ odd, indexed from zero. Escape
means $x_t\to\infty$.

**(a) Distinct words.** For an integer $r\ge1$ put
$$
 K_r(t)=rt+\lfloor r\lg(x_t/9)\rfloor,\qquad
 A_{r,j}(x)=K_r(t_{j+1})-K_r(t_j).
$$
For every integer $N\ge1$,
$$
 \#\{(A_{r,j+i}(x))_{0\le i<N}:x\ge1,\ j\ge0\}\ll rN^2
$$
with an absolute constant. This includes windows with repeated
sites.

**(b) One interval.** Write $A_{1,j}=1+D_j$, $D_j\in\{0,1\}$,
and use the fractional parts
$$
 u_j(x)=\{\lg(x/9)+j\theta\},\qquad
 I_0=[0,1/8),\qquad I_1=[1/2,5/8).
$$
Then
$$
 x\text{ escapes}\quad\Longleftrightarrow\quad
 \forall j\ge0,\quad u_j(x)\in I_0\ \Longrightarrow\ D_j(x)=0.
$$
One may omit any finite initial set of tests. On escape
$u_j(x)\in I_1$ also forces $D_j(x)=1$. Otherwise the eventual
least lap has shortcut length $S$ and odd count $m$, and
$$
 \lim_{n\to\infty}\frac1n
 \#\{0\le j<n:u_j(x)\in I_0,\ D_j(x)=1\}
 =\frac{S-m}{8m}>\frac{\theta-1}{8}.
$$
After entry into a nontrivial lap with largest odd site $B$,
a violation occurs within $4B+54$ odd steps. On the cycle
through one, 53 tests suffice after entry.

**(c) Weighted limit.** With the same phases in both intervals,
$$
 \lim_{n\to\infty}\frac8n\sum_{x=1}^n\frac1{x(x+1)}
 \sum_{j=0}^{n-1}D_j(x)
 \left({\bf1}_{I_1}(u_j(x))-{\bf1}_{I_0}(u_j(x))\right)
 =\sum_{x\text{ escaping}}\frac1{x(x+1)}.
$$

## What it says

The phase starts at the original input, even if the first
several steps are halvings. The frequency counts violations
among all odd indices. On a periodic tail each class of odd
indices modulo the lap count sees both intervals equally often.
Their contributions cancel in (c).

## What it does not give

The word count says nothing about how often a particular word
occurs. The deadline does not bound the time to enter a cycle.
Neither test evaluates the escape mass in (c).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_index|L15413]]
and [[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
compare lifted binary lengths at neighboring starts. Here the
bound counts exact words simultaneously over all starts and
all positions. Near a rational rotation only a restricted
set of first-hit labels needs the larger prefix count.
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
would even force zero throughout $[0,1/4)$ on escape since
$1/4+\theta+0.136923<2$. The two stated intervals suffice
with the smaller descent range used here.

## Standing

Proved, tier 0. The working notes on clock words and phase
windows derive the count, frequency and weighted limit. A
GPT-6.3 Astra reader independent of the source and card writers
examined the source argument including repeated lists and the
post-entry bound. The reader took the underlying finite descent
and window sums as supplied. This reading covers the source only.

**Dependency roles.**
[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_index|L16188]]
provides the affine law and parity bijection for (a).
[[theory/g2_divergence/L16189_sum_over_initial_rays/_index|L16189]]
supplies the total correction bound and the descent floor
$3\cdot2^{33}$ for (b). The [proof](_proof.md) uses (b) for (c).

## How to verify

Check the first-hit count with an unrestricted terminal, the
single possible change of floor choice on a repeated list,
and the crossing of a half-integer after entry. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16190_carry_words_and_one_window/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test the date injection,
the control maps and the clocks at resolutions $1,2,5$ through
odd starts $8191$. They do not establish an infinite itinerary.

## Roadmap

Showing that (c) vanishes would prove
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
since every start has positive weight. The test groups all
eventually periodic starts together.
