---
name: theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities
desc: |
  Thresholding visitor densities at height X gives a transition
  on the scale 1/X. Two parent weights determine its distribution,
  mean, and tail bounds. Complex powers approaching one recover
  the escape density without determining whether it vanishes.
tags: []
sources: []
id: L15314
statement: |
  On positive integers take T(2v)=v, T(2v+1)=3v+2. Write
  lambda_y for the natural density of starts visiting y
  at any date including zero. Components group paths meeting
  at possibly unequal dates. Sum over components E without
  a cycle, of natural densities d_E, and put delta=sum_E d_E.
  Set F_X(f)=sum_(y<=X)(f(lambda_y)-sum_(Tu=y) f(lambda_u)).
  For Haar v in Z_3 let W(v)=R(v)/c with R the limiting
  ternary density of L14028 and c=ln(4/3)/2. Put A=W(2v)/2,
  B=3W((2v-1)/3)/2 on v=2 mod 3 and B=0 otherwise.
  Put C=(8/3)c^2 E[AB], chi=ln 3/ln(3/2), and
  H(s)=(1/2)(integral_1^2 - integral_(2/3)^1)
  E[min(s,W(v)/u)] du for s>=0.
  As integer X tends to infinity, uniformly for real r>=0,
  F_X((u-r)_+)=sum_E (d_E-r)_+ - 1 + H(Xr) + o(1).
  H is a concave distribution function on [0,infinity)
  with H(s)=2s/9 near zero. For s>0 its continuous derivative
  is given by the same integrals with Pr(W>su) replacing
  E[min(s,W/u)]. It satisfies
  s H'(s)=E[min(s,A)+min(s,B)-min(s,W)]>0.
  For q>0 the q-th moment is E[W^(q+1)-A^(q+1)-B^(q+1)]
  divided by q(q+1), with the difference taken first,
  possibly infinite. The mean is 3C/(8c^2). For some xi>0
  as s tends to infinity, 1-H(s) >> s^(1-chi) and
  1-H(s)=o(s^(-1-xi)).
  Locally uniformly for complex z and with all fixed
  derivatives in z, F_X(u^(1+z/ln X)) tends to delta-exp(-z).
  Use real logs on positive bases and assign zero at zero.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14028, L14315, L14411]
created: 2026-12-25T22:01:03Z
updated: 2026-12-25T22:01:09Z
---

# theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities/_proof|_proof]]: Bound capped sums by integrating the full threshold count.
Transfer the caps on two intervals to a common ternary law.
The parent identity gives the derivative of the profile.
Integrate the caps once more for powers on both sides of one.

***

**Thresholds of order $1/X$ give the transition between the
linear visitor sum and the total escape density.**

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on the positive integers.
Let $\lambda_y$ be the natural density of starts ever visiting
$y$, counting a start once and including date zero. Components
group starts whose paths meet at possibly unequal dates. Let
$\mathcal E$ be the set of components without a cycle. Write
$d_E$ for the natural density of $E$ and
$\delta=\sum_{E\in\mathcal E}d_E$ for the density of escape.

For integers $X\ge2$ and functions on $[0,1]$ vanishing at zero,
put
$$
 F_X(f)=\sum_{y\le X}\left(f(\lambda_y)-\sum_{Tu=y}f(\lambda_u)\right).
$$
We write the function by its value at $u$. For example,
$F_X(u)$ uses the identity function.

Take independent gaps with probabilities $2^{-g}$ for integers
$g\ge1$ and partial sums $D_j$. For a ternary integer $v$, put
$$
 R_n(v)=3^n\Pr\left(\sum_{j=1}^n 3^{j-1}2^{-D_j}
                               \equiv v\pmod{3^n}\right).
$$
Powers of two use modular inverses. Write $R$ for the limit in
Haar $L^1$, $c=\tfrac12\ln(4/3)$, and $W=R/c$. With $v$
Haar uniform on $\mathbb Z_3$, set
$$
 A=\tfrac12 W(2v),\qquad
 B=\tfrac32\mathbf1_{\{v\equiv2\bmod3\}}W((2v-1)/3),
 \qquad C=\tfrac83 c^2\mathbb E[AB].
$$
Set $B=0$ off the indicated class. The two variables use the
same $v$. The constant $C$ is the collision coefficient in
L14028. We abbreviate $W(v)$ to $W$. For $s\ge0$ put
$$
 H(s)=\frac12\left(\int_1^2-\int_{2/3}^1\right)
                      \mathbb E\min(s,W/u)\,du .
$$

**Moving thresholds.** As $X\to\infty$, uniformly for $r\ge0$,
$$
 F_X((u-r)_+)=\sum_{E\in\mathcal E}(d_E-r)_+-1+H(Xr)+o(1).
                                                                  \tag{1}
$$

**The profile.** On $[0,\infty)$, $H$ is a concave distribution
function, equal to $2s/9$ for all sufficiently small $s\ge0$.
It has a continuous derivative for $s>0$ satisfying
$$
 \begin{aligned}
 H'(s)&=\frac12\left(\int_1^2-\int_{2/3}^1\right)
                   \Pr(W>su)\,du,\\
 sH'(s)&=\mathbb E[\min(s,A)+\min(s,B)-\min(s,W)]>0.
 \end{aligned}                                                    \tag{2}
$$
For $q>0$ its moments satisfy
$$
 \int_0^\infty s^q\,dH(s)=
 \frac{\mathbb E[W^{q+1}-A^{q+1}-B^{q+1}]}{q(q+1)} .           \tag{3}
$$
The grouped difference is nonnegative and the integral may be
infinite. The mean is $3C/(8c^2)$. With $\chi=\ln3/\ln(3/2)$,
for some $\xi>0$ as $s\to\infty$,
$$
 1-H(s)\gg s^{1-\chi},\qquad 1-H(s)=o(s^{-1-\xi}).
$$

**Powers near one.** Locally uniformly for $z\in\mathbb C$,
including all fixed derivatives in $z$,
$$
           F_X(u^{1+z/\ln X})\longrightarrow\delta-e^{-z}.       \tag{4}
$$
Use real logarithms for positive bases and value zero at zero.

## What it says

For any $r=r_X\ge0$ tending to zero, (1) gives
$\delta-1+H(Xr)+o(1)$. Thus $r=X^{-a}$ at fixed $a>0$ gives
limits $\delta$ for $a<1$, $\delta-1+H(1)$ for $a=1$, and
$\delta-1$ for $a>1$. The middle limit lies strictly between
the other two. The derivative at $z=0$ in (4) gives
$F_X(u\ln u)\sim\ln X$.

## What it does not give

The densities count visits with no deadline. The limits leave
$\delta$ undetermined. Even $\delta=0$ would allow additional
cycles. The tail estimates do not specify an exact decay exponent.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411 (1)]]
counts escaping components above a fixed positive threshold
by summing over all sites.
[[theory/models_computation/tao_power_rate/L14524_two_clock_first_mergers/_index|L14524 (1)]]
sums fixed powers above one on escaping odd sites with odd-return
parents. Here the sum includes cyclic components and stops at
a height that grows while the threshold falls or the power
approaches one. The two boundary intervals determine the
correction to the full threshold sum.

[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_index|L15104]]
varies the exponent on a signed odd arrival error.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
and [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]]
vary the resolution of sets of marks and errors. Those limits
use different observables.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research pages, and library cards were searched for visitor
density, visitor mass, threshold counts, moving cutoffs, capped
sums, and formulas involving $\lambda_y$ and exponents near one.
The comparison is internal. No outside literature search was made.

## Standing

Proved at tier 0. The moving threshold and power limits come
from working arguments on visitor densities. The card derives
the uniform formula by increasing the height at fixed threshold,
the complex limit by integrating caps, and the profile moments
and tails from the two parent weights. The earlier results are
used as recorded. No independent verification record is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
identifies the densities of invariant sets with a probability
on heads.
[[theory/models_computation/tao_power_rate/L14411_threshold_counts_for_visitor_densities/_index|L14411 (1)]]
gives the signed count and its support bound. Its proof also
gives positive density for every component.
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]]
supplies the integer and Haar approximations in its proof and
the two-parent identity.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
gives the lower bound on units, the lower bound for simultaneous
exceedance, and the mixed moment.

## How to verify

In [[theory/models_computation/tao_power_rate/L15314_moving_cutoffs_for_visitor_densities/_proof|the proof]]
check the signs at entry to a cycle and at each boundary.
Transfer only bounded caps to the ternary law. In (3) group
the three powers before integration. In (4) check domination
also when the real part of $z$ is negative.

## Roadmap

A nonpositive lower limit in (4) for arbitrarily large fixed
positive real $z$ would exclude escape. The profile alone gives
no such upper bound.
