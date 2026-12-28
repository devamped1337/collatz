---
name: theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts
desc: |
  For every positive shift up to X a fair stopping time gives
  the relative probability of permanent disagreement. The
  number of shifts below a fixed probability threshold has
  an explicit power exponent. Conditional labels include finite
  readings of time and odd count. The result assumes the
  finite-place rational Subspace Theorem.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L15409
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  two and three. Use T(2u)=u, T(2u+1)=3u+2 and J_t counting
  odd sites before date t. Use binary logs, theta=log 3,
  gamma=1-theta/2. For x,x+k set D_t=J_t(x+k)-J_t(x).
  Let tau be the first t of equal sites and D_t=0, infinity
  if none. On fair low bits of x let L(k)=lim E|D_t|,
  sigma=inf{t>=0:t-theta J_t(x)>=log k} and W_k the
  conditional limit of E(|D_t| given the prefix through sigma)
  as t tends to infinity. E W_k=L(k), and |D_sigma| tends
  to infinity in probability as k tends to infinity.
  Sample positive integers x uniformly through X or on [X,2X).
  Uniformly for integers 1<=k<=X as X tends to infinity, with
  H=log(X/k), Pi_X(k)=Pr(tau=infinity) is asymptotic to
  E erf(W_k sqrt(gamma/(1+H))). For log k=o(log X) this is
  asymptotic to 2L(k) sqrt(gamma/(pi log X)). For bounded H
  it tends to one.
  For a fixed finite set F of positive integers label each
  start by its first site in F, otherwise by its component
  under meeting at possibly different dates. Append a fixed
  finite quotient reading of (date,odd count) at that visit,
  or of the clock difference from a fixed reference at a
  meeting in the component. In the second case kill the least
  period vector (time,odd count) of any eventual cycle.
  Quotients may vary by base label. The natural label law nu
  exists in total variation, uniform within each quotient.
  Given tau=infinity the two labels tend in total variation
  to nu tensor nu. Unequal labels with finite tau have
  probability o(Pi_X(k)), uniformly in the same range.
  For a bounded real f with f=f composed with T off a finite
  set and natural variance V>0, the mean of (f(x+k)-f(x))^2
  divided by 2V is asymptotic to Pi_X(k) uniformly.
  For either statistic S, fixed 0<p<1 and 0<beta<=1,
  #{1<=k<=X^beta:S<=p}=X^(min(beta,sin^2(pi p/2))+o(1)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14401, L15406]
created: 2026-12-26T08:18:26Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_proof|_proof]]: Stop at the first contraction of the shift or a large gap.
On comparable scales, independent finite clock readings exclude
agreement. A comparison to fair deadlines then counts shifts.

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/evidence/_index|evidence/]]: Exhaust low words for four-row affine families. Recover the
terminal vectors from numerator lifts and compare them with
direct iteration even for shared factors and negative intercepts.

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases|phases]]: Bounded marks carrying two finite clock phases have means.
Centered marks decorrelate across separated scales and at shifts
comparable with the sampling length.

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|restart]]: Replacing a fair prefix by an integer experiment costs a summable
error. Most integers visit a bounded set near the drift date.
Widely separated counts then preclude agreement with high probability.

[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|trits]]: A prescription modulo any odd Q has arbitrarily small polynomial
cost in the joint endpoint law for a fixed list of affine inputs.
The intercepts are unrestricted and the slopes can share factors
with Q. A quantitative variant states its extra hypothesis.

***

**A fair experiment stopped when the first row contracts a shift
to unit size gives the relative probability that the two integer
rows never agree in both site and odd count.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two and three. Write $T(2u)=u$, $T(2u+1)=3u+2$ and
$J_t(y)=\sum_{0\le i<t}(T^iy\bmod2)$. All logs are binary,
$\theta=\log3$, $\gamma=1-\theta/2$. For $x,x+k$ put
$$
 D_t=J_t(x+k)-J_t(x),\qquad
 \tau=\inf\{t\ge0:T^t x=T^t(x+k),\ D_t=0\}.
$$
Use $\inf\varnothing=\infty$. Let $x$ be uniform on the positive
integers through $X$, or on the integers in $[X,2X)$. Put
$\Pi_X(k)=\Pr(\tau=\infty)$ in the chosen experiment.

To compute the comparison use independent fair low bits of $x$
instead, equivalently Haar measure on the dyadic integers. Stop at
$$
 \sigma_k=\inf\{t\ge0:t-\theta J_t(x)\ge\log k\}.
$$
Given this prefix let $W_k$ be the limiting conditional mean of
$|D_t|$ as $t\to\infty$. Explicitly order the two current sites
$V,W$ by higher and lower count, settling ties in a fixed order.
Then $V=3^gW+I$ with $g=|D_{\sigma_k}|$ and integral $I$.
Use $W_k=\psi(g,I)$, the limiting mean absolute count difference
of $z,3^g z+I$ on fresh fair bits with second count initially $g$.
We have $\mathbb E W_k=L(k)=\psi(0,k)$ and
$|D_{\sigma_k}|\to\infty$ in probability as $k\to\infty$.

For either integer sampler, uniformly for $1\le k\le X$,
$$
 \Pi_X(k)\sim\Phi(k,H)=
 \mathbb E_{\rm fair}\operatorname{erf}
     \left(W_k\sqrt{\gamma/(1+H)}\right),\qquad H=\log(X/k),
$$
where $\operatorname{erf}(y)=2\pi^{-1/2}\int_0^y e^{-v^2}\,dv$.
For $\log k=o(\log X)$ this gives
$\Pi_X(k)\sim2L(k)\sqrt{\gamma/(\pi\log X)}$.
For bounded $H$ the probability tends to one.

Fix a finite set $F$ of positive integers. Record the first
visited site in $F$ including date zero, or on no visit record
the meeting component $C$. Components join paths meeting at any
two dates. Keep the two label types disjoint. Write
$B_t(y)=(t,J_t(y))$ and append one of the following clock readings.

* At a visit at date $t$ take $B_t(y)$ in any finite quotient of
  $\mathbb Z^2$.
* For each component fix a reference $z_C$. If $T^t y=T^u z_C$,
  take $B_t(y)-B_u(z_C)$ in any finite quotient of
  $\mathbb Z^2/\Gamma_C$. Use $\Gamma_C=\{0\}$ on a nonperiodic
  tail and $\Gamma_C=\langle(p_C,q_C)\rangle$ on a cycle of least
  period $p_C$ with $q_C$ odd steps per period.

The quotient is fixed per base label and may be trivial. The
resulting label $\Lambda$ has a natural law $\nu$ in total
variation, uniform within each quotient. Uniformly over the
shifts above,
$$
 \begin{aligned}
 \mathcal L(\Lambda(x),\Lambda(x+k)\mid\tau=\infty)
      &\longrightarrow\nu\otimes\nu
      \quad\text{in total variation},\\
 \Pr(\Lambda(x)\ne\Lambda(x+k),\ \tau<\infty)&=o(\Pi_X(k)).
 \end{aligned}
$$
For any bounded real $f$ with $f(y)=f(Ty)$ outside a finite set
and natural variance $V>0$, let
$E_X(k)=\mathbb E_x(f(x+k)-f(x))^2/(2V)$. Then
$E_X(k)\sim\Pi_X(k)$ uniformly. For $S_X=\Pi_X$ or $E_X$,
$0<p<1$ and $0<\beta\le1$ fixed,
$$
 \#\{1\le k\le X^\beta:S_X(k)\le p\}
     = X^{\min(\beta,\sin^2(\pi p/2))+o(1)} .
$$

## What it says

At threshold $1/2$ the number of qualifying shifts through $X$
is $X^{1/2+o(1)}$. The comparison is individual even where the
probability is of order $1/\sqrt{\log X}$. A visit label can
include, for example, the parity of its arrival date.

## What it does not give

Permanent disagreement permits a meeting at unequal dates or
with unequal counts. Even two paths reaching one can disagree
permanently. The count gives an exponent, with no leading
constant or classification of the exceptional shifts. The
result decides neither convergence of every orbit nor existence
of a second component.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
covers fixed affine parameters.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
already gives the moving small-intercept survival law and base
labels, also with a prescribed ternary class.
[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
treats mean square over shifts and
[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_index|L14677]]
sums short shifts.
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
gives a product limit for invariant marks at comparable shifts.
The individual stopping formula here covers polynomial shifts
up to the sampling scale. The two clock phases give conditional
independence even after recording finite clock readings. Using
arbitrarily large finite quotients also handles the comparable
endpoint in the probability formula.

For $x$ uniform among the integers of $XI$ with $I$ a
fixed compact interval of positive length in $(0,\infty)$,
[[theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/_index|L15790]]
uses the single date $m=\lfloor(\log_2 X)/\gamma\rfloor$
under the same Subspace Theorem hypothesis. Uniformly
for $1\le k\le X$, the probabilities of failing to agree
by $m$ on fair bits and on integers are both asymptotic
to the probability of permanent disagreement on
integers. All three tend to one when
$\log_2(X/k)=O(\sqrt{\log_2 X})$.

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
allows much larger moduli supported on fixed odd primes with an
$o(1)$ comparison. The [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/trits|supporting estimate]]
here gives every fixed inverse power of the observation time
for arbitrary odd moduli with $\log Q\le n^\rho$ for fixed
$0<\rho<1$ at time $n$ and bounded lists.
The growing-list estimate there is a separate implication with
an explicit additional hypothesis.
[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
identifies the unit carries in the earlier digit argument.
Here the frequency can involve every odd modulus. The argument
uses several cells per scale.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages were searched for permanent failure,
disagreement, coalescence, clock readings, translates, marks,
odd moduli, carries and shift thresholds. The comparison also
included the pair and shift arguments in
`paper/parts/p02_two_starts/pair_law.tex` and
`paper/parts/p02_two_starts/shifts_and_residues.tex` and
the statements on late synchronization in David Leen,
*Late synchronization and the geometry of Collatz families*,
Sections 6–10. This is a comparison with the material examined.
No outside priority is asserted.

## Standing

Recorded at tier 0. An Astra writer supplied the statements and
arguments in a working text. Separate Astra readers independent
of the writer and the card author examined the large-shift
comparison with diverging $H$, counting, the two-phase argument
and an earlier label argument for comparable shifts. Further
Astra readings of odd moduli and growing lists had prior exposure
to related digit arguments. The Astra card author read the text
and derived the stopping, phase, quotient, count and erasure
arguments here, including the fixed-dimensional treatment of
the top digit group. The earlier readings do not cover every
change of proof. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies the fair relative tail for integral moving pairs.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
supplies the metric, waiting and drift estimates, the move
clock argument and backward code used for phases, and the
fair deadline bound and count. These inputs were read for their
stated roles. The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem, Evertse and Ferretti (1.1)]]
is assumed over $\mathbb Q$ at infinity, two and three, with
coordinate forms except for one sum at two and $\epsilon=1/12$.
It supplies finitely many proper subspaces for fixed digit
dimension, hence erasure in the integer comparisons. The fair
gap assertion also uses the resulting integer theorem. The
library reading is at statement level. The published theorem
was not rederived.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_proof|proof]]
check the $1/\sqrt{1+H}$ lower bound before summing errors and
the order of limits at comparable shifts. In
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases|the phase argument]]
check that the integral ranks give nested grids and that the
phase change exactly compensates a count change.
The [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/evidence/_index|finite check]]
reconstructs all lifts of the terminal sites with shared factors
between slopes and modulus.

## Roadmap

The comparison reduces more precise counts of integer shifts to
the distribution of the fair gap and intercept at contraction.
A quantitative lower tail for this gap could bound the speed of
convergence at comparable shifts.
