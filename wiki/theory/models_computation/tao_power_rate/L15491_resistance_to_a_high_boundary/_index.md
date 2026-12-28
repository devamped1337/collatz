---
name: theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary
desc: |
  The resistance from a fixed start to labels at least Y is
  asymptotic to r ln Y ln ln Y divided by its component density.
  The same constant controls conductance from a wired lower set
  in a changing piece of subexponential minimum.
tags: []
sources: []
id: L15491
statement: |
  Give each positive shortcut arrow y to Ty its own undirected
  conductance 1/(8y). Write mu(y)=1/y. Let r=16K for K of
  L14315 (1), z_y=ln(y)/N, B=N ln N and t=rN^2 ln N. As N
  tends to infinity, on any fixed component D of density d,
  wire z>=b for fixed b>0. The conductance to this wire times
  rB tends to d/b from any fixed site m in D and d/(b-a)
  from the wire z<=a for fixed 0<a<b. Without either wire,
  attach conductance p^2 mu(y)/t to ground at all y, p>0 fixed.
  The conductance to ground from m times rB tends to pd.
  After deleting any fixed finite set of arrows of D the same
  three limits hold on each piece with its own density, even
  zero. From m the original walk, crossing edges with probability
  conductance divided by vertex mass and holding otherwise, first
  reaches z>=b in each such piece with limiting probability its
  density divided by d. The resulting end law gives zero mass to
  the forward end of a component without cycles.
  Separately, let G vary over pieces of the induced graph below
  Y=exp(N). Put m_G=min G, p_G=pi(G) for the tilted head law of
  L13778 and M_G=sum_(y in G) mu(y). Assume ln m_G=o(N),
  equivalently ln(1/p_G)=o(N). Then 1/m_G << p_G << m_G^(-beta)
  for some absolute beta>0. Keep every crossing edge to the common
  wire z>=1. For 0<a<1 fixed, conductance from the lower wire
  z<=a in G is asymptotic to p_G/((1-a)rB) and M_G/((1-a)t).
  With the upper wire only, the resistance between x,v in
  distinct pieces G,G' with ln x,ln v=o(N) is at least
  (1-o(1))rB(1/p_G+1/p_(G')) >= (4-o(1))rB.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13778, L13779, L13814, L14115, L14133, L14315, L15317]
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof|_proof]]: Control the edge loads of paths ending at tilted minima, and
measure distances by capped ternary densities. The two methods
give matching constants for wired and killed capacities.

[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence/_index|evidence/]]: Compute three capacities on a 64-site graph by rational
elimination. Compare the two currents with the edge cost
and check the analogous equalities with killing.

[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces|pieces]]: Treat fixed edge deletions by adding pinned capacities. For
pieces changing with the cutoff, condition on the heads in
the same piece to keep the estimates relative to its mass.

***

**Resistance to a high boundary recovers the density of the
component of a single specified integer.**

## Statement

Use $T(2x)=x,\ T(2x+1)=3x+2$ on positive integers. Each arrow
$y\to Ty$ is an undirected edge of conductance $1/(8y)$,
including both arrows between one and two. Give each site
mass $\mu(y)=1/y$. Write $D$ for the connected component of
a fixed $m$ and $d>0$ for its natural density. Put
$$
 c=\tfrac12\ln(4/3),\qquad
 K=\frac{C}{2(\ln3-(4/3)\ln2)c^2},\qquad r=16K,
$$
where $C$ is the positive ordered cross term of L13779. Thus
$K$ is the tail constant in L14315 (1). Set
$$
 z_y=\ln(y)/N,\qquad B_N=N\ln N,\qquad t_N=rN^2\ln N.
$$
Conductance between terminals means the minimum energy
$\sum_y(f(y)-f(Ty))^2/(8y)$ at respective values one and zero.
Sum over the arrows under consideration. Resistance is its
reciprocal. A wire identifies its entire set as one terminal.

**Fixed component.** As $N\to\infty$ the following conductances,
multiplied by $rB_N$, have the indicated limits for fixed parameters.
$$
\begin{array}{c|c}
 \text{Terminals or killing} & \text{Limit}\\ \hline
 m,\ z\ge b\quad(b>0) & d/b\\
 z\le a,\ z\ge b\quad(0<a<b)& d/(b-a)\\
 m,\ \text{ground at rate }p^2/t_N\quad(p>0)&pd
\end{array}
$$
In the last row omit the wires, set $f(m)=1$, and add
$(p^2/t_N)\sum_y f(y)^2/y$ to energy.

**Fixed cuts.** Delete any fixed finite set of arrows in $D$.
Each resulting piece has a natural density. All three limits
hold within each piece with its own density in place of $d$,
including zero. At a site of the original graph let the walk
take each incident edge with probability its conductance divided
by the site mass, holding for the remaining probability. On
first reaching $z\ge b$ from $m$, the probability of landing in
a given piece tends to its density divided by $d$. These limits
define a law on ends, by successive refinements of finite cuts.
The forward end of a component without a cycle has mass zero.

**Moving pieces.** Let $Y=e^N$. Take any sequence of connected
components $G$ of the graph induced by $y<Y$. Write
$$
 m_G=\min G,\qquad p_G=\pi(G),\qquad M_G=\sum_{y\in G}1/y,
$$
where $\pi$ is the limiting law of the site at the first
minimum of $2^{i/128}T^ix$. Assume $\ln m_G=o(N)$, equivalently
$\ln(1/p_G)=o(N)$ with $\ln(1/0)=+\infty$. Then
$1/m_G\ll p_G\ll m_G^{-\beta}$ for an absolute $\beta>0$.
Attach the common upper wire $z\ge1$ by every crossing edge,
including those directed inwards. For fixed $0<a<1$, the
conductance from $z\le a$ in $G$ to the upper wire satisfies
$$
 K_N(G,a)\sim\frac{p_G}{(1-a)r B_N}
           \sim\frac{M_G}{(1-a)t_N}.
$$
With only the upper wire, any $x,v$ in distinct such pieces
$G,G'$ with $\ln x,\ln v=o(N)$ have resistance
$$
 R_Y(x,v)\ge(1-o(1))r B_N(1/p_G+1/p_{G'})
           \ge(4-o(1))r B_N.
$$

## What it says

The same logarithm comes from two different samplings. Ordinary
sites have visitor densities with a quadratic tail after scaling
by the site. Their truncated second moment sets the cost of flows.
Along a descending path the recent bits sample a ternary density
with a bias that gives the same logarithm in the first moment.
This second calculation produces nearly optimal test potentials.

At the site one the first row gives
$$
 \lim_{Y\to\infty}\frac{R(1,\{y\ge Y\})}{r\ln Y\ln\ln Y}
 =\frac1{d(D(1))}.
$$
An upper limit at most one along any unbounded sequence would prove
that all starts reach one. Indeed a least miss $m$ gives a
disjoint component of density at least $c_*/m$ by L14133 for
an absolute $c_*>0$. Fixed sites in the same component have a
bounded path resistance eventually. The factor four for
separate pieces applies even before their eventual connections
are known.

## What it does not give

The proof of the upper resistance bound uses heads already
connected to the pin. Taking all heads for the pin one would
assume the desired conclusion. The relative estimate for a
moving piece concerns a wired lower set. It gives no matching
upper resistance estimate for a moving single pin.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]],
[[theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations/_index|L14118]],
and [[theory/models_computation/tao_power_rate/L14120_occupation_from_one_observed_bit/_index|L14120]]
use a reflected finite graph, retaining only edges with both
ends inside. The boundary here includes the crossing edges.
The result identifies the capacity constants on an infinite
component and in a finite piece whose mass may tend to zero.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for conductance, effective
resistance, wired sets, the weights $1/(8x)$ and $1/(8y)$,
reversible walks, and products of a logarithm and its iterated
logarithm. The comparison concerns the results above. No
outside literature search was made.

## Standing

Proved at tier 0. The source was an Astra writer's argument on
resistance and diffusion. A separate Astra reader
checked the full argument, including the moving pieces and the
finite normalizations, independently of both the writer and the card author.
The Astra card author read the whole argument and rederived the
two capacity bounds, their relative forms, and the exit law.
This is an author record, with no filed independent verification.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
supplies the head law,
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
the positive component bound, and
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
strict arrival counts, reciprocal sums, and progression estimates.
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315]]
gives the visitor tail and its finite-trit comparison.
[[theory/models_computation/tao_power_rate/L15317_lipschitz_tests_for_visitor_densities/_index|L15317 §1 of the proof]]
covers the pre-minimum moment on cycles as well.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]]
and [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E3)]]
give the Haar density tail and rapid first-norm approximation.
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115 §1 of the proof]]
gives route and head bounds for the moving pieces.
For fixed cuts only, the propositions on the landing law (d)
and on marks in odd residue classes in
[the paper](../../../../../paper/parts/p01_one_random_start/landing_law_and_densities.tex)
supply existence of the means and comparison on trit classes.
These statements were checked at the parameters used. The
inputs are taken at their recorded standing, without a new
verification of their proofs.

## How to verify

In [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof|the main proof]]
check both factors of two in the tail integrals, the arrival
cuts, and the forced zero near the wire. In
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces|the proof for pieces]]
check that every error for a moving piece is small relative to
its own mass. The [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/evidence/_index|exact finite tests]]
compare terminal currents, energy, and killing costs.

## Roadmap

An upper bound on resistance from one with the full constant
$r$ would settle the density test above. It must account for
which heads join one.
