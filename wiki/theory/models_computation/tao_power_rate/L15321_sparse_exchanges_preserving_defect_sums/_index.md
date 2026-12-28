---
name: theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums
desc: |
  Two changed inputs per prescribed multiplicative interval
  suffice to split the basin of one. Bounded invariants of the
  modified rule cancel any prescribed finite list of analytic
  and harmonic defect sums. The parity words still agree up
  to binary length minus any prescribed diverging loss.
tags: []
sources: []
id: L15321
statement: |
  On positive integers put T(2x)=x and T(2x+1)=3x+2. Fix integers
  B,M>=1, reals A>1, epsilon>0, and a real sequence omega(n)
  tending to infinity. Set H(n)=max(0,floor(log_2 n-omega(n))).
  Choose finitely many weights of the forms F(1/n) with F real
  analytic near zero, F(0)=0, or integral from log_2 n to
  log_2(n+1) of exp(-2 pi i t v) dv with t real. Extend weights
  arbitrarily at small n where undefined.
  There is a map W exchanging T outputs on infinitely many
  disjoint pairs of inputs above B, prime to six and all in
  one class mod M, leaving all else unchanged. Each [X,AX],
  X>0, has at most two changed inputs. Wn=Tn mod M and
  abs(Wn/Tn-1)<epsilon everywhere, with Wn/Tn tending to one.
  For 0<=j<=H(n), W^j n/T^j n tends to one uniformly in j
  and W^j n=T^j n mod m eventually for each fixed integer m>=1.
  For starts through B the maps agree on reaching one. The T
  basin of one splits into the W basin of one and that of a new
  cycle, both of positive natural density. All other T orbits
  are unchanged. The new cycle has minimum and least period
  above B and odd fraction in (log_3 2-epsilon,log_3 2).
  Every bounded real g with g(Wn)=g(n) has a natural mean
  and variance. Write V for this variance. For each chosen
  weight w and each class mod M the sum of w(n)(g(Tn)-g(n))
  over the class converges absolutely and equals zero.
  For U uniform on [1,2) put X_i=g(floor(U(4/3)^i)) and
  D_N equal to the average through 2N minus that through N,
  starting at i=1. For a>=0 let P average on the dyadic cells
  of [1,2) of depth floor(a N log_2(4/3)). Put h(s)=-1 on (0,1]
  and 1 on (1,2]. Then E[(P D_N)^2] tends to V C(a), where
  C(a) is the integral on (0,2]^2 of h(s)h(t) times
  (arcsin sqrt(2 min(a,s,t)/(s+t))) / (2 pi). Without P the limit
  is V C(2). Each of these limits at a>0 is positive for the
  indicator of missing one under W. For maps keeping halving
  with Wn/Tn tending to one, parity agreement at dates zero
  through floor(log_2 n-C) for every sufficiently large n with
  fixed C forces W=T eventually. No nonzero sequence with values
  0,1,-1 supported on at most one site per [X,2X] can cancel 1/n.
  [map: positive shortcut T and exchanges of odd outputs]
status: proved
tier: 0
depends_on: [L13806, L13897, L14132, L15318]
created: 2026-12-25T22:39:06Z
updated: 2026-12-25T22:39:12Z
---

# theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums/_proof|_proof]]: Close a long odd run, then balance the resulting defect
on geometric tuples of inverse branches. Long strings
of halvings keep the early parities intact. A uniform
bound on visitors justifies the infinite construction.

***

**One sparse permutation of odd outputs creates an extra cycle
while cancelling a prescribed finite family of signed tests
for every bounded invariant of the modified rule.**

## Statement

On positive integers use $T(2x)=x$ and $T(2x+1)=3x+2$. Fix
positive integers $B,M$, real $A>1$, $\epsilon>0$, and any
real sequence $\omega(n)\to+\infty$. Put
$$
 H(n)=\max(0,\lfloor\log_2 n-\omega(n)\rfloor).
$$
Choose a finite list of weights of either form
$$
 F(1/n),\qquad
 \int_{\log_2 n}^{\log_2(n+1)}
          \exp(-2\pi\mathrm i t v)\,dv .
$$
Here $F$ is real analytic near zero with $F(0)=0$, and $t$
is real. Assign arbitrary values to the first weight where
it is undefined.

**The exchanges.** There is a single map $W$ obtained by
exchanging $T$ outputs on infinitely many disjoint pairs of
inputs, leaving all other edges fixed. The changed inputs
exceed $B$, are prime to six, and lie in one class modulo $M$.
Every interval $[X,AX]$, $X>0$, contains at most two of them.
The halving rule and the counts of parents of each parity
are preserved. At every $n$,
$$
 Wn\equiv Tn\pmod M,\qquad |Wn/Tn-1|<\epsilon .
$$
Also $Wn/Tn\to1$. As $n\to\infty$,
$$
 \max_{0\le j\le H(n)}|W^j n/T^j n-1|\longrightarrow0 .
$$
For each fixed integer $m\ge1$, eventually
$W^j n\equiv T^j n\bmod m$ at every $0\le j\le H(n)$.

The two rules agree on whether each start through $B$ reaches
one. The original basin of one splits into the $W$ basin of
one and that of a new cycle. Both have positive natural density.
Outside the original basin all orbits are unchanged. The new
cycle's minimum and least period exceed $B$. Its proportion of
odd sites lies strictly between $\log_3 2-\epsilon$ and
$\log_3 2$.

**The tests.** Let $g$ be any bounded real function on the
positive integers with $g(Wn)=g(n)$. Its mean and variance
on uniform starts through $X$ have limits. Denote the limiting
variance by $V$. For every chosen weight $w$ and every class
$r\bmod M$ we have absolute convergence and
$$
 \sum_{n\equiv r\bmod M} w(n)\big(g(Tn)-g(n)\big)=0.             \tag{1}
$$

Use one uniform $U\in[1,2)$ for all observations. Put
$$
 X_i=g(\lfloor U(4/3)^i\rfloor),\qquad
 D_N=\frac1{2N}\left(\sum_{N<i\le2N}X_i-\sum_{1\le i\le N}X_i\right).
$$
Write $P_j$ for conditional averaging on dyadic cells of depth
$j$ in $[1,2)$. Let $h(s)=-1$ on $(0,1]$ and $h(s)=1$ on
$(1,2]$. For fixed $a\ge0$ and $j=\lfloor aN\log_2(4/3)\rfloor$,
$$
 \mathbb E[(P_jD_N)^2]\longrightarrow V C(a),\qquad
 C(a)=\frac1{2\pi}\int_0^2\int_0^2 h(s)h(t)
 \arcsin\sqrt{\frac{2\min(a,s,t)}{s+t}}\,ds\,dt .               \tag{2}
$$
Without projection the limit is $VC(2)$. In particular, the
indicator of missing one under $W$ gives a strictly positive
limit without projection and at every $a>0$.

**Two limits on the construction.** For any positive integer
map keeping halving with $Wn/Tn\to1$, agreement of the parities
at dates zero through $\lfloor\log_2 n-C\rfloor$ for all large
$n$ with fixed $C$ forces eventual equality of the maps.
Also, no nonzero sequence taking values in $\{0,1,-1\}$ with
at most one nonzero term in every $[X,2X]$ can sum to zero
against $1/n$.

## What it says

For any positive integers $J,K$ the same exchanges can enforce
(1) for the first $J$ reciprocal powers, finitely many fixed
translates of $\ln(n/(n-1))$, and the frequencies
$t=\ell/\log_2(4/3)$ for integers $|\ell|\le K$. One can
include any finite list of residue tests by taking a common
multiple of their moduli. For the new basin indicator the defect
has magnitude one at every changed input. Its doubling energy
obeys the full curve (2).

## What it does not give

The map depends on the tests. Vanishing for every reciprocal
power on a single bounded defect forces that defect to be zero.
Indeed, multiply the moment of order $j$ by the $j$th power of
the first nonzero index and let $j$ tend to infinity, dominating
the tail from order two onward. The construction gives no
vanishing estimate for the doubling energy under the exact
odd rule and no counterexample to Collatz.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14441_two_defect_moments_and_all_real_cutoffs/_index|L14441]]
cancels two reciprocal moments by ten exchanges and also gives
inequalities at all real cutoffs. Those inequalities are not
asserted here.
[[theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_index|L14373]]
gives flatness at every root of unity for one twisted phase.
[[theory/models_computation/tao_power_rate/L14415_component_densities_from_lift_family_swaps/_index|L14415]]
uses whole lift families to measure component densities while
preserving times to the next odd site.

[[theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_index|L13873]]
already treats bounded and diverging parity losses with a lift
identity.
[[theory/models_computation/tao_power_rate/L14416_the_cost_of_an_eventually_odd_escape/_index|L14416]]
compares the cost of forward and inverse agreement for a modified
escape, and
[[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_index|L14349]]
gives eventual agreement modulo every fixed integer.
Here one can prescribe a finite family of exact cancellations
for all bounded invariant marks while keeping the growing parity window
and splitting the ordinary basin into two parts of positive
density. A general law of geometric sampling for marks with
finitely many defects does not itself construct such exchanges.

**The search behind "new".** On 2026-12-25 the ledger, theory,
research, and library were searched for exchanges of odd
outputs, modified shortcuts, parity loss, reciprocal moments,
defects $g(Tn)-g(n)$, resonant harmonics, and doubling energy.
Open submission descriptions were checked for overlap. No
outside literature search was made or priority claimed.

## Standing

Proved, tier 0, recorded by Plasma AI. The proof derives the
simultaneous construction from the finite family of weights.
The lifting argument uses a scale chosen from finite sets of
visitors to 85. It does not require a rate of convergence of
the visiting proportions or a bound on the time to reach one.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives the limiting laws of sparse labels, used also to bound
visits uniformly over sparse sets in the basin of one.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes fixed odd moduli from the choice of partners.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive visitor densities for targets prime to three.
[[theory/models_computation/tao_power_rate/L15318_covariance_at_two_ages_after_binary_erasure/_index|L15318]]
supplies the energy limits and positivity for marks with
finitely many defects.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15321_sparse_exchanges_preserving_defect_sums/_proof|the proof]].
Check that the scale ratio is chosen before rounding. For each
fixed precision first remove a finite set of earlier branches,
then use the uniform bound for its tail. Check both directions
of the visit exclusion and the time left after the first change.

## Roadmap

The construction leaves open how to use the exact odd rule
to bound the doubling energy. Tests that count positive and
negative defects separately are outside (1).
