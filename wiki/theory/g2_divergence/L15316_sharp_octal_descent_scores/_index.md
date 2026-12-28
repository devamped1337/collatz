---
name: theory/g2_divergence/L15316_sharp_octal_descent_scores
desc: |
  An octal score reaching 192/35 forces descent by its last
  scored date. Fixing the number of departures at six modulo
  eight gives three sharp bounds according to the deadline.
  Universal crossing remains to be shown.
tags: []
sources: []
id: L15316
statement: |
  Let T be the positive shortcut, x>0, x=3 mod 4, x_i=T^i x,
  J_j and b_j the counts of odd and 6 mod 8 departures at
  dates 0<=i<j, respectively. Put S_n=sum_{0<=j<n}
  4^j/3^(2J_j+b_j) for n>=1, k=b_(n-1). For integer d>=0
  put c_0=121/9, c_1=29 and c_d=64 for d>=2. If x_i>=x
  through n-1+d then 35 S_n < 192-c_d 3^(-k). For each
  fixed k,d the right side is the supremum over x,n.
  For d>=2 the same supremum holds even with survival
  through any prescribed finite date f(n)>=n+1. On any
  progression x=a mod m, m>=1, containing eligible starts,
  each bound is sharp iff 2^(v_2(m)) divides a+1.
  Thus S_n>=192/35 forces descent at some 1<=i<n.
  No smaller uniform threshold works even with a prescribed
  finite deadline depending arbitrarily on n. The deadline
  n-1 cannot be shortened to n-2 at 192/35. All positive
  integers reach one iff every positive x=3 mod 4 has
  S_n>=192/35 for some n. [map: shortcut T]
status: proved
tier: 0
depends_on: [L118]
created: 2026-12-25T22:02:50Z
updated: 2026-12-25T22:02:55Z
---

# theory/g2_divergence/L15316_sharp_octal_descent_scores

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15316_sharp_octal_descent_scores/_proof|_proof]]: A quadratic potential pays the score. Its coefficient
depends on the remaining count of departures at six modulo
eight. Repeated parity words with slopes tending to one
give the three suprema.

***

**Reaching $192/35$ forces a smaller iterate by the last
date in the sum.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. For
$x\equiv3\bmod4$ put $x_i=T^i x$. Among the departures at
$0\le i<j$, let $J_j$ count odd sites and $b_j$ count sites
congruent to six modulo eight. Define
$$
 w_j=\frac{4^j}{3^{2J_j+b_j}},\qquad S_n=\sum_{j=0}^{n-1}w_j,
 \qquad k=b_{n-1},\qquad n\ge1 .
$$
For integer $d\ge0$ put $c_0=121/9$, $c_1=29$, and $c_d=64$
for $d\ge2$. Then
$$
 x_i\ge x\quad(0\le i\le n-1+d)
 \quad\Longrightarrow\quad
 35S_n<192-c_d3^{-k}.                                      \tag{1}
$$

For each fixed $k,d$ the right side is the supremum over
$x,n$ under the hypothesis. For $d\ge2$ it stays the same
even requiring $x_i\ge x$ through any prescribed finite date
$f(n)\ge n+1$.

On a progression $x\equiv a\bmod m$ with at least one eligible
start, all these suprema persist if $2^{v_2(m)}\mid a+1$.
Otherwise the initial odd run has fixed length $v_2(a+1)$
and (1) has a uniform positive gap on that progression.

## What it says

The last scored date is $n-1$. Its departure cannot affect
$S_n$, so the count in (1) stops just before it. The supremum
of $S_n$ over all counts before descent is $192/35$. No
smaller threshold forces descent even with an arbitrary finite
deadline depending on $n$. At $192/35$ the deadline $n-1$
cannot be shortened to $n-2$.

All positive starts reach one if and only if every positive
$x\equiv3\bmod4$ has some $S_n\ge192/35$.

## What it does not give

A crossing gives descent from the tested start. The construction
of near equality changes the start with the length. It gives
no infinite trajectory avoiding descent, and the bound supplies
no crossing date for a fixed start.

## What was on file and what is new

[[theory/g2_divergence/L14058_sharp_scores_before_descent/_index|L14058]]
maximizes a discounted sum of reciprocal multipliers at discount
$7/8$. Here each reciprocal multiplier is squared and each
earlier departure at six modulo eight divides its term by three.
[[theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_index|L13818]]
uses just the odd count at the tested date. Neither comparison
is an input to (1).

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, library, and paper were searched for $192/35$, octal
scores, six modulo eight, scores before descent, and forms of
$4^j/9^{J_j}$ and $4^j/3^{2J_j}$. The comparison concerns the
bounds in (1). No literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes supplied
the constant threshold, the valuation correction, and the
repeated words. A separate reader checked the constant and
the fixed-count bound at $d=0$ and proposed varying the
quadratic coefficient. The [proof](_proof.md) derives the
three bounds, the matching constructions, and the progression
criterion. No independent tier record is claimed.

**Dependency roles.**
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118(A)]]
realizes each finite parity word as one binary congruence
class for the sharpness construction.

## How to verify

Check the potential on each transition, especially the change
of coefficient at six modulo eight. Check which of the final
two terms remain to be paid for each deadline. In the repeated
word, read the next two bits before counting the last zero of
a block.

## Roadmap

The missing step is to force a crossing for each fixed
$x\equiv3\bmod4$.
