---
name: theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height
desc: |
  At two consecutive odd returns, bounded reciprocal weights can
  be grouped by eventual meeting after a cutoff at (4/3)^n.
  For smooth starts the cycle and escape profiles involve
  different Dickman integrals under the stated short interval
  estimate. Unrestricted starts need no such estimate.
tags: []
sources:
  - "Matomäki and Radziwiłł, Multiplicative functions in short intervals, Annals of Mathematics 183 (2016), Theorem 1"
id: L15516
statement: |
  Use positive shortcut T(2x)=x, T(2x+1)=3x+2, odd return S,
  shortcut duration H_m(x) to S^m x and kappa=ln(4/3)/2.
  In each component C under meetings at arbitrary dates label
  odd sites by r with r(Sx)=r(x)+1, modulo the odd period k_C
  for cyclic C and in the integers for escaping C. Let d_C
  be its natural density among all positive starts. For integer
  n>=1 put allowed odd sites returning to themselves within n
  odd steps on list 2, the rest on list 1. Omit endpoint one
  and the component of one on the label side, or keep both.
  Use all positive odd x<=X with prime factors <=exp(l), where
  X,l>=1 may be infinite. Put b=min(n,ln X/(2 kappa)),
  h=min(b,l). As h tends to infinity, uniformly for complex
  weights |w(x,e)|<=1 at e=0,1, the second norm of w(x,e)/x
  summed by S^(n+e)x on list j differs by o(h^(j/2)) from
  the second norm summed for x<=exp(2 kappa b) by (C,r(x)+e)
  on cyclic C for j=2 and escaping C for j=1. For every fixed
  delta>0 and all sufficiently large h one can retain common
  terms with identical groupings, duration differences within
  groups bounded by O_delta(h), and deleted positive second
  norms <=delta h^(j/2) on each side.
  Let A be the positive label vector at e=0 alone, P the
  forward shift. Set D_2=sum_cyclic d_C^2/k_C, D_1=sum_escape
  d_C^2. Let rho be the continuous Dickman function, one for
  0<=u<=1 and u rho'(u)=-rho(u-1) thereafter. Put R_2(b,l)=
  (integral_0^(2 kappa b) rho(t/l) dt)^2/4 and R_1(b,l)=
  (kappa/2) integral_0^(2 kappa b) rho(t/l)^2 dt. Then
  ||A||_2^2=D_j R_j(b,l)+o(h^j) and ||PA-A||_2=o(h^(j/2)).
  More precisely, for lambda=min(l,2 kappa b), b/lambda -> v
  possibly infinite, A/lambda on cyclic labels converges in
  first norm to d_C/(2 k_C) times integral_0^(2 kappa v) rho.
  On escapes put A(C,r) on [-r/lambda,(1-r)/lambda) on a
  separate line per C. The L^2 limit is kappa d_C rho(2 kappa u)
  on 0<u<v and zero elsewhere. Only the profile assertions
  with l<2 kappa b assume Matomaki and Radziwill's Theorem 1
  in Multiplicative functions in short intervals.
  [map: odd returns of positive shortcut T]
status: proved
tier: 0
depends_on: [L14133, L14135, L14169]
created: 2026-12-26T11:41:25Z
updated: 2026-12-26T11:41:25Z
---

# theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/_proof|_proof]]: Cut at a tilted minimum before cycle entry or on an
escaping path. Use another cut for observations before
that minimum. A short interval estimate and concentration
of the strict arrival count then give the profiles.

[[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/evidence/_index|evidence/]]: Compare the first visit to each target against all
concatenations at strict cuts. Check the contribution
of initial halvings and the integer inequalities.

***

**For reciprocal weights at two adjacent odd returns, the
starting height that matters for grouping by eventual meetings
is $(4/3)^n$.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers and write
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 H_m(x)=\sum_{i=0}^{m-1}g(S^ix)
$$
on positive odds. Thus $T^{H_m(x)}x=S^m x$. Logs are natural
unless a base is shown. Set $\kappa=\tfrac12\ln(4/3)$.

A component $C$ consists of starts meeting one another at
possibly different shortcut dates. Write $d_C$ for its natural
density among **all** positive starts. Each component either has
a cycle of least odd period $k_C$ or escapes to infinity.
Fix one odd reference path in each component. If $S^a x$ is
its $c$th site, put $r(x)=c-a$, reduced modulo $k_C$ on cyclic
components. Use the odd part for an even $x$. This gives the
label $(C,r(x))$. It does not depend on the choice of meeting,
since the reference path either never repeats or has eventual
period $k_C$. For odd starts, identical labels are equivalent
to agreement at all sufficiently late equal odd dates.

Fix integer $n\ge1$. Use either of the following conventions.
Omit endpoint one and omit its component in sums over components
and in label vectors, or keep both. In either convention take
**all** positive odd inputs, including multiples of three and
inputs in the component of one. The two lists of allowed
endpoints are
$$
 \mathcal Y_2(n)=\{y:S^i y=y\text{ for some }1\le i\le n\},
 \qquad
 \mathcal Y_1(n)=\{y:S^i y\ne y\text{ for }1\le i\le n\}.
$$
For $X,\ell\in[1,\infty]$ impose $x\le X$ and restrict the
prime divisors of $x$ to $q\le e^\ell$. Call the latter
restriction smoothness and include $x=1$. Put
$$
 b=\min\{n,\ln X/(2\kappa)\},\qquad
 Z=e^{2\kappa b},\qquad h=\min\{b,\ell\}.
$$
Use $t/\infty=0$ for finite $t$. All asymptotics below are
joint as $h\to\infty$.

### Comparison

For $e=0,1$ assign arbitrary complex $w(x,e)$ with
$|w(x,e)|\le1$. Sum $w(x,e)/x$ in each of two ways.

- On endpoints use $S^{n+e}x\in\mathcal Y_j(n)$ as the key.
- On labels require also $x\le Z$. Use $(C,r(x)+e)$ as the
  key, taking cyclic components for $j=2$ and escaping
  components for $j=1$.

The counting-measure second norms differ by $o(h^{j/2})$
uniformly over the weights. In fact, fix $\delta>0$. For all
sufficiently large $h$ there is a common set of terms $(x,e)$
with identical grouping under both rules. Within each group the
durations $H_{n+e}(x)$ differ by $O_\delta(h)$. On each side
the deleted terms with **positive** weights $1/x$ have second
norm at most $\delta h^{j/2}$ after grouping. The retained set
can be chosen independently of the complex weights.

### Positive profiles

On each label family let $A$ be the label vector at $e=0$
alone with $w(x,0)=1$. Let $P$ send the basis vector at
$(C,r)$ to that at $(C,r+1)$. Use all integer labels on escape,
placing zero at any empty label. Put
$$
 D_2=\sum_{C\ {\rm cyclic}}\frac{d_C^2}{k_C},\qquad
 D_1=\sum_{C\ {\rm escaping}}d_C^2 .
$$
Let $\rho$ be the continuous function equal to one on $[0,1]$
with $u\rho'(u)=-\rho(u-1)$ for $u>1$. Write
$$
 \begin{aligned}
 R_2(b,\ell)&=\frac14\left(\int_0^{2\kappa b}\rho(t/\ell)\,dt\right)^2,\\
 R_1(b,\ell)&=\frac\kappa2\int_0^{2\kappa b}\rho(t/\ell)^2\,dt .
 \end{aligned}
$$
For the profiles when $\ell<2\kappa b$ assume Theorem 1 of
Matomäki and Radziwiłł on short averages of real multiplicative
functions, in the form given in the [proof](_proof.md). Then
$$
 \|A\|_2^2=D_jR_j(b,\ell)+o(h^j),\qquad
 \|PA-A\|_2=o(h^{j/2}).
$$
In particular $R_j(b,\ell)\asymp h^j$, and
$R_j(b,\ell)=\kappa^2 b^j$ for $\ell\ge2\kappa b$.

More precisely, let $\lambda=\min(\ell,2\kappa b)$ and
$b/\lambda\to v\le\infty$. On cyclic labels $A/\lambda$
converges in first norm to
$$
 (C,r)\longmapsto \frac{d_C}{2k_C}\int_0^{2\kappa v}\rho(t)\,dt.
$$
On each escaping component put $A(C,r)$ on the interval
$[-r/\lambda,(1-r)/\lambda)$ on a separate copy of the real
line. The resulting functions converge in $L^2$ on the
disjoint union to
$$
 (C,u)\longmapsto \kappa d_C\rho(2\kappa u)\mathbf1_{\{0<u<v\}},
$$
with value zero outside the indicated interval.

## What it says

A cyclic component divides its long sum equally among finitely
many labels. In an escaping component the mass is spread across
a growing number of labels. This is why the square occurs
outside one integral and inside the other. The comparison
also keeps the relative durations needed for
[[theory/models_computation/tao_power_rate/L15517_one_character_for_two_inverse_sums/_index|the character bound]] and
[[theory/models_computation/tao_power_rate/L15518_high_moments_on_two_frequency_samples/_index|the high moments]].

## What it does not give

List one can contain starts that will reach a cycle. No
uniform time by which starts on the same label have met
is asserted. The comparison controls norms and a retained
grouping, with no identification of all finite endpoints.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]] treats the first visit at a
given odd count. [[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]] groups summable
sources by eventual meeting at equal dates.
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365]] filters short periods from a
corrected octave and counts triples. The positive limiting
constants occur in [[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_index|L14523]] for powers of
first-visit masses and [[theory/models_computation/tao_power_rate/L14536_two_scales_of_odd_return_counts/_index|L14536]] for changes
of threshold counts. Here the comparison allows arbitrary
bounded weights on both dates with a separate height cutoff,
and the smooth input constraint gives the two profiles.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library pages were searched for inverse mass,
odd levels, first visits at fixed depth, consecutive odd
returns, $M_n(y)$, smooth integers, and Dickman. The search
found the comparisons above. No outside literature search
was made.

## Standing

Recorded at tier 0. An Astra working text supplied the
comparison, cuts, and profiles. Two other Astra readers read
that argument independently of the writer and the card author.
The card author read the whole text and derived the comparison,
the duration bound on retained groups, the profile limits, and
the elementary prime estimates. The strict arrival, density,
and pair estimates are inputs. The short interval theorem was
read at its statement and is assumed where indicated. No
independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]] gives positivity
of each component density. The [[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_proof|strict arrival and first-visit
estimates in the proof]] of
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]] supply the tested row bound and
the uniform tail over cuts, including even intermediate sites.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] at initial count offset zero gives
agreement of labels under fixed translations.
[[../library/matomaki_2016_multiplicative_functions_short_intervals/theorem_1|Matomäki and Radziwiłł, Theorem 1]]
supplies short averages for the varying smooth indicators
with $2\le H\le N$ and fixed positive tolerance. Its library
read status is claims checked.

## How to verify

In the [proof](_proof.md) check the separate partition for
observations before the global minimum, the first-norm cost
of the transition band, and the norm scaling on the disjoint
lines. The [[theory/models_computation/tao_power_rate/L15516_odd_return_labels_at_a_variable_height/evidence/_index|finite check]] compares
cuts obtained by direct minimization and by concatenating
strict and weak pieces.

## Roadmap

The profile calculation leaves the densities and meeting
times undetermined.
