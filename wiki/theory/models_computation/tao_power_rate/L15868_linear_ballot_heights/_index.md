---
name: theory/models_computation/tao_power_rate/L15868_linear_ballot_heights
desc: |
  At a fixed cycle basin the running parity barrier admits
  a sharp exponential rate for linear deficits, both at
  an exact height and in the upper tail. The interior
  lower estimate uses the finite-place Subspace Theorem.
tags: []
sources:
  - "Corvaja and Zannier (2005), finite-place rational Subspace Theorem, p. 741."
id: L15868
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, binary log, theta=log 3,
  gamma=1-theta/2, c=theta/(2 gamma), B=log X, N=floor(B/gamma),
  D_i twice the odd count through i steps minus i, M_N the maximum
  D_i through N including zero. Fix a positive cycle C of least
  period P with m odd sites and put b=(P-theta m)/(gamma P).
  For v in [0,gamma] put R=1-cv and I(v)=R(1-H_2((1-v/gamma)/(2R)))
  with binary entropy. For positive x<=X in the basin of C with
  M_N=0 let A(h) count -D_N=h and F(h) count -D_N>=h. As X tends
  to infinity take integer h=N mod 2 with h/N tending to u
  in (0,gamma b). Then limsup log(F(h)/X)/N <= -I(u/b).
  Assuming the finite-place rational Subspace Theorem both
  log(A(h)/X)/N and log(F(h)/X)/N tend to -I(u/b).
  Use log 0=-infinity. The largest deficit on these surviving
  starts is gamma b N+O_C(1). At h/N tending to gamma b the same
  upper bound holds and the tail rate equals -gamma when
  h<=gamma b N-K_C for a sufficiently large constant K_C.
  For u>gamma b the tail is eventually empty. An extra positive
  cycle exists iff for arbitrarily large X some x<=X with M_N=0
  avoids one through N and has -D_N>2(1+gamma)/theta. In that
  case there is such a start for every large X. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13848, L13889, L15430]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15868_linear_ballot_heights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/_proof|_proof]]: Bound entry dates by the accumulated correction and
count inverse words at a fixed bias. A choice of the
last inverse gaps gives enough initial deficit for the
running barrier at the same exponential rate.

[[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence/_index|evidence/]]: Check both adjustable gaps by actual shortcut orbits.
At exact binary cutoffs build paths through one and
check the final deficit and every prefix.

***

**At a linear deficit of odd departures the exponential
rate is the same for a single admissible height and the
entire upper tail, on the stated arithmetic premise.**

## Statement

On positive integers let $T(2v)=v$, $T(2v+1)=3v+2$.
Write $J_i(x)$ for the odd count in the first $i$ steps,
$D_i=2J_i-i$, and $M_N=\max_{0\le i\le N}D_i$. Put
$$
 \begin{aligned}
 &\log=\log_2,\qquad \theta=\log 3,\qquad
 \gamma=1-\theta/2,\qquad c=\theta/(2\gamma),\\
 &B=\log X,\qquad N=\lfloor B/\gamma\rfloor .
 \end{aligned}
$$
Take a fixed positive cycle $C$ of least period $P$ with
$m$ odd sites. Put $b=(P-\theta m)/(\gamma P)$. For
$0\le v\le\gamma$ use binary entropy $H_2$ and set
$$
 R(v)=1-cv,\qquad
 I(v)=R(v)\left(1-H_2\left(\frac{1-v/\gamma}{2R(v)}\right)\right).
$$
In particular $I(\gamma)=\gamma$.

Count positive integers $x\le X$ in the basin of $C$
with $M_N(x)=0$. Let $A(h)$ count those with $-D_N=h$
and $F(h)$ those with $-D_N\ge h$. Use $\log 0=-\infty$.
As $X\to\infty$ take integers $h\equiv N\bmod2$ with
$h/N\to u\in(0,\gamma b)$. Then
$\limsup N^{-1}\log(F(h)/X)\le-I(u/b)$. Assuming the
finite-place rational Subspace Theorem,
$$
 \lim \frac1N\log(A(h)/X)=
 \lim \frac1N\log(F(h)/X)=-I(u/b).                              \tag{1}
$$

The following statements need no such hypothesis.
The largest deficit among these surviving starts is
$\gamma b N+O_C(1)$. For $u>\gamma b$ the tail is
eventually empty. At $u=\gamma b$ the upper bound still
holds, and $N^{-1}\log(F(h)/X)\to-\gamma$ if
$h\le\gamma b N-K_C$ for a sufficiently large constant
$K_C$.

A positive cycle other than $\{1,2\}$ exists if and
only if for arbitrarily large $X$ some positive $x\le X$
avoids one through $N$ and satisfies
$$
                     M_N=0,\qquad -D_N>2(1+\gamma)/\theta .
$$
In that case such a start exists for every large $X$.

## What it says

The correction accumulated after entry bounds the time
available for the prefix. At the extremal deficit an
initial string of halvings followed by cycle steps
already attains the tail exponent.

## What it does not give

Equation (1) sums over endpoints. It gives no relative
estimate, no exact height lower bound at the boundary,
and no witness to a nonrepeating escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
treats central thresholds without the running condition.
[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]]
gives rates for harmonic sums in one octave. Here the
count uses equal weights across the whole starting
interval and retains the running condition even for the
lower bound at a prescribed linear deficit.

**The search behind "new".** On 2026-12-27 the comparison
covered the ledger, theory, research, and library cards
for ballot counts, moderate deviations, $-D_N$, odd
departure deficits, and tilted gaps. No outside literature
search was made.

## Standing

Proved, tier 0, with (1) conditional as stated. Working
arguments supplied the entry cutoff and the lower
construction. The GPT-6 card author read the arguments
in full, derived the weighted upper estimate from the
positive-target bound, and reconstructed the exact
duration and barrier argument from the cited block
construction. The author used the input estimates at
their stated scopes without deriving them. No independent
verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** The three claims are tier 0.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction on distinct departures.
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
bounds the weighted inverse count at the fixed entry site
at bias $p=(1-u/(\gamma b))/(2R(u/b))$.
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
supplies the inverse block count and duration adjustment
for the interior lower estimate. Its entropy step uses
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through the binary window estimate at a power of three,
with places infinity, two, and three and fixed dimension
at each application. The library records claims checked.
Only the stated arithmetic input is assumed, with no
uniformity in the dimension.

## How to verify

Check the signs in (3) of the [proof](_proof.md), the
nonnegative coefficient of the odd count in the upper
bound, and the room for partial blocks after the first
two forward gaps. The
[[theory/models_computation/tao_power_rate/L15868_linear_ballot_heights/evidence/_index|finite checks]]
test the exact date selection, the two adjustable gaps,
and the barrier on actual paths.

## Roadmap

The rate at interior heights is established on the stated
premise. The existence of a path witnessing an extra cycle
is undecided by this criterion.
