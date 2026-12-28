---
name: theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts
desc: |
  For signed offsets, the two unit phases allowed by the shortcut
  branches come from a finite residue group. At a first hit the
  date and odd count have logarithmic mass uniform on a coset in
  each fixed finite quotient, conditional on the starting class
  and site whenever their mass is positive.
tags: []
sources: []
id: L16067
statement: |
  For a signed integer d prime to six take T(x)=x/2 for even x
  and (3x+d)/2 for odd x. Write G_f=<2,3> in the units mod f.
  (a) On Z_2 x Z_3 x Z/Q with product Haar probability, Q>=1
  prime to six, use all coordinates with branch chosen at 2.
  For complex units u_0,u_1 the bounded measurable solutions
  of psi(Tx)=u_(x mod 2) psi(x) a.e. are exactly eta(x mod e)
  a.e., e=gcd(Q,d), eta(2r)=conj(u_0) eta(r),
  eta(3r)=u_1 conj(u_0) eta(r). On G_e r this is one free
  scalar if the values conj(u_0),u_1 conj(u_0) define a
  character on 2,3 in G_(e/gcd(e,r)), and zero otherwise.
  (b) On nonzero integers fix a nonempty finite target set F
  excluding zero, y in F, and a sign s. For starts of sign s
  first entering F at y, time h>=0, let K count odd departures
  before h. Their natural density p on that sign exists.
  For a fixed class a mod q, q>=1, put e=gcd(q,d), J=G_e y,
  C={(i,k) in Z^2: 2^i y=3^k a mod e}, L=C with a=y.
  If a mod e is outside J there are no such starts in the
  class. Otherwise for each character z of Z^2 the sum of
  z(h,K)/|x| over these starts in the class up to |x|<=X,
  divided by ln X, tends to p e/(q |J|) times z(C) if z is
  trivial on L, and to zero otherwise. In every fixed finite
  quotient the limiting mass splits equally over the image
  of C, with no hits off it. For F={y}, sy>0 and 3 not
  dividing y, p>=c/(|y|+|d|) with c>0 absolute.
  Uses L13779, L14719(d), and for positivity L15327(a).
  [map: shortcut T_d]
status: proved
tier: 0
depends_on: [L13779, L14719, L15327]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/_proof|_proof]]: Couple two odd returns with the same binary input. After the
ternary coordinate disappears, averaging a unit phase over
finite permutations gives an equality on each permutation.
Apply this to logarithmic class means at the starting modulus.

[[theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence/_index|evidence/]]: Compare supported residues from phase propagation with a
kernel calculation. Locate first hits in the projected
cosets and evaluate the reversed ternary series.

***

**At a first hit, the congruence of the two clocks modulo
the common divisor of the offset and the starting modulus
accounts for all their fixed phase bias in logarithmic means.**

## Statement

Fix an integer $d$ of either sign, coprime to six. Put
$$
 T(x)=\begin{cases}
 x/2&x\ \text{even},\\
 (3x+d)/2&x\ \text{odd}.
 \end{cases}
$$
Write $G_f=\langle 2,3\rangle$ in the units modulo $f$ whenever
$\gcd(f,6)=1$. Use the trivial group and one residue at $f=1$.
A character means a homomorphism to the complex unit circle.

**(a) The two branches.** For $Q\ge1$ coprime to six take
$\Omega_Q=\mathbb Z_2\times\mathbb Z_3\times\mathbb Z/Q\mathbb Z$
with product Haar probability. Use the parity of the first
coordinate to apply the same branch to all three. Fix
$|u_0|=|u_1|=1$. Write $e=\gcd(Q,d)$. The bounded measurable
solutions, up to almost everywhere equality, of
$$
 \psi(Tx)=u_{x\bmod2}\psi(x)
$$
are exactly the functions $\psi(x)=\eta(x\bmod e)$ satisfying
$$
 \eta(2r)=\overline{u_0}\eta(r),\qquad
 \eta(3r)=u_1\overline{u_0}\eta(r).
$$
On each orbit $G_e r$, one scalar is free if the prescribed
values $\chi(2)=\overline{u_0}$ and
$\chi(3)=u_1\overline{u_0}$ define a character on
$G_{e/\gcd(e,r)}$. Otherwise the solution vanishes there.
In particular, the pairs admitting a nonzero solution are
$$
 (\chi(2)^{-1},\chi(3)\chi(2)^{-1}),\qquad \chi\in\widehat G_e .
$$

**(b) First hits.** Take $T$ on the nonzero integers. Let $F$
be a nonempty finite subset, $y\in F$, and $s\in\{-1,1\}$.
Take the starts $x$ of sign $s$ whose first site in $F$ is $y$,
including time zero. Write $S$ for this set, $h(x)$ for the time
of that hit, and $K(x)$ for the number of odd sites at dates
$0,\ldots,h(x)-1$. The natural density
$p=\lim_{X\to\infty}\#\{x\in S:|x|\le X\}/X$ exists.

For $q\ge1$ and a class $a$ modulo $q$ put
$$
 \begin{aligned}
 e&=\gcd(q,d),\qquad J=G_e y\subseteq\mathbb Z/e\mathbb Z,\\
 C_a&=\{(i,k)\in\mathbb Z^2:2^i y\equiv3^k a\pmod e\},
 \qquad L=C_y .
 \end{aligned}
$$
If $a\bmod e\notin J$ there are no such hits from this class.
Otherwise $C_a$ is a coset of $L$. For each fixed character
$z(i,k)=\exp(\mathrm i(\alpha i+\beta k))$ with real
$\alpha,\beta$, one has
$$
 \frac1{\ln X}\sum_{\substack{x\in S,\ |x|\le X\\x\equiv a\bmod q}}
 \frac{z(h(x),K(x))}{|x|}
 \longrightarrow \frac{pe}{q|J|}
 \begin{cases}
 z(i_0,k_0)&z|_L=1,\\
 0&\text{otherwise},
 \end{cases}                                                     \tag{1}
$$
where $(i_0,k_0)$ is any element of $C_a$. In any fixed finite
quotient of $\mathbb Z^2$, the limiting logarithmic mass
$pe/(q|J|)$ divides equally among the images of the possible
pairs, meaning the distinct points of the image of $C_a$.
There are no hits outside that image even at finite $X$.

For $F=\{y\}$ with $sy>0$ and $3\nmid y$ one has
$p\ge c/(|y|+|d|)$ for an absolute $c>0$.

## What it says

The obstruction can involve a combination of clocks. When $q=d=5$
and $5\nmid y$, one has $3\equiv2^{-1}\pmod5$. Thus
$h+K\bmod4$ is fixed by $x/y\bmod5$, while each clock separately
is uniform modulo four in logarithmic mass at a positive-mass class.
If $e\mid y$, the lattice is all of $\mathbb Z^2$.

When $u_0=u_1=u$, the unit eigenvalues are the roots of unity of
order dividing the order of $2$ in $G_e/\langle3\rangle$.
Indeed the character must kill $3$ and this quotient is cyclic.
For $e=1$ only constants occur, even with two branch phases.
In that case the extension adjoining counters modulo any fixed
$m,m'\ge1$, adding $(1,x\bmod2)$ at each step, has only constant
bounded invariant functions. Expanding in characters of the
counters gives the branch equation with phases
$\exp(-2\pi\mathrm i j/m)$ and $\exp(-2\pi\mathrm i(j/m+j'/m'))$.
Only the zero frequency can survive.

## What it does not give

Equation (1) concerns fixed moduli and phases. It gives neither
a rate nor a natural density assertion for the phase cells.
When $p=0$ the assertion is additive and gives no conditional law.
The measurable result does not describe the orbit of any specified
integer. The branch equation here assumes phases of modulus one.

## Related results

[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/_index|L14632]]
treats invariant functions for offsets $1,-1$ on all profinite
integers. [[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]]
gives natural densities of invariant sets by residue orbit.
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
retains starting classes at each hit date for $d\ge-1$.
For the positive shortcut with $d=1$,
[[../library/freund_2026_delayed_parity/clocks|Freund's two-clock criterion]]
and [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]–[[theory/models_computation/tao_power_rate/L15068_discrepancy_of_clock_residues/_index|L15068]]
address unweighted first-entry laws and even varying lattices.
Here the branch equation for general $d$ gives the exact obstruction
for fixed characters, with either sign of start and the starting
class retained.

## Standing

Author-recorded by GPT-6. A working argument proposed the branch
classification and the single-target phase law. The card author
read that argument, derived the proof for finite target sets, and
worked directly on the factor for the starting modulus. This is
an author's derivation. No independent verification is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
supplies convergence in mean of the finite ternary densities
for (a).
[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719(d)]]
supplies the natural first-site law in (b), including its
residue-sum and renewal inputs through that claim.
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327(a)]]
supplies just the singleton lower bound. These inputs are used
at their stated scope without rederiving them.

## How to verify

In the [proof](_proof.md), check the return law under Haar measure,
the shared gaps in the comparison of two ternary inputs, and the
pullback of logarithmic means on both branches. In the character
test one must divide the modulus by the common divisor with $y$.
Run the [[theory/models_computation/tao_power_rate/L16067_branch_phases_and_first_hit_counts/evidence/_index|finite checks]]
of the branch relations, returns, and hit classes.

## Roadmap

The stated claims have no remaining proof step relative to the
named inputs.
