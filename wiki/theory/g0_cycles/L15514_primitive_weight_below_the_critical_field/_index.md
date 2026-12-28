---
name: theory/g0_cycles/L15514_primitive_weight_below_the_critical_field
desc: |
  Below the critical field the logarithm of the primitive
  partition sum divided by the square root of the odd count
  tends to minus infinity. The large-denominator limit holds
  through every fixed multiple of the inverse square root
  window. Primitive balancing fields lie farther below critical.
tags: []
sources: []
id: L15514
statement: |
  Use natural h=log 2, G=log 3, theta=G/h. Fix beta>0. For r>=1
  sum exp(-beta h(K-r)) b^t over primitive binary words (no proper
  power) of length K and weight r with theta J_i>=i for the number
  J_i of ones in every prefix of length i. Count distinct surviving
  rotations separately. Here b is the reduced positive denominator
  of the negative shortcut fixed point of L15512. Call the sum
  Z_r^pr(t) and normalize it to probabilities. Set S(1)=0,
  S(x)=x log x-(x-1)log(x-1) for x>1, x*=min(theta,1/(1-2^-beta)),
  t_c=-(S(x*)-beta h(x*-1))/G. Assume the finite-place rational
  Subspace Theorem for dimension at least two, Levin Theorem 3.2,
  and Evertse-Schlickewei-Schmidt Theorem 1.1 as in L15512.
  For each fixed real t<t_c, log Z_r^pr(t)/sqrt r tends to minus
  infinity, with -log Z_r^pr(t)=O_(beta,t)(sqrt(r)(log r)^(3/2)
  /loglog r) on an infinite sequence. For every fixed A>0,
  (K/r,log b/r) converges in probability to (x*,G) uniformly for
  |t-t_c|<=A/sqrt r. For fixed 0<eps<G/2 and each r admitting
  words on both log b/r<eps and log b/r>G-eps, let t_r^pr equate
  the two sums. It exists uniquely. Along all such horizons,
  including the infinite sequence above for all large indices,
  sqrt r (t_c-t_r^pr) tends to infinity.
  [map: shortcut T on negative rationals]
status: proved
tier: 0
depends_on: [L15512, L15513]
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15514_primitive_weight_below_the_critical_field

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_proof|_proof]]: A reversed gap word fixes a congruence on its start.
Use spacing of starts to sum denominator ranges near
length r. Away from r use fixed denominators and an
entropy bound. A surviving rotation gives the lower tests.

[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence/_index|evidence/]]: Compare primitive prefix counts to surviving rotations.
Test the diameter and spacing inequalities for windows
of reversed odd gaps, including windows longer than a lap.

***

**At any fixed subcritical field the primitive sum loses more
than every fixed multiple of $\sqrt r$ in its logarithm.**

## Statement

Use natural logarithms. Put $h=\log 2$, $G=\log 3$, and
$\theta=G/h$. Fix $\beta>0$. Take binary words with exactly
$r\ge1$ ones, length $r\le K\le\lfloor\theta r\rfloor$, and
$J_i$ ones in the first $i$ letters. Require
$\theta J_i\ge i$ for every prefix. This is strict for nonempty
prefixes since $\theta$ is irrational. Keep only primitive words,
meaning words that are no proper power. Count each distinct
rotation passing the test separately.

Let $b$ be the positive reduced denominator of the negative
rational shortcut fixed point with this word of departure
parities, as in [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
For a real field $t$ define
$$
                 Z_r^{\rm pr}(t)
                =\sum_W e^{-\beta h(K-r)} b^t .
$$
This normalization gives $1^r$ weight one before removing
powers. The sum is positive, since $1^r0$ qualifies for
$r\ge2$ and $1$ qualifies for $r=1$. Divide by the sum for
the probability law. Write
$$
 \begin{aligned}
 S(1)&=0,\qquad S(x)=x\log x-(x-1)\log(x-1)\quad (x>1),\\
 x_*&=\min\{\theta,(1-2^{-\beta})^{-1}\},\\
 -G t_c&=\max_{1\le x\le\theta}\{S(x)-\beta h(x-1)\}
         = S(x_*)-\beta h(x_*-1).
 \end{aligned}
$$
Assume the three Diophantine inputs of L15512 stated below.

For every fixed $t<t_c$,
$$
            \frac{\log Z_r^{\rm pr}(t)}{\sqrt r}
                         \longrightarrow-\infty.                 \tag{1}
$$
Along an infinite sequence,
$$
            -\log Z_r^{\rm pr}(t)
                \ll_{\beta,t}\frac{\sqrt r(\log r)^{3/2}}
                                     {\log\log r}.                 \tag{2}
$$
For every fixed $A>0$,
$$
   (K/r,\log b/r)\longrightarrow (x_*,G)
       \quad\text{in probability uniformly in }|t-t_c|\le A/\sqrt r.
                                                                    \tag{3}
$$
Fix $0<\epsilon<G/2$. Let $t_r^{\rm pr}$ be the field equating
the sums over $\log b/r<\epsilon$ and $\log b/r>G-\epsilon$
when both sets are nonempty. It is unique on those horizons,
which include the sequence of (2) for all sufficiently large
indices. Through all such horizons,
$$
                  \sqrt r\,(t_c-t_r^{\rm pr})
                        \longrightarrow\infty.                    \tag{4}
$$

## What it says

A primitive history close to length $r$ has few zeros. The
minority count estimate makes the combined cost in those
zeros and the logarithm of the denominator exceed the square
root scale. A count over all denominators in each size range
preserves that gain when the individual weights are summed.
The critical statement includes $x_*=\theta$.

## What it does not give

The estimates need no hypothesis on the prime factors of $r$.
They do not give (2) for every $r$, a limit of
$r^{-1}\log Z_r^{\rm pr}$ below criticality on all sequences,
or a crossing at every sufficiently large $r$. The words
describe negative rational cycles only.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
constructs negative cycles at prescribed divisors of their
word numerators. The
[[research/models_computation/tao_power_rate/critical_cycle_counts|critical cycle counts]]
treat a prescribed denominator near the critical odd proportion.
Here the sum covers all denominators and lengths at fixed odd
count. The gain is the divergent factor in (1), which allows
every fixed window constant in (3) and forces (4). The reverse
estimate (2) records the scale of the examples.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for primitive pressure,
primitive partition sums, denominator weights, negative cycles,
critical and balancing fields, prefix surplus, $\theta J_i$,
and Sharma. This is an internal comparison. There was no
outside literature search or priority check.

## Standing

Author-recorded at tier 0. An Astra writer gave the argument
in a working text using the denominator ensemble credited there
to S. Sharma. Two Astra readers examined the application
independently of that writer and the Astra card author. The
card author read and derived the full argument, including the
count with a common spacing condition, and used the readers'
two-variable estimate for the endpoint. No outside pressure
result is assumed. No independent verification record is filed.

**Dependency roles.** [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
supplies the cycle formula and the divergent square root bound
for the minority count plus log denominator. It assumes the
fixed-dimensional rational Subspace Theorem, Levin's Theorem
3.2, and Evertse, Schlickewei, and Schmidt's Theorem 1.1,
all with claims checked and proofs unverified. We also use
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the rational Subspace Theorem]]
directly at infinity, two, and three in dimension two to
bound the prefactor as $K/r$ approaches $\theta$.
[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|L15513]]
gives the majority-one examples in (2) and the existence
of infinitely many horizons in (4).

## How to verify

In the [[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_proof|proof]] compare denominator
spacing for a single divisor with spacing for the entire
size range. Check the order of applying the two counts near
length $r$ and elsewhere. The
[[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence/_index|finite tests]]
check the prefix convention, surviving marks, and inequalities
for reversed gaps.

## Roadmap

A uniform subcritical limit would need control of small
denominators at individual horizons. The upper estimate
alone supplies no such histories.
