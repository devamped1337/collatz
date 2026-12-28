---
name: theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima
desc: |
  At every fixed positive threshold, the number of targets above
  it after deleting detected periodic sites is eventually affine
  in the odd depth. Each escaping component above the threshold
  adds one target per step. A finite test adds back extra cycles.
tags: []
sources: []
id: L15542
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers and Sx the
  odd part of 3x+1 for positive odd x. Let U be the positive
  integers coprime to six. Put d(x)=ln(1+1/(3x)). Let L_n(y)
  maximize the sum of d on n odd departures from x in U with
  S^n x=y in U, allowing repeats. Use L_0=0. Then
  M_n(y)=y(1-exp(-L_n(y))) is rational of period Q_n=6*3^n
  on U and depends only on y modulo 3^(n+1). Components are
  meeting classes at possibly different dates. On each escaping
  component E let ell_E be the supremum over its units of the
  full forward sum. On cyclic C use the sum ell_C in one least
  odd period p_C and put lambda_C=ell_C/p_C. The sum of all
  ell_E and ell_C is finite. For every fixed real t>0 let
  B_n={y in U:L_n(y)>t}, A_n=B_n minus sites of period <=n,
  e(t)=#{E:ell_E>t}. The sets are finite. Eventually A_n is
  nested and |A_n|=n e(t)+b_t with integer b_t. Its successive
  differences add one site per qualifying E and nothing else,
  with the next such site its S-image. Let V_n be the units
  below Q_n. For n>=1 let W_n(t) count y in V_(n+1)
  with L_n(y)<=t<L_(n+1)(y) and no
  return within n+1 steps. Add to W_n(t) the sum of p_C for
  C other than the component of one with p_C<=n+1 and lambda_C>t
  to form J_n(t). At fixed t>0, W_n(t)=e(t) eventually and
  J_n(t)=J(t) eventually, where J(t) adds to e(t) the same
  cycle sum without a period cutoff. For every n>=1 and every
  t>=2^(-n) each escaping component meeting B_n contributes
  to W_n(t), including each containing a unit x with d(x)>t.
  All starts reach one iff J_n(t)=0 along some strictly increasing
  depths n and thresholds t>=2^(-n) tending to zero. One may
  require exp(t) rational, in which case the finite counts
  use rational comparisons. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T11:29:55Z
updated: 2026-12-26T11:45:48Z
---

# theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|_proof]]: Confine all simple paths above a fixed cost to the forward
images of a finite set. On an escaping ray a single source
at the largest qualifying level gives the exact count.

[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/evidence/_index|evidence/]]: Compare gains on actual integer paths with the ternary
offset recursion. Check strict thresholds, periodic site
deletion, and the fixed point contribution.

***

**Above any fixed positive cost, each qualifying escaping
component eventually adds exactly one target at every depth.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. For
positive odd $x$ set
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 d(x)=\ln(1+1/(3x)).
$$
Every such $Sx$ is in $U=\{x\ge1:\gcd(x,6)=1\}$. At a unit
$y\in U$ and integer $n\ge0$ put
$$
 L_n(y)=\max_{\substack{x\in U\\S^nx=y}}
          \sum_{i=0}^{n-1}d(S^ix),\qquad
 M_n(y)=y(1-e^{-L_n(y)}),\qquad Q_n=6\cdot3^n.
$$
Allow earlier visits. Both values start at zero. The maximum
exists, and $M_n$ is rational and periodic on $U$ with period
$Q_n$. Its value depends on $y$ modulo $3^{n+1}$.

Components are classes under meeting at possibly unequal dates.
In each component $E$ without a cycle the orbit of every start
escapes to infinity. For cyclic components $C$ write $P_C$ for
the set of odd sites on the cycle, $p_C=|P_C|$ for its least
odd period, and $C_1$ for the component of one. Set
$$
 \ell_E=\sup_{x\in U\cap E}\sum_{i\ge0}d(S^ix),\qquad
 \ell_C=\sum_{y\in P_C}d(y),\qquad \lambda_C=\ell_C/p_C .
$$
Then $\sum_E\ell_E+\sum_C\ell_C<\infty$.

For a real $t>0$ put
$$
 \begin{aligned}
 B_n(t)&=\{y\in U:L_n(y)>t\},\\
 A_n(t)&=\{y\in B_n(t): S^r y\ne y\ (1\le r\le n)\},\\
 e(t)&=\#\{E:\ell_E>t\}.
 \end{aligned}
$$
The sets are finite. For every fixed $t>0$ there are integers
$b_t,N_t$ such that for all $n\ge N_t$,
$$
 A_n(t)\subseteq A_{n+1}(t),\qquad |A_n(t)|=n e(t)+b_t.       \tag{1}
$$
The difference contains one site in each $E$ with $\ell_E>t$
and no other sites. The next difference in that component
consists of its $S$-image.

Put $V_n=U\cap[1,Q_n)$. For $n\ge1$ define
$$
 \begin{aligned}
 W_n(t)&=\#\{y\in V_{n+1}: L_n(y)\le t<L_{n+1}(y),\
                          S^r y\ne y\ (1\le r\le n+1)\},\\
 J_n(t)&=W_n(t)+\sum_{\substack{C\ne C_1\\p_C\le n+1}}
                         p_C[\lambda_C>t],\\
 J(t)&=e(t)+\sum_{C\ne C_1}p_C[\lambda_C>t].
 \end{aligned}                                                 \tag{2}
$$
Brackets are indicators. For each fixed $t>0$, eventually
$W_n(t)=e(t)$ and $J_n(t)=J(t)$. For **every** $n\ge1$ and
$t\ge2^{-n}$, each escaping component meeting $B_n(t)$
contributes at least one site to $W_n(t)$. This includes each
containing a unit $x$ with $d(x)>t$.

Every positive integer reaches one if and only if there are
strictly increasing integers $n_i\ge1$ and reals $t_i\to0$ with
$$
             t_i\ge2^{-n_i},\qquad J_{n_i}(t_i)=0.             \tag{3}
$$
One can require $e^{t_i}$ rational. For rational $e^t$ all
comparisons in the finite counts use rational arithmetic.

## What it says

A component whose supremum equals the threshold contributes
zero to the slope. A single zero in
(3) excludes escape for every unit $x$ with $d(x)>t_i$.
For an odd start divisible by three use its next odd site
instead. The test counts each detected extra cycle by its
number of odd sites when its mean exceeds the threshold.

## What it does not give

No bound on $N_t$ or sequence as in (3) is obtained. The
restriction in (3) matters. For fixed $n\ge1$, a threshold
below the least $L_n$ on $V_{n+1}$ makes $W_n$ vanish
regardless of what happens beyond the list.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
stabilizes the multiset of **ratios** between adjacent inverse
maxima above a fixed threshold. Here we threshold the maximum
itself at each ordinary unit.
[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_index|L13833]]
uses an offset at a ternary lift and compares it to a
representative at a shorter precision.
[[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]]
thresholds sums of reciprocal weights and obtains eventual
exact counts away from an exceptional set.
[[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|L15343]]
counts escaping components by the size of a small unit.
Here the cutoff is on accumulated correction. The count in
(1) is exact at every fixed positive threshold once the
depth is large enough.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for inverse maxima,
threshold counts and crossings, permanent winners, integer
slopes, meeting ratios, $L_n(y)>t$, and $M_n(y)/y$. The
comparison concerns this corpus only. No outside literature
search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. An Astra writer
supplied the level argument, finite test, and examples.
A separate Astra reader, independent of the writer and the
card author, read the whole argument and checked the cutoff
and threshold conventions. The card author (Astra) read the
whole text and derived the proof here, including the uniform
bound for simple paths and the calculation of the periodic
term. No independent verification record is filed.

**Dependency roles.** The proof is self-contained. The
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|offset recursion and simple path bound in L13828]]
and the [[theory/models_computation/L13780_rational_products_and_injective_orbits/_proof|common ray argument in L13780, §5]]
give related constructions. The latter allows all odd sources
and paths of at most the stated length.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/_proof|proof]]
check the last ternary digit in the predecessor test, the
single source at the largest qualifying level, and the use
of $n+1$ in both parts of (2). The
[[theory/models_computation/tao_power_rate/L15542_threshold_counts_of_inverse_maxima/evidence/_index|finite checks]]
compare path enumeration with the offset recursion, including
equalities at the threshold.

## Roadmap

The missing step in (3) is to force a zero at suitably small
thresholds. [[theory/models_computation/tao_power_rate/L15544_zeros_of_inverse_offset_counts/_index|The full count over all lifts]]
removes the cutoff on the threshold at a fixed depth.
