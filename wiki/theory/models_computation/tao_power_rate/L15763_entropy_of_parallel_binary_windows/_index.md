---
name: theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows
desc: |
  Parallel windows of binary digits have a common number
  of independent Haar coordinates on each component with
  odd steps. That number controls both directional entropy
  and the information needed to specify the starting residue.
tags: []
sources:
  - "D. J. Rudolph, ×2 and ×3 invariant measures and entropy (1990), circle statement on p. 395"
id: L15763
statement: |
  Use the shortcut T(2x)=x, T(2x+1)=3x+2. Sample a uniform
  date t in a prefix of one escaping positive orbit or a full
  least-period positive cycle, of length N tending to infinity.
  Let w be the two-sided departure parity string at t, X the
  site, L an integer tending to infinity and s uniform in [0,L)
  independently. For fixed m and arbitrary nonnegative integer
  offsets d_j depending on N take y_j=shift^(d_j+s) w and
  z_j=iota(X/2^(d_j+s)) in the six-solenoid of (1).
  Assume Rudolph's circle dichotomy for 2 and 3. Any weak
  limit of (w,y,z) is invariant under F,D of (2). On almost
  every joint ergodic component the tape laws mu,nu of w,y
  are independent and shift-ergodic. For p=mu[1]>0 the
  integer rows of zero doubling entropy under the law of
  z given w_0=1 form a saturated lattice of corank r.
  In a unimodular basis beginning with that lattice the
  last r coordinates are independent Haar, independent of
  the rest and both tapes on the full component. With binary
  logs, theta=log 3, a=-(u+v), b=u p, entropy of F^u D^v
  is |u| h(mu)+|u+v| h(nu)+r((a+theta b)_+ +(-a)_+
  +(-theta b)_+) for all integers u,v. At p=0 it is
  |u+v| h(D). For d_j=(j-1)L, limsup H(X mod 2^(mL))/L
  on the subsequence is at most the component mean of
  sum_j (r_j-r_(j-1)) h(nu_j), with prefix coranks r_j,
  r_0=0, r_j=j at p=0, and single tape marginals nu_j.
  If the limiting w law is ergodic, and on prefixes mL=o(N),
  this bound is h(mu) E r and also bounds limsup
  gamma_N log(gamma_N N)/L for gamma_N=Pr(X<2^(mL)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/_proof|_proof]]: Apply the circle dichotomy after inducing on odd steps.
Count distinguishable Haar states at three places, then
code each new block from its digits or its parities.

[[theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence/_index|evidence/]]: Decode the next block at every cut of a binary period.
Compare three local expansions with the rational heights
of forward and reversed multiplier paths.

***

**A lost direction among parallel windows removes a whole
term from the information bound for the starting integer.**

## Statement

Use binary logs and $\theta=\log 3$. Take either the first
$N$ departures on one unbounded positive shortcut orbit or a
whole positive cycle of least period $N$, with $N\to\infty$.
At a uniform departure $t$ write $X=x_t$ and let $w$ be the
two-sided string of parities centered at $t$. Continue a
cycle periodically. On a ray use the actual future and any
fixed binary padding before date zero. Write $\sigma$ for
left shift.

Use the compact group
$$
 S=(\mathbb R\times\mathbb Q_2\times\mathbb Q_3)/
       \Delta\mathbb Z[1/6],\qquad
 \iota(x)=[x,0,0],\qquad A z=2z,\quad Bz=3z.                    \tag{1}
$$
For fixed $m\ge1$, take arbitrary integers $d_j\ge0$
depending on $N$, $1\le j\le m$. Independently draw $s$
uniformly from $0,\ldots,L-1$ with integer $L\to\infty$.
Set $y_j=\sigma^{d_j+s}w$ and $z_j=A^{-d_j-s}\iota(X)$.

**Splitting.** Assume Rudolph's circle dichotomy for doubling
and tripling. Every subsequential weak limit of $(w,y,z)$
is invariant under the commuting transformations
$$
 \begin{aligned}
 F(w,y,z)&=(\sigma w,\sigma y,A^{-1}B^{w_0}z),\\
 D(w,y,z)&=(w,\sigma y,A^{-1}z).                               \tag{2}
 \end{aligned}
$$
On almost every joint ergodic component, $w$ and the vector
$y$ have independent, shift-ergodic laws $\mu,\nu$.
Write $p=\mu[w_0=1]$. If $p>0$, let $K$ consist of integer
rows $v$ for which $vz$, under the component law given
$w_0=1$, has zero entropy under $A$. Then $K$ is saturated,
so a basis extends to a unimodular row basis. In such
coordinates the last $r=m-\operatorname{rank} K$ entries
are independent Haar on $S$, independent of the first
entries and of both strings jointly, without conditioning
on the first bit.

**Entropy.** Write $h$ for entropy rate, using the
Kolmogorov-Sinai entropy for transformations. For
$u,v\in\mathbb Z$ take $a=-(u+v)$, $b=up$. At $p>0$,
$$
 h(F^uD^v)=|u|h(\mu)+|u+v|h(\nu)
     +r\big((a+\theta b)_++(-a)_++(-\theta b)_+\big).           \tag{3}
$$
The subscript $+$ means positive part. At $p=0$ the
answer is $|u+v|h(D)$.

**Consecutive bands.** Take $d_j=(j-1)L$. Write $r_j$
for the same corank on the first $j$ coordinates,
$r_0=0$, using $r_j=j$ only as a bound at $p=0$. Write
$\nu_j$ for the marginal of $y_j$. Along the chosen
subsequence, with expectation over joint components,
$$
 \limsup\frac{H(X\bmod 2^{mL})}{L}
 \le \mathbb E\sum_{j=1}^m(r_j-r_{j-1})h(\nu_j).              \tag{4}
$$
If the limiting $w$ law is ergodic and either these are
cycles or $mL=o(N)$, the right side equals $h(\mu)\mathbb E r$.
It also bounds $\limsup \gamma_N\log(\gamma_N N)/L$,
where $\gamma_N=\Pr(X<2^{mL})$ and zero mass costs zero.

## What it says

In the last case $p\ge1/\theta$ and
$h(\mu)\le H_2(1/\theta)<1$ for binary entropy $H_2$.
For two bands with $L\sim\log N$ and $\gamma_N\to1$,
rank two must therefore have positive component mass.
For example, a diagonal joining of two Haar windows has
only rank one.

## What it does not give

The hypotheses need not hold for an escaping orbit.
No bound on sites above the displayed bits is obtained.
Arbitrarily high offsets can give zero coordinates on a
whole sequence. Zero doubling entropy need not be treated
as atomicity. Neither cycles nor escape are excluded.

## What was on file and what is new

The
[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|report on binary digits of confined segments]]
uses a single circle projection on odd sites and obtains
a Lebesgue part. Here the windows move together, and
integral relations between them enter the rate.
[[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_index|L14162 samples one row from an ergodic source of positive entropy]]
and proves an almost sure product law for blocks.
Here the two time averages originate on one deterministic
list. The component mean in
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023 concerns a ternary record]],
whereas (4) charges the delayed parities only when the
binary rank increases.

**The search behind "new".** The 2026-12-26 comparison
covered the ledger, theory, research, and library for
"solenoid", "moving binary windows", "parallel binary",
and "Rudolph". The supplied argument also points to
*Binary windows of Collatz orbits* (rStation paper 170)
for single windows. That comparison was not checked
independently. No literature search or external priority
claim is made.

## Standing

Proved at tier 0, recorded by Plasma AI. A working text
by GPT-6.3 Astra supplied the splitting, directional
formula, and coding argument. A Gemini Neon (XHigh)
reader independent of that writer and the card author
examined the source proof, including the odd section,
relative entropy, and change of coding by component.
The card author derived the proofs below, using the circle
statement and a direct estimate with binary digits for the
zero rows. A second nonauthor reader using GPT-6.3 Astra
checked the proof against the source and the library
statement and ran the short evidence checks.
No independent verification record or formal proof is claimed.

**Dependency roles.** The library records
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Rudolph's circle statement]]
as claims checked. Its proof is taken as given. Applied to
each projected row on the odd section, it gives zero
doubling entropy unless the circle law is Lebesgue.
The argument uses standard ergodic decomposition, the
ergodic theorem, and finite-alphabet entropy facts.
The comparisons above supply no premises.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/_proof|proof]]
check the extra independence against the two strings,
the directions with negative exponents, and the finite
choice of a decoder. The
[finite checks](evidence/_index.md) test the lifts and
decoding identities.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence/main.py
~~~

## Roadmap

A further restriction on rank would need information about
the actual joint laws of the moving windows. Marginal
uniformity does not rule out a relation.
