---
name: theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation
desc: |
  A bound using ordinary representatives turns a signed
  equation on ternary classes into a recurrence on positive
  integers with one mean constraint. Its free coefficients
  are indexed by escaping components. Their existence is
  not settled.
tags: []
sources: []
id: L15442
statement: |
  On positive integers let T(x)=x/2 on evens, (3x+1)/2 on
  odds, with slopes a(x)=1/2,3/2 respectively. Set d(x)=
  xa(x)/Tx, D(x)=prod_(j>=0) d(T^j x), kappa=ln(4/3)/2.
  On Z_3 let H be Haar probability, P choose the two affine
  maps fairly, K phi(y)=phi(2y)/2+(3/2)[y=2 mod 3]
  phi((2y-1)/3), omitting the second term off its domain.
  Let nu be the law of sum_(j>=1) 3^(j-1) 2^(-s_j) for
  positions s_j of ones in fair independent bits from one.
  Given real locally constant h and sup x^2|sigma(x)| finite
  with sigma real, take real linear functionals U on locally
  constant tests with U(1)=0 and
  U(phi-K phi)=H(h phi)+sum sigma(x)phi(x).
  Require cylinder values |U_r(i)|<=C(1/i+(1+r)^A/q)
  for q=3^r, 1<=i<=q, r>=0 and some C,A>=1. They correspond
  bijectively by w(x)=lim_r U_r(x) to real sequences with
  f(x)=xw(x) bounded, w(x)-a(x)w(Tx)=sigma(x) and natural
  mean b of f equal to -nu(h)/kappa. The mean and weak
  limiting law exist before imposing the mean constraint.
  The inverse is U(phi)=H(g phi)+lim_R sum_(x<=R)
  w(x)(phi(x)-H(phi)), g the unique locally constant solution
  of g-Pg=h-nu(h), H(g)=0. Uniformly in i,
  U_r(i)=w(i)+O((1+r)/q). To the particular sequence
  w_0(x)=sum_(j>=0) sigma(T^j x) prod_(0<=l<j) a(T^l x)
  add D(x)c_E/x on each escaping component E (paths meeting
  at possibly different dates), zero elsewhere, with bounded
  real coefficients and the stated mean constraint. On escape
  2^(-100)<D<1 and every E has positive density. Hence for
  h=-kappa, sigma=0 a solution exists iff some start escapes.
  Assuming the finite-place rational Subspace Theorem,
  q(U_r(i)-w(i))=-b ln q+o(ln q) uniformly in i and on
  bounded norms of f, x^2 sigma and g. This profile holds
  also for the centered series alone on classes modulo q
  supported on any fixed finite set of odd primes, with
  centering 1/q. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14125, L14130]
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_proof|_proof]]: Recover the integer recurrence by lifting one cylinder.
Construct the inverse by centered sums, then remove the
remaining functional by averaging the absolute value of
each iterated test over its full period.

[[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence/_index|evidence/]]: Compare iterated transfer on the cylinder basis with
positive integer orbits. Test a signed source and both
changes of cutoff using exact rational sums.

***

**The values on successively smaller cylinders around each
positive integer determine the entire signed functional.**
The integer equation leaves one coefficient per escaping
component, subject to one mean.

## Statement

On the positive integers take $T(2u)=u$, $T(2u+1)=3u+2$.
Let $a(x)$ be $1/2$ on evens and $3/2$ on odds. Put
$$
 \begin{aligned}
 d(x)&=\frac{xa(x)}{Tx},&
 G_j(x)&=\prod_{l<j}a(T^l x),\\
 D_j(x)&=\frac{xG_j(x)}{T^j x}=\prod_{l<j}d(T^l x),&
 D(x)&=\lim_{j\to\infty}D_j(x).
 \end{aligned}
$$
Here and below dates start at zero. Thus $d(x)=1$ on evens
and $d(x)=3x/(3x+1)$ on odds. Paths are in the same component
if they meet, possibly at different dates. Escape means
$T^j x\to\infty$.

On the ternary integers let $H$ be Haar probability. For real
locally constant functions use
$$
 \begin{aligned}
 Pg(x)&=\tfrac12 g(x/2)+\tfrac12 g((3x+1)/2),\\
 K\phi(y)&=\tfrac12\phi(2y)
   +\tfrac32{\bf1}_{y\equiv2\bmod3}\phi((2y-1)/3).
 \end{aligned}
$$
Omit the second term of $K$ outside its indicated class.
Division by two uses the ternary inverse. Write $\nu$ for the
law of $\sum_{j\ge1}3^{j-1}2^{-s_j}$, with $s_j$ the position
of the $j$th one in independent fair bits starting at position
one. Set $\kappa=\tfrac12\ln(4/3)$.

Fix a real locally constant $h$ and a real sequence $\sigma$
with $\sup_{x\ge1} x^2|\sigma(x)|<\infty$. Seek a real linear
functional $U$ on these tests with
$$
 U(1)=0,\qquad U(\phi-K\phi)=H(h\phi)+
                      \sum_{x\ge1}\sigma(x)\phi(x).              \tag{1}
$$
For $r\ge0$, $q=3^r$, write $U_r(i)=U({\bf1}_{i\bmod q})$.
Require, for **some** $C,A\ge1$ and all $r$,
$$
 |U_r(i)|\le C\left(\frac1i+\frac{(1+r)^A}{q}\right)
                       \qquad(1\le i\le q).                      \tag{2}
$$
The representative of zero is $q$. There is no assumption of
bounded total variation.

The solutions of (1)–(2) are in bijection with sequences $w$
on the positive integers satisfying
$$
 \begin{gathered}
  f(x)=xw(x),\qquad \|f\|_\infty<\infty,\qquad
  w(x)-a(x)w(Tx)=\sigma(x),\\
  b=\lim_{X\to\infty}\frac1X\sum_{x\le X} f(x)
     =-\frac{\nu(h)}{\kappa}.                                   \tag{3}
 \end{gathered}
$$
Already the first line gives existence of the mean and a weak
limiting law of $f$ on uniform positive starts through $X$.
The two directions of the correspondence are
$$
 \begin{aligned}
 w(x)&=\lim_{r\to\infty} U_r(x),\\
 U(\phi)&=H(g\phi)+\lim_{R\to\infty}
                  \sum_{x\le R}w(x)(\phi(x)-H(\phi)),\\
 g-Pg&=h-\nu(h),\qquad H(g)=0 .                                 \tag{4}
 \end{aligned}
$$
These equations determine a unique locally constant $g$.
Every solution satisfies
$$
       U_r(i)=w(i)+O((1+r)/q)\qquad(1\le i\le q).                 \tag{5}
$$

Set $w_0(x)=\sum_{j\ge0}G_j(x)\sigma(T^j x)$. This series
converges absolutely with $x$ times its absolute sum bounded
by $8\sup_y y^2|\sigma(y)|$. Write $b_0$ for the mean of
$xw_0(x)$ and $\mu_E$ for the mean of $\mathbf1_E D$ on all
starts for an escaping component $E$. The full list in (3) is
$$
 \begin{aligned}
 w(x)&=w_0(x)+\frac{D(x)}x\sum_E c_E{\bf1}_E(x),\\
 b&=b_0+\sum_E c_E\mu_E,\qquad \sup_E |c_E|<\infty .             \tag{6}
 \end{aligned}
$$
The coefficients are real. Each $\mu_E>0$ and
$\sum_E\mu_E\le1$. On escape $2^{-100}<D(x)<1$ and
$D(T^j x)\to1$. Elsewhere $D=0$.

### First-order term

Assume the finite-place rational Subspace Theorem for this
part only. As $q=3^r\to\infty$,
$$
      q\bigl(U_r(i)-w(i)\bigr)=-b\ln q+o(\ln q).                 \tag{7}
$$
The estimate is uniform in $1\le i\le q$ and over bounded
supremum norms of $f$, $x^2\sigma$, and $g$. It also holds with
$U_r(i)$ replaced by
$$
 W_q(i)=\lim_{R\to\infty}
          \sum_{x\le R}w(x)({\bf1}_{x\equiv i\bmod q}-1/q)
$$
for integers $q\to\infty$ supported on any fixed finite set of
odd primes. The series exists for every fixed odd modulus
without the additional assumption.

## What it says

When $\sigma=0$ and $h=-\kappa$, the required mean is one.
A single escaping component suffices, by taking its coefficient
$1/\mu_E$ and the rest zero. Conversely any solution forces
escape. If no positive start escapes, (1)–(2) have a solution
exactly for $-\nu(h)/\kappa=b_0$, and it is unique.

The integer used to read the limit matters. When a class
is split three ways, the lift at the same positive integer
can retain a nonzero value. The other two lifts have large
representatives and hence small entries. This gives a
recurrence on the actual integers without any positivity
condition on the tables.

## What it does not give

The result decides neither existence of an escaping component
nor existence of an additional cycle. A periodic path loses its
entire product even when its cycle misses one. The argument
also gives no effective rate for (7).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
uses the periods $K^j1$ to split reciprocal endpoint masses
into signed sources and paths.
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
reindexes centered harmonic sampling on odd starts for
specific densities.
[[theory/models_computation/tao_power_rate/L15320_lower_tail_of_one_ternary_residue/_index|L15320]]
detects the mean of $D$ by a lower tail and harmonic increments
at fixed shortcut duration.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
studies product measures on components, with a stopping
convention on cycles. Here (1) permits arbitrary signed
summable sources of the indicated order. The problem is to
recover all the functionals allowed by (2), including any
part whose limit at every integer vanishes.

[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the occupation of distinct segments more sharply
than the elementary estimate in the proof below. On escape
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
already bounds the sum of reciprocals by $171$.
We include the short estimate with $200$ to give the
numerical lower bound in (6) directly.

The
[[research/models_computation/moving_scale_hubs/residue_forcing|finite residue equation for exit components]]
uses a different averaging operator and forcing from an interval
cutoff. The
[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/_index|profinite ergodicity result in L14632]]
concerns measurable invariant functions and absolutely
continuous invariant probabilities.

**The search behind "new".** On 2026-12-26 a search of the
ledger, theory, research, and library covered Poisson equations
and tables, signed functionals, centered harmonic sums,
mean-zero tests, $K_j(2y)$, $U_r(i/2)$, $w(x)-a(x)w(Tx)$,
$3x/(3x+1)$, and $D_\infty(x)$. It did not locate this
classification. No external literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. An Astra writer gave
the equation, the integer correspondence, the component
parameters, and the first-order estimate in working notes.
A separate Astra reader checked these arguments, including the
cutoffs, lift at a fixed integer, and uniformity of (7).
The reader was distinct from the writer and the card author.
The card author (Astra) derived (1)–(7), including the law of
$f$ by first entrances and the explicit lower bound on escape.
No part of the proof rests on a reading of the notes alone.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the two total variation limits and positive head masses
for the uniform mean argument.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
compares a single odd class with all starts, both for
summability and for uniqueness. Only (7) uses
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
with one input of slope one and a fixed finite target set.
It assumes the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
held at claims checked. The progression comparison is used at
fixed positive margins. All three claim inputs are at tier 0.

## How to verify

In the [proof](_proof.md) check the sign of each change of
cutoff, the discarded lift even at representative $q$, and
the sign test at growing depth in the uniqueness argument.
The [[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/evidence/_index|finite checks]]
compare the adjunction with integer orbits and the class
equation with a direct cutoff calculation.

## Roadmap

The classification is complete under the stated hypotheses.
To rule out escape it would suffice to exclude a solution at
$h=-\kappa$, $\sigma=0$ with the bound (2).
