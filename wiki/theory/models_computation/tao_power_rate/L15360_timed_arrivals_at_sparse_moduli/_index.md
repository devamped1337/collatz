---
name: theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli
desc: |
  In many reduced classes with odd modulus below a fixed power
  of X, a positive fraction visit one but a vanishing fraction
  arrive in the usual time window. The modulus can be 2^p-1
  for every large odd prime p. This concerns deadlines.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
id: L15360
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers, binary log,
  and gamma=1-(log 3)/2. For integers B,V>=1 put R=BV.
  Draw independent uniform integers B<=b<2B and 0<=c<R/8,
  except where b is prescribed.
  (a) Let B,V tend to infinity. Fix arrays |f_v(u)|<=1 on
  integers V/2<=v<=2V, R/2<=u<=5R before the draw. Suppose
  for each fixed integer h>=1 the sum of f_v over any interval
  in any class mod h is o(R) uniformly in v, interval, and class.
  Then max_I |sum_(v in I) w_v f_v(bv+c)|/V
  tends to zero in mean square over b,c for intervals I of
  these indices, uniformly in prespecified weights |w_v|<=1.
  For (b)-(d) take positive integers n,D, put V=2^n,
  q=2^D b-1, X=2qV, and sample uniformly
  on [X/2,X) in class 2^D c mod q. Early means reaching some
  site <=2^r by (log X+s)/gamma. Reduced means q prime to six
  and c prime to q. Fix an integer C>=2^27 and A=16(C+1).
  (b) For n tending to infinity take D=16n, B=2^(CD),
  r=s=n/4. In probability the early fraction tends to zero
  and the joint sample law of the meeting component and any
  fixed finite list of eventual visit indicators tends in
  total variation to the limit for uniform positive starts
  through Y as Y tends to infinity. Components are defined by
  meeting at possibly different times. This persists conditional
  on reduction, giving at least a positive constant times BR
  distinct reduced pairs of class and modulus with errors
  tending uniformly to zero for each fixed list.
  (c) For odd prime p tending to infinity take n=floor(p/A),
  D=16n, B=b=2^(p-D), r=s=n/4, so q=2^p-1. The joint sample
  law in (b), averaged over c, tends in total variation to
  the natural law. This still holds after discarding o(R)
  intercepts so all remaining classes are reduced and their
  early fractions are uniformly o(1). For fixed a>=1 prime
  to three with ordinary visit density d_a>0 and any fixed
  0<eta<d_a, at least a positive constant times R distinct
  remaining classes have visitor fraction at a >= d_a-eta.
  These conclusions also hold restricting c to any class
  modulo any fixed h>=1, with the constant allowed to depend
  on h,a,eta. In (b),(c) q<=X^(1-1/(2(A+1))) eventually.
  (d) Assume the finite-place rational Subspace Theorem.
  Fix 0<delta<gamma. Take D tending to infinity,
  n=floor((gamma-delta)D), s=delta D/2, r=min(n/4,delta D/8).
  The probability and multiplicity conclusions of (b) hold
  for B=2^ceil(log n). The averaged law, discards, and counts
  in (c) hold with D=p, b=B=1.
  Both give log q/log X tending to 1/(1+gamma-delta).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14125, L14130, L14131, L14132]
created: 2026-12-26T09:00:30Z
updated: 2026-12-26T09:39:16Z
---

# theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|_proof]]: Bound the second moment on lines by grouping rational
frequencies by denominator. A negative starting value fixes
many odd steps in a positive lift. Compare the remaining
time to the time of the first tilted minimum.

[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/_index|evidence/]]: Check line lattices and Fourier energies, enumerate signed lifts
in full octaves, and bound the arithmetic margins at both scales.

***

**The uniform lower bound for arrivals in a central time
window fails when the odd prime factors can vary freely.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
All logs are binary. Set $\theta=\log 3$ and $\gamma=1-\theta/2$.
Two starts are in the same component if their paths meet, possibly
at different times. A visit to $a$ includes time zero. Write
$d_a$ for the natural density of its visitors. The natural law
of a label is its limiting distribution on uniform positive
integers through $Y$ as $Y\to\infty$.

**(a) Weighted sums on lines.** Let the integers $B,V$ both tend
to infinity, set $R=BV$, and take independent uniform integers
$$
 B\le b<2B,\qquad 0\le c<R/8.
$$
For each integer $v\in I_V=[V/2,2V]$ let $|f_v(u)|\le1$ on the
integers of $[R/2,5R]$. Suppose for every fixed integer $h\ge1$
that
$$
 \sup_{v,J,a}\frac1R
 \left|\sum_{u\in J,\ u\equiv a\bmod h} f_v(u)\right|=o(1),      \tag{1}
$$
where $J$ ranges over subintervals of $[R/2,5R]$. Then
$$
 \sup_{|w_v|\le1}\mathbb E_{b,c}\!
 \max_{I\subseteq I_V}
 \left|\frac1V\sum_{v\in I}w_v f_v(bv+c)\right|^2=o(1),          \tag{2}
$$
with $I$ ranging over intervals. The arrays and weights are fixed
before the draw. The interval can depend on it.

**Sampling convention for (b) to (d).** Set
$$
 V=2^n,\quad R=BV,\quad q=2^D b-1,\quad X=2qV.
$$
For each pair $b,c$ take the uniform sample
$$
 X/2\le x<X,\qquad x\equiv 2^D c\pmod q.
$$
It has $V$ members. Call the pair reduced if $(q,6)=(q,c)=1$.
Let $E$ be the fraction of this sample that reaches a site
at most $2^r$ by time $(\log X+s)/\gamma$. Let $P_a$ be the
fraction that ever visits $a$.

Fix an integer $C\ge2^{27}$ and put $A=16(C+1)$.

**(b) Varying modulus.** Take $n\to\infty$ through integers,
$D=16n$, $B=2^{CD}$, and $r=s=n/4$. Draw $b,c$ as in (a).
In probability over the draw, $E\to0$ and the sample law of
the component together with any fixed finite list of visit
indicators tends in total variation to its natural law. Thus
$P_a\to d_a$ for each fixed positive $a$.

Both conclusions persist conditional on reduction. For each
fixed list there are $\gg BR$ distinct reduced pairs of modulus
and residue with both errors uniformly tending to zero.

**(c) Prescribed modulus.** For every sufficiently large odd prime
$p$ take
$$
 n=\lfloor p/A\rfloor,\quad D=16n,\quad B=b=2^{p-D},
 \qquad r=s=n/4.
$$
Thus $q=2^p-1$. Average the joint sample law in (b) over
$0\le c<R/8$ with equal weights. This average tends in total
variation to the natural law. One can discard $o(R)$ intercepts
so that all remaining classes are reduced and $E=o(1)$
uniformly on them. The same limit holds for their average.

For every fixed positive $a$ prime to three and every fixed
$0<\eta<d_a$, there are $\gg_{a,\eta}R$ distinct remaining
classes with $P_a\ge d_a-\eta$. All these conclusions hold
also when $c$ is restricted to any one class modulo a fixed
integer $h\ge1$, allowing the implied constant to depend on $h$.

In both (b) and (c), eventually
$$
 q\le X^{1-\epsilon},\qquad \epsilon=\frac1{2(A+1)}.
$$

**(d) Smaller moduli.** Assume the finite-place rational
Subspace Theorem. Fix $0<\delta<\gamma$. For integer $D\to\infty$
take
$$
 n=\lfloor(\gamma-\delta)D\rfloor,\qquad
 s=\delta D/2,\qquad r=\min(n/4,\delta D/8).
$$
The probability and multiplicity conclusions of (b) hold for
$B=2^{\lceil\log n\rceil}$. The averaged law, discards, and
class counts in (c) hold for $D=p$ an odd prime and $b=B=1$,
including the restriction modulo fixed $h$. Both families have
$$
 \frac{\log q}{\log X}\longrightarrow\frac1{1+\gamma-\delta}.
$$
Thus for every fixed $\alpha>1/(1+\gamma)$ one can choose
$\delta$ so both families have $q\le X^\alpha$ eventually.

## What it says

Take target one, interval $(X/2,X]$, and no prescribed binary
bits. Let $H$ denote the first visit time to one. In a reduced
class the congruence excludes both endpoints. The empty parity
prefix has zero imbalance. Every fixed window with real $u_1<u_2$
$$
 u_1\sqrt{\log X}<H-\frac{\log X}{\gamma}<u_2\sqrt{\log X}
$$
ends before the deadline for large $X$, since $s$ grows
proportionally to $\log X$. Only $o(V)$ starts in the selected
classes visit one by then, even counting any visit. A lower
bound $c_0 X/q=2c_0 V$ for first visits in the window with
the extra condition $T^i x>2^{(H-i)/16}$ at each $0\le i<H$
is therefore impossible for fixed $c_0>0$. Parts (b) and (c)
alone give this conclusion without the Subspace Theorem.

## What it does not give

The construction does not disprove a uniform lower bound for
eventual visits without a deadline. In (c) and its version in
(d) only $p$ must be prime. The first moment argument controls
the average of the laws. Under the finite-place rational
Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_index|L15369 gives concentration for both prescribed families]].
For each fixed $a$, $P_a$ tends to $d_a$ in mean square over
the intercepts. This still gives no guarantee for each class.
No value of the density of visitors to one is inferred.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
proves the timed bound for fixed odd prime support under the
finite-place rational Subspace Theorem. The question
`q_arrival_moduli` in
`paper/parts/p06_certificates/scope_and_open_problems.tex`
asks to drop that restriction in
`theorem_b_densities` (3) of `paper/parts/front_matter/introduction.tex`.
Parts (b) and (c) give a negative answer. The small positive
power in
`landing_small_moduli` of
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
still allows arbitrary odd prime factors.
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
uses the same external input to treat classes weighted by
population at a given modulus. Part (b) controls eventual
visits on a particular thin set of classes while bounding the
proportion of early arrivals.

**The search behind "new".** On 2026-12-26 the search covered
the ledger, theory, research, and library Markdown for the
modulus question, unrestricted odd moduli, central time windows,
Mersenne moduli, and the exponent $1/(1+\gamma)$. The comparison
also used the three paper sections above. There was no separate
literature search.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied working
text gives the line argument for $B\ge V^3$ and both timing
constructions at $C=2^{200}$. An anonymous reader's report
checked the line argument and both families. Its independence
from the writer and card author is unestablished. One Astra
reader reconstructed the prescribed case. Another derived the
elementary constant and checked the line estimate. A third
derived the dyadic grouping and smaller-modulus extension.
The card author derived the line estimate, both residue
comparisons, the moving cutoff bounds, and the two sampling
arguments from the stated inputs, including the averaged law
for prescribed moduli by retaining the exact intercept interval.
The input proofs are taken at their recorded standing. No
independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the unrestricted label laws,
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
the time distributions for fixed hits and tilted minima, and
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
positivity of $d_a$ for $3\nmid a$ using only the modulus-one
case of the first-visit bound.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes congruences for (b) and (c). Only (d) uses
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
for one input with the first small entry retained. Its
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem input]]
uses fixed dimension and the places at infinity, two, three,
and the prime divisors of a fixed odd factor. The library
checked the statement and imports the theorem.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|dispersion and arrival proof]].
Check the timing margin before averaging and the distinction
between varying both coefficients and varying the intercept
alone. Run the [[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/main.py
```

## Roadmap

The counterexample leaves a gap between the small power with
a uniform timed estimate and the exponents excluded here.
It also leaves the unrestricted eventual-visit question
undecided.
