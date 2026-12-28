---
name: theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds
desc: |
  Choose a separate phase at every date. On time
  intervals of length the square of a convergent
  denominator, the mean largest error tends to
  zero exactly when no positive orbit escapes.
tags: []
sources: []
id: L15648
statement: |
  Use the positive shortcut T(2u)=u, T(2u+1)=3u+2.
  Use L_n, theta=log_2 3, gamma=1-theta/2 and
  lambda=gamma(1-kappa) of L15647. Put Pf(s)=
  (f(s)+f(s+theta))/2. Let q run through denominators
  of convergents to theta. For each fixed C>=1 and
  integer a>=0 put N=floor(q^2/C^2). As q grows, the
  upper limit of (1/N) sum_(0<=n<N) sup_s
  abs(P^a L_n(s)-lambda) is at most an absolute
  constant times (1/C+1/sqrt(a+1)). It is zero for
  each a,C if no positive orbit escapes. The mean
  over 0<=n<q^2 of sup_s abs(L_n(s)-gamma) tends to
  zero iff no positive orbit escapes. This equivalence
  also holds replacing gamma by lambda or restricting
  each supremum to phases h/2^n with integral h, or
  making both changes. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L15647]
created: 2026-12-26T23:07:29Z
updated: 2026-12-27T05:04:27Z
---

# theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/_proof|_proof]]: Group binomial displacements into intervals of
one convergent denominator. Sum the changes of
each reciprocal height over sliding date ranges.

[[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence/_index|evidence/]]: Test exact rotation distances and the maximum
over phases for several height sequences, with
repetitions and multiple boundary crossings.

***

**The largest deviation over phases, averaged up to the
square of a convergent denominator, detects escape.**

## Statement

On positive integers set $T(2u)=u$, $T(2u+1)=3u+2$.
Use $L_n$ of [[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]], the total reciprocal weight of
crossed thresholds at a given phase and date. With its
completed-height density $\kappa$, put
$$
 \theta=\log_2 3,\qquad \gamma=1-\theta/2,\qquad
 \lambda=\gamma(1-\kappa),\qquad
 \mathcal P f(s)=\tfrac12(f(s)+f(s+\theta)).
$$
Let $q$ run through denominators of convergents of $\theta$.
Fix $C\ge1$ and put
$$
      N=\lfloor q^2/C^2\rfloor,\qquad
      \mathcal M_N(V)=\frac1N\sum_{0\le n<N}\sup_{s\bmod1}|V_n(s)|.
$$
Here the cutoff can be chosen anew at each date. No restriction
on the number or sizes of cycles will be used.

With an absolute implied constant, for each fixed integer
$a\ge0$ and real $C\ge1$,
$$
  \limsup_{q\to\infty}\mathcal M_N(\mathcal P^a L-\lambda)
          \ll C^{-1}+(a+1)^{-1/2}.                             \tag{1}
$$
If there is no escape the left hand side is zero for each $a,C$.
Thus for $C=1$,
$$
 \boxed{\quad
       \mathcal M_{q^2}(L-\gamma)\to0
           \quad\Longleftrightarrow\quad\text{no escape}.}    \tag{2}
$$
The operator in (1) acts on the phase coordinate only.
Equivalence (2) holds also with $\lambda$ in place of
$\gamma$. Either test may use only the finite phase set
$h2^{-n}$ for integers $0\le h<2^n$ at date $n$.

## What it says

A different phase may be chosen at each date, even when
the choices use all the data. The estimate holds without
a bound on the growth of successive denominators or any
assumption on the number of cycles.

## What it does not give

No claim is made for unrestricted averaging lengths in
(2). The criterion itself does not evaluate the limit,
and extra cycles remain possible in the absence of escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]] averages with a single phase and gives
a moving lower bound.
[[theory/models_computation/tao_power_rate/L15862_positive_approximation_of_binary_loss/_index|L15862 (2)]]
gives the full-phase criterion centered at $\lambda$ on the
same convergent squares, with bounds in terms of $\kappa$.
Here a direct estimate for each nondecreasing height sequence
gives the smoothing bound (1). Both tests in (2) also work
on the finite mesh.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library cards were searched for
moving phases, threshold loss and convergent denominators.
This comparison concerns the corpus. No outside literature
search was made.

## Standing

Proved, tier 0. The Codex (GPT-6) card author derived the
sliding interval estimate. A separate Codex (GPT-6) reader
checked the argument including the order of limits and a
parallel derivation by another researcher. The extensions
to the two test centers and finite mesh use the bounds
of L15647 directly. No verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/_index|L15647]] at tier 0 gives
the recurrence, its block estimates, the fixed-phase
limits and the finite mesh lower bound.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]] at tier 0 is used at modulus three to
group the input weights. These results are taken as inputs.

## How to verify

Check (4) of the [proof](_proof.md) with the strict upper
boundary, then count how many translated intervals can
contain one date. The [[theory/models_computation/tao_power_rate/L15648_moving_binary_thresholds/evidence/_index|finite check]]
uses rational heights and exact rotation points.

## Roadmap

The moving test is proved at the stated scales. Its
vanishing is open.
