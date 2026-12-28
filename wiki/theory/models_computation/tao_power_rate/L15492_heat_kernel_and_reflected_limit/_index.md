---
name: theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit
desc: |
  On each positive shortcut component the reversible walk has a
  reflected Brownian limit for logarithmic height. The probability
  of returning to a fixed site retains the component density,
  which the scaled path law alone cannot distinguish.
tags: []
sources: []
id: L15492
statement: |
  Give each arrow y to Ty of the positive shortcut its own
  undirected conductance 1/(8y). Allow deletion of any fixed
  finite set of arrows. Let D be a connected component after
  deletions with positive natural density d. At each site take
  each incident edge with probability its conductance divided
  by site mass 1/y and otherwise hold. Write P for the transition
  matrix, X for this walk from fixed m in D, tau for its first
  return at positive time, r=16K for K in L14315 (1).
  The walk in D is null recurrent. As j tends to infinity,
  sqrt(2 pi j/(r ln j)) y P^j(m,y) tends to [y in D]/d at
  each fixed positive integer y, and Pr_m(tau>j) is asymptotic
  to m d sqrt(2/(pi r j ln j)). Set t_N=r N^2 ln N, z_y=ln(y)/N.
  For j/t_N tending to s>0 and q=1,2, the sum over y in D of
  |d N y P^j(m,y)-exp(-z_y^2/(4s))/sqrt(pi s)|^q/(d N y)
  tends to zero. The process with value z_(X_j) at time j/t_N
  and linear interpolation converges in law uniformly on compact
  time intervals to |sqrt(2) B| for standard Brownian motion B
  from zero. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14132, L14133, L14315, L15491]
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_proof|_proof]]: Use the killed capacity to identify the point resolvent.
Its nearly optimal trials determine the full resolvent row.
Reversibility then gives the heat kernel and the joint laws.

[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings|crossings]]: Identify the law of the killed potential at both terminals.
Compare counts of successful departures with counts on time
grids to control excursions of the logarithmic height.

[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence/_index|evidence/]]: Check exact return and renewal identities, terminal
charges, discounted crossing counts, and energy inequalities,
with and without the arrow from five to eight.

***

**The walk has the same limit for log height on each component,
but its return probabilities measure the density of that component.**

## Statement

For $T(2v)=v,\ T(2v+1)=3v+2$ on positive integers make each
arrow $y\to Ty$ a separate undirected edge of conductance
$1/(8y)$. One may delete a fixed finite set of arrows.
Use vertex mass $1/y$. The transition matrix $P$ assigns each
incident edge probability equal to its conductance divided by
the mass of the current site. The remaining probability holds
the walk there.

Fix a connected component $D$ of positive natural density $d$,
and start the walk $X$ at a fixed $m\in D$. Every component
of the undeleted graph has positive density by L14133.
Use $r=16K$ with $K$ of L14315 (1), as in L15491.
Let $\tau=\inf\{j\ge1:X_j=m\}$, so a hold at date one counts.

The walk is null recurrent. As $j\to\infty$, for each fixed
positive integer $y$,
$$
 \sqrt{\frac{2\pi j}{r\ln j}}\,yP^j(m,y)\longrightarrow
          \frac{[y\in D]}d,\qquad
 \Pr_m(\tau>j)\sim md\sqrt{\frac2{\pi r j\ln j}}.
$$
Put $t_N=rN^2\ln N$, $z_y=\ln(y)/N$, and
$h_s(v)=e^{-v^2/(4s)}/\sqrt{\pi s}$ on $v\ge0$.
For any integers $j$ with $j/t_N\to s>0$,
$$
 \sum_{y\in D}\frac{|dNyP^j(m,y)-h_s(z_y)|^q}{dNy}
 \longrightarrow0\qquad(q=1,2).
$$
With linear interpolation between the values $z_{X_j}$ at
times $j/t_N$, the process converges in law in the topology
of uniform convergence on compact time intervals to
$(|\sqrt2 B_s|)_{s\ge0}$ for standard Brownian motion $B$
from zero.

## What it says

The log-height limit uses time $rN^2\ln N$ for heights of
order $N$. A finite change illustrates the distinction between
height and a single site. Delete $5\to8$. This splits the
component of one into the set of visitors to five and its
complement there. Both have positive density by L14132,
using visitors to five and sixteen respectively, since the
path from sixteen never reaches five. The path
limit is the same on both sides. The limiting normalized
return probability at one strictly increases.

## What it does not give

For the original graph the limit at $m=y=1$ equals the
reciprocal of the density of starts reaching one. A least
miss would increase it above one by the positive component
bound of L14133. The proof uses that density as a parameter
and does not determine it independently. The random walk can
follow arrows backwards, whereas the deterministic forward
orbit cannot.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit/_index|L14120]]
identifies a sampled component through occupation in a finite
reflected graph at stationarity. Here the start is fixed on
the infinite graph. The estimates give the return tail, the
entire transition row in two norms, and a continuous path
limit. The path proof needs control on the charges of both
terminals of a strip as well as the ordinary row estimates.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for the weights $1/(8y)$
and $1/(8x)$, reversible and reflected walks, null recurrence,
return probabilities, the heat kernel, reflected Brownian
motion, and crossing counts. The comparison is with the
results above. No outside literature search was made.

## Standing

Proved at tier 0. An Astra writer supplied the argument on
diffusion and successful crossings. A separate Astra reader
checked it independently of that writer and the card author,
including the normalizations, the finite-cut cases, and the
passage to tightness. The Astra card author read all thirteen
sections and rederived the potential, transition, and path
arguments. The coefficient extraction by discounted moments
and the elementary energy comparison are part of this
derivation. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_index|L15491]]
supplies the capacity limits, the measure comparison, and
the nearly optimal strip trials, including fixed deletions.
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315 (1)]]
defines the constant $K$.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
supplies positivity on the undeleted components.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
supplies positivity for the two visitor sets in the deletion
example. These inputs are used at their recorded standing.
The Brownian comparisons use the standard independent Gaussian
increments, continuous paths, and strong Markov property.

## How to verify

In [[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_proof|the proof]]
check the two normalizations of capacity and the monotonicity
needed for coefficient extraction. In
[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings|the crossing argument]]
distinguish the time of a successful departure from the time
of completing the crossing. The
[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/evidence/_index|finite tests]]
check return decompositions, discounted counts, and energy.

## Roadmap

The upper bound by one for the normalized return limit at one
would give universal convergence. The example with one edge
removed shows why a path limit alone leaves this step.
