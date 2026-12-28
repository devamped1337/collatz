---
name: theory/models_computation/tao_power_rate/L16117_clipped_lag_products
desc: |
  Clipping the positive part of the signed lag sum gives
  an error-function limit on two visits and a linear
  contribution on different outcomes. The length gap
  detects exactly the latter at a range of thresholds.
  Boundedness of the unclipped mean remains open.
tags: []
sources: []
id: L16117
statement: |
  Use T(2u)=u,T(2u+1)=3u+2, R(y)=3y+2^v_2(y), binary logs,
  L_i=floor(log R^i), D_i=L_i(x+1)-L_i(x), V_i=D_(i+1)-D_i.
  Put theta=log 3, c=2-theta, alpha=3c-1, a=2alpha/c.
  Draw x uniformly among integers in [X,2X), N=floor(2 log X/c),
  r=floor((log X)/8), P=sum_(r<=i<N-2) V_i V_(i+2).
  Let d be natural visiting mass of one under T, L the
  limiting fair mean absolute count gap of neighbors,
  C=2L/sqrt(pi), B the event both visit and M exactly one.
  For any fixed u,R0>0 put Y=min(max(P,0),R0 sqrt(N)).
  Then sqrt(N) Pr(B,P>u sqrt(N)) tends to C d^2 exp(-(u/a)^2),
  E[Y 1_B] tends to a L d^2 erf(R0/a), E[Y 1_M] tends to
  2C R0 d(1-d). For log(16/15)/2<t<(c-log(16/15))/2,
  abs(D_N)>tN or its weak version differs from M by probability
  o(1/sqrt(N)). The mixed contribution E[P 1_M]/sqrt(N)
  tends to C d times the integral of alpha-3f on misses under
  natural mass, with f=0 on escape, p/q-theta on a cycle
  basin with p shortcut steps and q odds. It is positive if
  there is a miss. Always liminf E P>=a L. All starts visit
  one iff sup_(R0>0) liminf_X E Y is finite.
  For any two hitting neighbors on any finite interval [s,t)
  of nonnegative indices, the signed lag-two sum and the sum
  of absolute products inside it both equal alpha times
  abs(D_t-D_s)/c up to an absolute O(1). In the sampled octave
  uniformly on hitting pairs, 0<=s<t<=N and 1<=h<=N, the
  signed lag-h sum there equals (c-dist(h theta,Z))_+ times
  (abs(D_t-D_s)/c-h)_+ up to o(N). [map: shortcut T and lift R]
status: proved
tier: 0
depends_on: [L16009, L16115, L16116]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16117_clipped_lag_products

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/_proof|_proof]]: Isolate the interval with one active row on two
visitors. Apply the conditional arrival law to its
length, and count products on a missed tail.

[[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence/_index|evidence/]]: Check the exact arc and growth inequalities, compare
visitor counts with lift arrivals, and test the boundary
terms in the sum over triples.

***

**The clipped positive lag sum has a finite limit on pairs
that both visit one. Pairs with different outcomes contribute
an amount linear in the clipping level.**

## Statement

Use binary logs. On positive integers set
$$
 \begin{gathered}
 T(2u)=u,\quad T(2u+1)=3u+2,\quad
 R(y)=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log R^i(y)\rfloor,\\
 D_i=L_i(x+1)-L_i(x),\quad V_i=D_{i+1}-D_i,\qquad
 \theta=\log3,\quad c=2-\theta,\quad
 \alpha=3c-1,\quad a=2\alpha/c .
 \end{gathered}
$$
A visit means reaching one under $T$, including date zero.
Write $B$ for two visits by the neighbors and $M$ for
exactly one visiting row. For any interval of nonnegative
integer indices $[s,t)$ put
$$
 P_h(s,t)=\sum_{s\le i<t-h} V_i V_{i+h}.
$$
Sample $x$ uniformly on the integers in $[X,2X)$, and put
$$
 N=\lfloor2\log X/c\rfloor,\quad r=\lfloor(\log X)/8\rfloor,
 \quad P=P_2(r,N),\quad Y_b=\min(P_+,b\sqrt N).
$$
Let $d$ be the natural mass of visitors, $L$ the limiting
mean absolute difference of the two shortcut odd counts
on fair low bits, and $C=2L/\sqrt\pi$.

### Two portions of the mean

For every fixed $u,b>0$,
$$
 \begin{aligned}
 \sqrt N\Pr(B,\ P>u\sqrt N)&\longrightarrow C d^2 e^{-(u/a)^2},\\
 \mathbb E(Y_b\mathbf1_B)&\longrightarrow aL d^2\operatorname{erf}(b/a),\\
 \mathbb E(Y_b\mathbf1_M)&\longrightarrow 2C b d(1-d).
 \end{aligned}                                                  \tag{1}
$$
Here $\operatorname{erf}(t)=(2/\sqrt\pi)\int_0^t e^{-s^2}\,ds$.
Write $f=0$ on escape and $f=p/q-\theta$ on each
periodic component with $p$ shortcut steps and $q$ odd
departures per lap. Let $\nu$ be the natural component law.
Then
$$
 \frac{\mathbb E(P\mathbf1_M)}{\sqrt N}
 \longrightarrow C d\int_{\rm misses}(\alpha-3f)\,d\nu ,
                                                               \tag{2}
$$
strictly positive if a miss exists.
For each
$$
 \tfrac12\log(16/15)<t<\tfrac12(c-\log(16/15)),
$$
the events $|D_N|>tN$ and $|D_N|\ge tN$ each differ from
$M$ by probability $o(N^{-1/2})$. In particular at
$t=1/10$ either probability times $\sqrt N$ tends to
$2Cd(1-d)$.

Always $\liminf_X\mathbb E P\ge aL$. Every positive
start visits one if and only if
$$
 \sup_{b>0}\liminf_{X\to\infty}\mathbb E Y_b<\infty .            \tag{3}
$$

### Comparison on two visitors

For arbitrary positive $x$ on $B$, uniformly over finite
intervals $[s,t)$, both $P_2(s,t)$ and the corresponding
sum of absolute products equal
$$
 \frac{\alpha}{c}|D_t-D_s|+O(1).                               \tag{4}
$$
Uniformly on these pairs in the octave, for
$0\le s<t\le N$ and $1\le h\le N$,
$$
 P_h(s,t)=
 (c-\operatorname{dist}(h\theta,\mathbb Z))_+
       \left(\frac{|D_t-D_s|}{c}-h\right)_++o(N).               \tag{5}
$$

## What it says

The order of limits in (3) allows a fixed clipping level
throughout the octave limit. Under universal visitation
the supremum in (3) is $aL$. A single missed start forces
a positive lower limit even for $\mathbb E P/\sqrt N$.

## What it does not give

There is no upper bound here for the unclipped mean under
universal visitation. No uniform integrability follows
from (1). The calculation of (2) concerns only mixed
outcomes. It does not evaluate the contribution from
two misses.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
gives a fixed window test and a lower bound on every
signed interval sum. [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]]
studies single products across the arrival window.
The clipped sum depends on the whole interval between
two arrivals. Its two-visitor tail in (1) uses the gap
in their clocks even when they visit the same cycle.

**The search behind "new".** The comparison covers
the corpus on neighboring length variation, arrival
times, and lag products. It makes no claim of
outside priority.

## Standing

Proved, tier 0. The card author (GPT-6) reconstructed
the comparisons from working arguments on two late dates
and clipped sums, retaining the two-visitor contribution
even when there are misses. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115]]
gives the joint clock and label law, the survival
asymptotic, and component positivity.
[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_index|L16116]]
gives the early bound, the slope profile, and the exact
lag comparison on the conditional sample.
[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009, part (1)]]
bounds the negative part of the interval sum.

## How to verify

In the [proof](_proof.md) check the two arcs around the
floor boundaries, the absolute gap density after weighting,
and the normalization on mixed pairs. The
[[theory/models_computation/tao_power_rate/L16117_clipped_lag_products/evidence/_index|finite checks]]
compare counts and products on actual visitors and
test the arc separation and numerical inequalities.

## Roadmap

The missing estimate for (3) is a bound uniform in the
fixed clipping level after taking the lower limit.
