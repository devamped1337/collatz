---
name: theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions
desc: |
  A prescribed residue class of subpower modulus can change which
  polynomial starts share a first hit. The forced odd counts set
  the initial Brownian positions. The partition can be read off
  from adjusted integer hit times. A least miss would force
  infinite polynomial patterns with prescribed hits and clocks.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15497
statement: |
  Assume the finite-place rational Subspace Theorem. Use
  T(2x)=x, T(2x+1)=3x+2, J_h the odd departures before h,
  theta=log_2 3, gamma=1-theta/2, N=log_2 X, M=sqrt(N)/(2 sqrt(gamma)).
  For fixed finite F of positive integers the record R at a
  positive start is the first site of F visited (time zero
  allowed), hit time t and J_t, or the meeting component
  and two missing symbols on avoidance. Nonpositive inputs
  get a cemetery record. Clock translations preserve symbols.
  Let nu be the natural probability law of the label (first
  entry of R). Fix positive weights w_j, a bounded Jordan
  measurable region of positive volume and a finite nonempty
  list of nonconstant integer polynomials P_i with top weighted
  forms L_i positive almost everywhere there. Write D_i for
  their weights and L_i=2^a_i 3^b_i L_i* removing the common
  powers of 2 and 3. Draw n uniformly from integer tuples with
  (n_j/X^w_j)_j in the region in any one system n=r mod q
  coordinatewise, 0<=r_j<q_j, max q_j=X^o(1). Set H_i to
  the largest even exponent such that 2^H_i divides all
  nonconstant coefficients of P_i(r+qv) (coordinatewise).
  Put j_i=J_{H_i}(P_i(r))-H_i/2 by signed iteration.
  Start particles Z_i at j_i/M at zero. Cut at all distinct
  positive monomial weights. Through each stage ending at d
  group the remaining particles by proportionality of the
  truncations to weight >=d by factors in G=2^Z 3^Z. Run
  independent standard Brownian motions, coalescing within
  groups on contact including initial ties. Retain mergers
  and remove particles of top weight d at d as final blocks.
  For delta positive below one fourth the shortest stage,
  choose common even tau_D per D with gamma tau_D=(D-delta)N+O(1).
  Draw one independent uniform real U in the region. For each
  i use D=D_i, l=floor(M Z_i(D-delta)), and take the record
  at floor(2^(DN-gamma tau_D) 3^l L_i*(U)) with clocks shifted
  by tau_D+a_i and tau_D/2+l-b_i. The limsup as X tends to
  infinity of the joint total variation distance from the
  records at P_i(n) tends to zero as delta decreases to zero.
  The labels, the two finite-hit clocks
  (gamma t-DN-theta j_i)/(theta M), (gamma J_t-DN/2-j_i)/M
  with missing symbols otherwise, and the two partitions of
  finite hits by t-a_i and by (t-a_i,site,J_t+b_i), differ
  in law by o(1) in bounded Lipschitz distance (discrete on
  labels, symbols and partitions) from independent nu labels
  per final block given Z, both clocks Z_i(D)-j_i/M on hits
  and both partitions the final blocks restricted to hits.
  For fixed modulus sequences the zero-start label law holds
  uniformly over the classes for every such fixed test iff
  max v_2(q_j)=o(sqrt(N)).
  If m is the least positive integer missing 1, fix integer K>=m,
  degree bounds D_j>=1 and any maps Phi_{j,[U]} from
  {*,0,1} to {0,1}. Consider finite polynomials in countably
  many variables with integer coefficients in [0,K] and
  degree in each variable <=D_j. Set s(0)=*, s(a)=1 for
  positive constants missing 1 and 0 otherwise. Split each
  nonconstant P=A+U at its largest variable j with A the
  terms omitting j, [U] the formal class modulo G and
  s(P)=Phi_{j,[U]}(s(A)). Some increasing positive integers
  h_j with v_2(h_j)=k_j even >=j, 2^(k_j^2)<=h_j<2^(k_j^2+1)
  satisfy any one prescribed odd-modulus congruence and lower
  bound per stage and make every nonconstant P(h) visit
  y_{s(P)}, y_0=1, y_1=Tm. For K=m they can give exactly
  the classes (j,[U],s(A)) by equality of t-v_2(B) for
  F={1,Tm}, with common site and J_t+v_3(B) in each class,
  B the leading coefficient in variable j after previous
  substitutions. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13795, L14130, L14131, L14135]
created: 2026-12-26T08:45:39Z
updated: 2026-12-26T08:45:39Z
---

# theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/_proof|_proof]]: Center fair count paths in separate classes when their initial
gaps exceed the square-root scale. Transfer finite histories
and remove their grids with a bound for both clock shifts.
Use independent final Gaussian increments to average labels.

[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/evidence/_index|evidence/]]: Check the exact prefix lift on signed polynomial evaluations
and the first-hit clock translations for floor carries, pure
halvings and paths to the two disjoint visitor targets.

[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/patterns|patterns]]: An adjacent pair detects the threshold for residue classes.
Forced parity prefixes from one least miss give delays and
allow recursive prescriptions with exact clock classes.

[[theory/models_computation/tao_power_rate/L15497_first_hits_on_polynomial_progressions/transfer|transfer]]: Keep the residue weight in polynomial exponential sums.
After the exact lift the low bits have a uniform density
bound off small exceptional sets. Delayed comparisons
preserve both clocks through the sparse projection.

***

**The odd departures forced by one congruence class predict which
polynomial starts share their first hit and both adjusted clocks.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary
logarithms, $T(2x)=x$, $T(2x+1)=3x+2$, and let $J_h(x)$ count
odd departures in the first $h$ steps. Put
$\theta=\log 3$, $\gamma=1-\theta/2$, $N=\log X$ and
$M=\sqrt N/(2\sqrt\gamma)$.

Fix a finite set $F$ of positive integers. At a positive start
$v$ record the first site of $F$ visited, its time $t$ (possibly
zero) and $J_t(v)$. On avoidance record the meeting component
and two missing symbols. Components identify orbits that meet,
possibly at different times. Give nonpositive starts a cemetery
record. Write $\mathcal R$ for the record and $\nu$ for the
natural law of its first entry, the label. Sites, components
and cemetery are disjoint types. Clock shifts preserve symbols.

**Sample.** Fix a bounded Jordan measurable region $\Omega$ of
positive volume in $\mathbb R^\ell$, weights $w_j>0$ and a
nonempty finite list of nonconstant integer polynomials $P_i$.
Give a monomial of exponent $\alpha$ weight $w\cdot\alpha$.
Write $D_i,L_i$ for the highest weight and the sum of the terms
of that weight. Require $L_i>0$ almost everywhere on $\Omega$.
Remove the common powers of two and three from its coefficients,
writing $L_i=2^{a_i}3^{b_i}L_i^*$.

Draw $\mathbf n$ uniformly from integer tuples with
$(n_j/X^{w_j})_j\in\Omega$ in **one** prescribed system
$n_j\equiv r_j\bmod q_j$, $0\le r_j<q_j$, $\max q_j=X^{o(1)}$.
Let $H_i$ be the largest even integer such that $2^{H_i}$
divides all nonconstant coefficients of
$P_i(\mathbf r+\mathbf q\mathbf v)$, using coordinatewise
products. Use the same $T$ on signed integers to define
$$
 j_i=J_{H_i}(P_i(\mathbf r))-H_i/2,\qquad z_i=j_i/M.
$$

**Motions.** Start $Z_i$ at $z_i$ at time zero. Cut time at
all distinct positive monomial weights present. During the
stage ending at $d$, group surviving indices whose truncations
to terms of weight at least $d$ are proportional by a factor in
$G=2^{\mathbb Z}3^{\mathbb Z}$. Run independent standard
Brownian motions until contact within each group, joining ties
immediately. Use fresh independent increments across stages and
groups. Joined paths stay together since proportionality persists.
Remove particles of top weight $d$ at $d$, keeping their joined
classes as final blocks. Write $g$ for the shortest stage length.

**Integer records.** Fix $0<\delta<g/4$. For each top weight
$D$ choose one even $\tau_D$ with
$\gamma\tau_D=(D-\delta)N+O(1)$. Use one independent uniform
real point $\mathbf u$ in $\Omega$ for the whole list. For each
$i$, put $D=D_i$, $h_D=DN-\gamma\tau_D$ and
$l=\lfloor M Z_i(D-\delta)\rfloor$. Define
$$
 \mathcal R_i^*(l)=
 \mathcal R\big(\lfloor 2^{h_D}3^l L_i^*(\mathbf u)\rfloor\big)
       +(0,\tau_D+a_i,\tau_D/2+l-b_i).
$$
The zero preserves the label. Allow signed clock entries in
the comparison. For the resulting vector $\mathcal R^*$,
$$
 \lim_{\delta\downarrow0}\limsup_{X\to\infty}
 d_{\rm TV}\big(\mathcal L((\mathcal R(P_i(\mathbf n)))_i),
                     \mathcal L(\mathcal R^*)\big)=0.
$$

**Partition and fluctuations.** Retain the labels. On finite hits take
$$
 C_i=\frac{\gamma t-D_iN-\theta j_i}{\theta M},\qquad
 C'_i=\frac{\gamma J_t-D_iN/2-j_i}{M},
$$
and use missing symbols otherwise. Partition the finite hits two
ways, by $t-a_i$ alone and by $(t-a_i,\text{site},J_t+b_i)$.
The joint law differs by $o(1)$ in bounded Lipschitz distance
from the following moving law. Give the final blocks independent
labels of law $\nu$ given the motions. On each finite hit take
both clocks equal to $Z_i(D_i)-z_i$. Use the final partition
restricted to finite hits for both partitions. Use discrete
distance for labels, missing symbols and partitions. In particular
the label comparison holds in total variation.

**Threshold.** Fix the weights and modulus sequences. Replacing
every $z_i$ by zero in the label law works uniformly over all
residue choices for every fixed admissible list, region and $F$
if and only if $\max_j\nu_2(q_j)=o(\sqrt N)$.

**Patterns given a least miss.** Suppose $m$ is the least
positive integer never visiting one. Set $y_0=1,y_1=Tm$.
Fix an integer $K\ge m$, integer bounds $D_j\ge1$ and arbitrary maps
$\Phi_{j,[U]}:\{*,0,1\}\to\{0,1\}$. Consider all finite
polynomials in variables $X_1,X_2,\ldots$ with coefficients
in $\{0,\ldots,K\}$ and individual degrees at most $D_j$.
Give zero state $*$ and positive constants state one if they
miss one, zero otherwise. For each nonconstant $P=A+U$ split
at its largest variable $X_j$, so $A$ omits it and all terms
of $U$ involve it. Take $[U]$ modulo formal multiplication
by $G$. Set $s(P)=\Phi_{j,[U]}(s(A))$.

Some strictly increasing positive integers $h_j$ give every
nonconstant $P(\mathbf h)$ a visit to $y_{s(P)}$. One can
prescribe a lower bound and one congruence modulo any fixed
odd modulus at each stage using the earlier choices, with
$$
 k_j=\nu_2(h_j)\ge j,\qquad k_j\text{ even},\qquad
 2^{k_j^2}\le h_j<2^{k_j^2+1}.
$$
For $K=m$ one can further arrange that equality of
$t-\nu_2(B)$ for $F=\{1,Tm\}$ gives **exactly** the classes
$(j,[U],s(A))$, with common site and common $J_t+\nu_3(B)$
within each class. Here $B$ is the leading coefficient in
$X_j$ after substituting the older variables.

## What it says

A single rare class can separate two neighboring starts whose
labels usually agree. For $x^D+m$ the [delay](patterns.md)
relative to $x^D+a$, $0<a<m$, on suitably divisible $x$ reads
the odd count on the original orbit of $m$. The pattern result
allows arbitrary target choices for sums of distinct squarefree
monomials all involving their largest variable, by prescribing
the values of the respective maps at $*$.

## What it does not give

The integer comparison still evaluates orbits at smaller random
arguments. The clock fluctuations can depend on the partition.
The list and degrees stay fixed in each limit. No result here
shows that a least miss exists or descends.

## What was on file and what is new

The 2026-12-26 search of the ledger, theory, research and library
Markdown covered polynomial samples, laws and families, completed
labels, staged partitions, first-hit clocks, subpower moduli and
individual classes. L13861 and L13862 concern one polynomial and
equal-leading pairs. L14138 gives a joint mark law for one variable.
L14125 treats translated inputs on progressions with restricted
prime support. In `paper/parts/p02_two_starts/polynomial_samples.tex`,
`prop_label_polynomial_law` includes subpower residue observations.
Its total variation guarantee averages conditional errors with
the class masses. Here the comparison holds on each class, tracks
both integer clocks and gives the threshold and recursive patterns.

## Standing

Proved at tier 0 under the stated hypothesis. An Astra researcher
supplied the arguments in working notes. This Astra author read
those notes in full, rederived the results here against the
manuscript and made the estimates for individual classes, moving
centers and exact clocks explicit. A separate Astra reader,
independent of both, examined the source arguments including
these estimates and the recursive construction. This was a source
reading. No verification record is claimed.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem in Evertse and Ferretti (1.1)]]
enters the frequency separation over $\mathbb Q$ at $\infty,2,3$
with fixed forms and dimension per support. The library checked
the statement against the print. Its proof is assumed.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the label densities.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
bounds the residual time on finite hits.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares nearby sites and adjusted counts.
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
supplies positive visitor densities for the examples and patterns.
The [proof](_proof.md) identifies the manuscript estimates used
at their recorded standing.

## How to verify

Check the power saving before division by a class mass, then the
integer translations at the two switches and final floor. Check
the order of limits for the terminal average. The
[finite evidence](evidence/_index.md) exercises lifts and
adjusted clock identities.

## Roadmap

The comparison and consequences are proved at the stated inputs.
Independent verification remains open.
