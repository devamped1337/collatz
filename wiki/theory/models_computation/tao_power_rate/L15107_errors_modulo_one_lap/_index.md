---
name: theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap
desc: |
  Project every segment error modulo the ordinary lap.
  Infinite local growth occurs only at zero under universal
  convergence. Escape adds a perfect null set of dimension one.
  An extra cycle makes the unrestricted spectrum the whole circle.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15107
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let E_n(x) be
  log_2(2^n T^n(x)/(x 3^j)) with j odd departures in n steps.
  Let pi project to the circle of length log_2(4/3). Close pi E_n(x)
  over all x,n>=0 with x positive to get D, or require all n+1
  sites distinct before closure to get S. For closed F, arc I, and
  h decreasing to zero set M(F,I)=sqrt(ln(1/h)) times the length
  inside I within h of F. Let B(F) consist of points where M(F,I)
  tends to infinity for every open arc I containing the point.
  Let E be all unbounded starts. Components are paths meeting
  at possibly unequal dates. For any union A of unbounded
  components let F_A be the closure of pi lim_n E_n(x) over A,
  and S_A the closure using only x in A prime to six. The limits
  exist. S has length zero, B(S)={0} union S_E, and at each
  other point M(S,I) stays bounded for some neighborhood I.
  If E is nonempty, B(S) is perfect of Hausdorff dimension one.
  D=S if 1,2 is the only cycle and D is the circle otherwise.
  Thus every start reaches one iff B(D)={0}. The empirical measure
  of pi lim_n E_n(x) for x in A through X with weight 1/X converges
  on arcs to an atomless measure tau_A of mass the natural density
  of A. For absolute c,C>0, uniformly over A,I,
  c tau_A(I)-o(1) <= M(S_A,I) <= M(F_A,I) <= C tau_A(I)+o(1).
  Use the finite-place rational Subspace Theorem for separation
  and the inverse law. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13897, L14135, L14150, L14158, L14174, L15106]
created: 2026-12-25T19:39:25Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof|_proof]]: Disjoint pieces of translated first-visit laws give divergence.
A compact arc off the limiting phases has only finitely many
relevant endpoints. Group infinite paths by a logarithmic
label to compare their neighborhood lengths with escape mass.

***

**One closed set of errors detects both ways a positive
orbit could miss one. No endpoint data are required.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ and let $J_n$ count odd
departures from $x$ in $n$ shortcuts. Project the error

$$
 \mathcal E_n(x)=\log_2\frac{2^nT^nx}{3^{J_n}x}
$$

by $\pi$ onto the circle of circumference $d=\log_2(4/3)$,
the error of one lap through $1,2$. Close the set for all
positive starts and $n\ge0$ to get $\mathcal D$. Requiring
$x,\ldots,T^nx$ distinct before taking the closure gives
$\mathcal S$. With arc length and closed neighborhoods put

$$
 M_\epsilon(F,I)=\sqrt{\ln(1/\epsilon)}\,|F_\epsilon\cap I|,
 \qquad
 B(F)=\{s:M_\epsilon(F,I)\to\infty
               \text{ for every open arc }I\ni s\}.
$$

For an escaping start, one whose orbit is unbounded, write
$e(x)=\lim_n\mathcal E_n(x)$. For any union $A$ of escaping
components, let $S_A$ be the closure of $\pi e(x)$ on $x\in A$
prime to six and $F_A$ its counterpart using all $x\in A$.
A component consists of paths meeting at possibly unequal dates.
Write $E$ for all escaping starts.

The set $\mathcal S$ is null and
$B(\mathcal S)=\{0\}\cup S_E$. At every other point the
normalized lengths for $\mathcal S$ stay bounded on some
neighborhood. If $E$ is nonempty then $B(\mathcal S)$ is
perfect and has Hausdorff dimension one. The set $\mathcal D$
equals $\mathcal S$ if $1,2$ is the only cycle and is the
whole circle otherwise. Thus

$$
 \text{every positive integer reaches one}
 \quad\Longleftrightarrow\quad B(\mathcal D)=\{0\}.
$$

The empirical measures on $\pi e(x)$ for $x\in A$ through $X$,
with mass $1/X$ per start, converge on arcs to an atomless
measure $\tau_A$ of mass the natural density of $A$. Uniformly
over $A$ and arcs $I$ there are absolute $c,C>0$ with

$$
 c\tau_A(I)-o(1)\le M_\epsilon(S_A,I)
 \le M_\epsilon(F_A,I)\le C\tau_A(I)+o(1).
$$

In particular the normalized length for $B(\mathcal S)$ itself
is bounded and measures the density of escape up to absolute
factors and a vanishing error. Under the finite-place rational
Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]]
gives both normalized lengths in the display as
$$
 2(1-\tfrac12\log_2 3)^{3/2}\sqrt{\ln 2/\pi}\,\tau_A(I)+o(1)
$$
uniformly in $A,I$. This also applies to $B(\mathcal S)$ for
$A=E$, since the singleton contributes $o(1)$. The proof here
also gives a version retaining one prescribed endpoint at a time.

## What it says

There are three cases for $B(\mathcal D)$. It is a point under
universal convergence, a null set of dimension one with escape
and no extra cycle, and the entire circle with an extra cycle.
Using $\mathcal S$ isolates escape even if extra cycles exist.

## What it does not give

Nullity of the simple spectrum holds in all three cases. The
comparison does not show that the divergence away from zero
is absent, nor does it exclude a repeated path of irrational
lap phase.

## What was on file and what is new

Burda's [[../library/burda_2026_collatz_error_spectrum/theorem_1|Theorem 1]] concerns
closures on the real line. His missing interval test excludes
infinitely many cycles. Here repeating a single additional
cycle fills the circle. [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]] separates first-visit laws
under changes of scale, and [[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]] measures the lengths
near their supports. Together these estimates distinguish the
locations of infinite normalized length.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, and library were searched for the error spectrum, lap
errors, simple segment errors, local divergence, logarithmic
corrections, and neighborhood lengths. The comparison is with
the corpus and Burda's preprint. No literature priority is claimed.

## Standing

Proved, tier 0, recorded by Plasma AI. The author derived the
lap and endpoint tests and the estimate for arbitrary unions.
An independent derivation of the divergence set led to the
classification. Astra readers checked the lap argument, the
classification, and the two bounds for escaping components.
The separation and inverse law use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
through L14174. The earlier inputs are used as recorded.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives tightness and
invariant densities. [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] and [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] supply
the residue estimate and neighbor comparison on infinite paths.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]] gives a uniform power tail for reciprocal sums
by its elementary count. [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] gives the support, dimension,
and first-visit measure. [[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]] supplies the inverse paths
and separation, including the disjoint-branch case in its proof.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]] gives the two local bounds and the block argument.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_proof|the proof]]. Check that the lower bound
adds only finitely many masses before taking a limit. Check the
exception for odd starts divisible by three, the infinite-path
crossing, and the uniformity over components.

## Roadmap

The two separate questions in
[[research/kills_and_linear_floor/open_leads|the cycle and divergence leads]]
are whether $\mathcal D$ misses an open arc and whether
$\mathcal S$ has bounded normalized lengths locally off zero.
Each formulation retains the distinction between the two tests.
