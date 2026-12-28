---
name: theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count
desc: |
  At the central odd count a signed harmonic maximum
  has a square-root scale for extra cycles and a smaller
  scale for escape. Selected first visits isolate escape
  even with extra cycles. The required cancellation is
  undetermined.
tags: []
sources: []
id: L15644
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, J_h the odd count
  before h, c=ln(4/3)/2, and phi the standard normal density.
  Let d_C be natural densities of components under meeting
  at possibly different dates. Write E for escaping components
  and Z for components entering extra cycles, with lap data
  P_C,l_C the least period and odd count. For positive even H
  set k=H/2, R=2^ceil(sqrt H) and sum (-1)^x/x over positive
  x with T^H x=y and J_H(x)=k to get S_H(y).
  Let D_H=max_(3<=y<=R) max(S_H(y),0), taking zero for
  empty extrema and norms. Then sqrt(H) D_H tends to
  2c phi(0) max_(C in Z) d_C/(2l_C-P_C). If Z is empty,
  H D_H tends to 2c phi(1) max_(C in E) d_C.
  The latter limit holds regardless of Z on restricting the
  maximum to y with no return to y within H steps.
  Thus D_H=o(1/H) on some unbounded sequence of even H
  iff every positive start visits one. Use the target list
  of L15643 with threshold floor(sqrt H) in place of 2k-H.
  Restrict S_H to first visits to this list at y. Then H
  times the r-norm over the list tends to 2c phi(1) times
  the r-norm of (d_C for C in E), for every 1<=r<=infinity.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L15643]
created: 2026-12-26T23:06:17Z
updated: 2026-12-26T23:06:17Z
---

# theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/_proof|_proof]]: Doubling gives a first difference of binomial masses.
At moving sites its Gaussian derivative is largest one
standard deviation from the center. Whole laps give a
one-sided integral at each extra cycle.

[[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence/_index|evidence/]]: Compare exact signed rows with a binomial difference,
including hits introduced by doubling at time zero.

***

**A single signed maximum at equal odd and even counts
separates extra cycles from escaping components by the
rate of decay.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Write $J_h(x)$ for the number of odd departures before
date $h$, $c=\ln(4/3)/2$, and $\phi$ for the standard
normal density. Let $\mathcal C$ and $\mathcal E$ be the
components entering extra cycles and the escaping
components, respectively, under meeting at possibly
different dates. Write $d_C$ for natural component
density. For $C\in\mathcal C$ let $P_C,l_C$ be the
least period and the odd count on a lap.

For even positive $H$ put $k=H/2$, $R=2^{\lceil\sqrt H\rceil}$,
and define
$$
 S_H(y)=\sum_{\substack{T^H x=y\\J_H(x)=k}}\frac{(-1)^x}{x},
 \qquad D_H=\max_{3\le y\le R}(S_H(y))_+ .
$$
The even starts have positive sign. With empty maxima and
norms equal to zero,
$$
 \begin{aligned}
 \lim_H\sqrt H\, D_H
     &=2c\phi(0)\max_{C\in\mathcal C}\frac{d_C}{2l_C-P_C},\\
 \lim_H H D_H
     &=2c\phi(1)\max_{C\in\mathcal E} d_C
                       \qquad(\mathcal C=\varnothing).
 \end{aligned}                                                  \tag{1}
$$
The second limit holds for any $\mathcal C$ on restricting
the maximum to $y$ with $T^i y\ne y$ for $1\le i\le H$.
For the unrestricted maximum,
$$
 \liminf_{H\to\infty,\ 2\mid H}H D_H=0
   \quad\Longleftrightarrow\quad
      \text{every positive start reaches one}.                 \tag{2}
$$

Use the finite list $A_H$ of [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|L15643]] with the threshold
$\lfloor\sqrt H\rfloor$ in place of $2k-H$. Thus one takes
the first date attaining that excess from each start through
$H$, rejecting sites visited by smaller starts through $H$
or exceeding their octave quota. For each $y\in A_H$
let $S_{H,A_H}(y)$ restrict $S_H(y)$ to starts first
hitting this set at date $H$. Without any assumption
about cycles, for each $1\le r\le\infty$,
$$
 \lim_H H\,\|(S_{H,A_H}(y))_{y\in A_H}\|_r
        =2c\phi(1)\|(d_C)_{C\in\mathcal E}\|_r .              \tag{3}
$$

## What it says

All three tests are finite. The shortcut formula bounds
a start in a sum at $y$ by $(4/3)^{H/2}y$. At a periodic
endpoint, whole laps contribute with the same leading
sign. Without a return, the largest contribution on an
escaping path occurs at excess about $\sqrt H$.

## What it does not give

No bound here makes the left side of (2) vanish. The
cancellation concerns the parity of the start conditioned
on both counts and on the endpoint.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]] splits a reciprocal sum on the central row using
the last two departures. [[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_index|L15526]] uses the next parity
and a moving lower cutoff. [[theory/models_computation/tao_power_rate/L15445_largest_groups_at_a_moving_exit/_index|L15445]] groups starts with
a common state and odd count on a long observation window.
[[theory/models_computation/tao_power_rate/L15483_harmonic_endpoint_energy_on_an_arc/_index|L15483]] gives energy and sequence norms from harmonic
endpoint sums. The present maximum uses the **initial**
parity within each separate endpoint at a fixed balanced
count. The extra factor from a difference of binomial
masses is needed even when there is no return.

**The search behind "new".** On 2026-12-26 the ledger,
related theory, research pages, and library cards were
searched for balanced counts, signed harmonic sums,
endpoint masses, first visits, the parity of a start,
and cycle odd counts. This compares results within the
corpus. No outside literature search was made.

## Standing

Proved, tier 0. The card author, Codex (GPT-6), derived
the signed kernel and both limits. A separate Codex (GPT-6)
reader independent of the author checked the source
argument, including the one-sided sum of laps and the
first-visit restriction. No independent verification
record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/_index|L15643]] supplies the common
selection, the component laws including positivity, and
the first-visit source with polynomial moments. The author
derived the differences and applied these estimates at
their stated scopes.

## How to verify

Check the [proof](_proof.md) at initial time zero in the
doubling identity, and distinguish the one-sided lap sum
from the full Gaussian integral at a larger odd count.
The [[theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence/_index|finite checks]] compare direct signed sums to
the kernel formula at singletons and at sets of targets.

## Roadmap

The limiting constants are proved. The question in (2)
remains undecided.
