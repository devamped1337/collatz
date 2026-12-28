---
name: theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d
desc: |
  For 3x+d with d prime to 6, an invariant set has a finite sum of
  1/n over its n with 2n+d outside it exactly when it agrees with a
  union of residue types off an explicit set of density zero, empty
  for d>=-7 and infinite for d<=-11. For 3x+1 such a set is empty or
  everything, and under 3x-1 every basin of a cycle has an infinite
  sum. The card gives no bound for the loss sum of any basin of 3x+1,
  and no growth rate.
tags: []
sources: []
id: L15209
statement: |
  For odd d let g_d(x)=x/2 for even x and (3x+d)/2 for odd x. A set
  E of positive integers is invariant for g_d if x is in E iff
  g_d(x) is in E, whenever x>=1 and g_d(x)>=1. For t=d or t=-d the
  loss sum L_t(E) is the sum of 1/n over the n in E with 2n+t>=1
  and 2n+t not in E. For d prime to 6 a union of residue types is
  the set of all positive integers whose residue mod |d| lies in R,
  for some set R of residues with 2R=R=3R. Let X_d be the set of
  u 2^k with k>=0 and u a positive odd multiple of 3 with
  3u<-d. It is empty for d>=-7 and contains 3 for d<=-11.
  (a) For every odd d and every E invariant for g_d, the set of
  n>=1 for which exactly one of n and n+|d| lies in E has natural
  density zero. If d is prime to 3 and d does not divide k>=1, the
  positive multiples of d are an invariant set for which this
  fails with n+k in place of n+|d|.
  (b) Let d be prime to 6. Every union of residue types is
  invariant for g_d and has L_d=L_(-d)=0. If E is invariant for
  g_d and L_d(E) or L_(-d)(E) is finite, then E differs from a
  union of residue types by a set of natural density zero.
  (c) Let d be prime to 6. Every invariant set of g_d that is not
  contained in X_d has positive lower natural density. For every
  invariant E these are equivalent: L_d(E) is finite; L_(-d)(E)
  is finite; the symmetric difference of E and some union of
  residue types is contained in X_d. For d>=-7 the last condition
  says that E is a union of residue types. So a set invariant for
  the shortcut 3x+1 map T=g_1 with L_1(E) or L_(-1)(E) finite is
  empty or contains every positive integer. For d<=-11 the set of
  3 2^k, k>=0, is invariant, has natural density zero and both
  loss sums at most 2/3, and is not a union of residue types.
  (d) For the shortcut 3x-1 map g_(-1),
  L_1(E)=L_(-1)(E)=infinity for every invariant E that is neither
  empty nor the set of all positive integers. In particular both
  sums are infinite for the set of starts that reach the cycle
  through 1, for the one through 5 and for the one through 17.
  [map: x/2, (3x+d)/2 with d odd; shortcut T is d=1]
status: proved
tier: 0
depends_on: [L12442, L14133, L14213, L15208]
created: 2026-12-24T23:38:08Z
updated: 2026-12-26T07:20:57Z
---

# theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_proof|_proof]]: Divide by d to reduce the pair n, n+|d| to adjacent 2-adic starts
of 3x+1, which almost surely merge. Apply harmonic rigidity at the
modulus |d|. An invariant set outside the chains that leave the
positive integers contains a target prime to 6, whose predecessors
have positive lower density. Cut by one residue type.

[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence/_index|evidence/]]: Exact counts of the residue classes on which n and n+|d| merge, the
invariant residue sets for small d, the exceptional chains and their
loss sums, the steps for 3x-1, and block sums of losses for its three
basins at both steps.

***

**For $3x+d$ with $d$ prime to 6 an invariant set has a finite loss
sum exactly when it agrees with a union of residue types off an
explicit set of density zero, empty for $d\ge-7$; so every proper
nonempty invariant set of $3x-1$ has an infinite loss sum.**

## Statement

For odd $d$ let $g_d(x)=x/2$ for even $x$ and $g_d(x)=(3x+d)/2$ for
odd $x$. A set $E$ of positive integers is *invariant* for $g_d$ if
$x\in E\iff g_d(x)\in E$ whenever $x\ge1$ and $g_d(x)\ge1$. For
$t\in\{d,-d\}$ the *loss sum* of $E$ at step $t$ is

$$
\mathcal L_t(E)=\sum_{\substack{n\in E,\ 2n+t\ge1\\2n+t\notin E}}
\frac1n .
$$

For $d$ prime to 6 a *residue type* is an orbit of multiplication by
2 and 3 on $\mathbb Z/|d|$. A *union of residue types* is the set of
all positive integers with residue in $R$, for some
$R\subseteq\mathbb Z/|d|$ with $2R=R=3R$. Let

$$
X_d=\{u2^k:\ k\ge0,\ u>0\text{ odd},\ 3\mid u,\ 3u<-d\}.
$$

It is empty for $d\ge-7$ and contains 3 for $d\le-11$.

* **(a)** For every odd $d$ and every $E$ invariant for $g_d$, the
  set of $n\ge1$ for which exactly one of $n$, $n+|d|$ lies in $E$
  has natural density zero. If $d$ is prime to 3 and $d\nmid k$,
  $k\ge1$, then the positive multiples of $d$ are an invariant set
  for which this fails with $n+k$ in place of $n+|d|$.
* **(b)** Let $d$ be prime to 6. Every union of residue types is
  invariant for $g_d$ and has $\mathcal L_d=\mathcal L_{-d}=0$. If
  $E$ is invariant for $g_d$ and $\mathcal L_d(E)$ or
  $\mathcal L_{-d}(E)$ is finite, then $E$ differs from a union of
  residue types by a set of natural density zero.
* **(c)** Let $d$ be prime to 6. Every invariant set of $g_d$ that is
  not contained in $X_d$ has positive lower natural density. For
  every invariant $E$ these are equivalent:
  $\mathcal L_d(E)<\infty$; $\mathcal L_{-d}(E)<\infty$; the
  symmetric difference of $E$ and some union of residue types is
  contained in $X_d$. For $d\ge-7$ the last condition says that $E$
  is a union of residue types. So a set $E$ invariant for the
  shortcut map $T=g_1$ of $3x+1$ with $\mathcal L_1(E)$ or
  $\mathcal L_{-1}(E)$ finite is empty or contains every positive
  integer. For $d\le-11$ the set $\{3\cdot2^k:k\ge0\}$ is invariant,
  has natural density zero and has both loss sums at most $2/3$, and
  it is not a union of residue types.
* **(d)** For the shortcut map $g_{-1}$ of $3x-1$,
  $\mathcal L_1(E)=\mathcal L_{-1}(E)=\infty$ for every invariant $E$
  that is neither empty nor all of $\mathbb Z_{>0}$. In particular
  both sums are infinite for the *basin* of 1, of 5 and of 17, the
  set of starts that reach the cycle through that number.

## What it says

Call $n\in E$ a loss if $2n+t\notin E$. The even successor $2n$ of a
member $n$ is always a member; the loss sum measures how often the
odd number at distance $|d|$ from it is not. The right distance for
$3x+d$ is $|d|$ and not 1. By (a) every invariant set agrees with its
translate by $|d|$ up to density zero, and by a shorter distance it
need not: under $3x+5$ the multiples of 5 are invariant. The same
fact shows in the first steps. Exactly 351 of the 1024 residue
classes modulo $2^{10}$ are classes on which the orbits of $n$ and
$n+|d|$ have met by time 10 with equal numbers of odd steps, for
$d=1$ and for each other $d$ that the evidence tests.

Clause (b) turns a finite sum into a structure up to density zero.
Clause (c) names the exceptional set exactly. Its first sentence is
the density input: an invariant set not contained in $X_d$ contains
an integer prime to 6, and with it every start whose orbit reaches
that integer through values above it. For $d\ne1$ those starts have
positive lower density by L14213, and for $d=1$ L14133 gives the
density directly. For $3x+1$, (c) says that a nontrivial invariant
set always has a divergent sum of $1/n$ over its losses. For the
starts that reach 1 this is the statement that they are all of
$\mathbb Z_{>0}$ if and only if their loss sum is finite. The set of
starts that enter a nontrivial cycle and the set of starts with
unbounded orbit are invariant and omit 1. So each of them is empty if
and only if its loss sum is finite.

For $d>1$ the multiples of $d$ form one residue type, so an invariant
set with a finite loss sum contains every positive multiple of $d$ or
none. Under $g_d$ they are a copy of $3x+1$, since
$g_d(dm)=d\,T(m)$.

For $d<0$ the map leaves the positive integers at every odd $u$ with
$3u<-d$. Suppose also that $3\mid u$, which first happens at
$d=-11$. No odd start maps into the chain $\{u2^k:k\ge0\}$, since
$3x+d$ is prime to 3, so this chain is invariant by itself. The set
$X_d$ is the union of these finitely many chains, and (c) says that
they are the only freedom that a finite loss sum leaves beyond the
residue types. The losses need not be zero there: for $d=-11$ the
chain of 3 has loss sum $2/3$ at step 11 and $1/3$ at step $-11$.

The complement of an invariant set is invariant, and its losses are
the $n\notin E$ with $2n+t\in E$. So in (d) the sum of $1/n$ over
these *gains* of $E$ is infinite too.

## What it does not give

- **Nothing on L526, L527, L528 or L529.** The card gives no bound
  for the loss sum of any basin of $3x+1$. By (c) a bound for the set
  of starts that enter a nontrivial cycle, or for the set of starts
  with unbounded orbit, is as strong as the target L526 or L529
  itself. No cycle length and no growth rate of an orbit is excluded.
- **It does not separate $3x+1$ from $3x-1$.** Clauses (a) to (c)
  hold for both, and $3x-1$ has three proper basins with infinite
  loss sums by (d). So a proof that the loss sum of the starts that
  reach 1 is finite for $3x+1$ has to use something that fails for
  $3x-1$. The inputs named here do not supply that: each holds for
  $3x-1$ too or has a counterpart there, L14133 through L14213 at
  offset $-1$.
- **For $d\ne1$ the density step rests on L14213.** That claim is a
  long estimate on four inputs of its own, and no review of it is
  filed. Without it, the proof gives the density sentence of (c), and
  the step from a finite loss sum to agreement off $X_d$, for $d=1$
  alone. For $3x-1$, (b) then gives only that an invariant set with a
  finite loss sum has density 0 or 1. The converse step in (c), the
  invariance of the chains and the example for $d\le-11$ do not use
  L14213.
- **No rate.** Clause (d) gives divergence and no lower bound for the
  partial sums. The finite data are these: for each of the three
  basins and each $h$ with $12\le h\le16$ the losses in
  $[2^h,2^{h+1})$ have a sum of $1/n$ strictly between $1/10$ and
  $13/100$ at step 1, and strictly between $3/50$ and $2/25$ at step
  $-1$. The evidence checks these bounds with integers. They prove
  nothing about the full sums.
- **No uniform density.** The lower density in (c) depends on the
  target prime to 6 that the set contains. The card gives no lower
  bound in terms of the set alone, and no value of the density of any
  basin.
- **Multiplier 3 only.** The merging behind (a) is a fact about the
  multiplier 3. For $5x+1$ the statement (a) is not claimed, though
  [[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208 (tier 0)]]
  gives (b) there as well.

## What was on file and what is new

For $3x+1$ and the set of starts that reach 1, clause (c) at step 1
is the theorem of the
[[research/basin_section_rigidity/harmonic_criterion|page on the harmonic criterion]],
proved there from L12442 and L13522. That page treats step 1 only.
Step $-1$ for this set follows from L15208(a), which holds for both
signs, with the positive density in
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (tier 0)]]
of every class of starts with intersecting forward orbits. An
invariant set of $3x+1$ is a union of such classes, so the two claims
together give (c) for $d=1$. For $3x-1$ the harmonic-criterion page
reports sampled shares of losses at step 1 for the basin of the fixed
point 1. At the larger heights $2^h$ of the sample they fall about
like $h^{-0.4}$, and the page says that "if it continues, the harmonic
sum of those losses diverges". Clause (d) gives that divergence for
all three basins and both steps, with no extrapolation.

The [[research/consequences_of_joined_claims|page on consequences of joined claims]]
treats the starts that never reach 1 under $3x+1$. It proves, from
L14133 and
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715 (tier 2), which gives the starts that reach 1 a positive lower density]],
that there are none if and only if $1/n$ is summable over the $n$ for
which exactly one of $n$, $n+1$ is such a start. That two-sided sum
bounds the loss sum at step 1: if $n$ is a loss, then exactly one of
$2n$, $2n+1$ lies in the set, so the loss sum is at most twice the
two-sided sum. So (c) at $d=1$ implies that statement. It asks only
for the one-sided sum, holds for every invariant set and does not use
L715.

[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208]]
is the general theorem behind (b), for every multiplier that is not a
power of 2. Its Roadmap already records, through L13901, that for
$3x+1$ the loss sum of the starts that enter a nontrivial cycle is
finite exactly when L526 holds, and that of the starts with divergent
orbit exactly when L529 holds. Its section on limits joins its
clause (a) with L14213 at offset $-1$ and finds that the three basins
of $3x-1$ have infinite loss sums. Clause (d) states this for every
proper nonempty invariant set, and (c) proves the density step for
every $d$ prime to 6. The invariance half of (b) is the converse half
of
[[theory/models_computation/L15206_periodic_sections_force_residue_types/_index|L15206(a) (tier 0)]]
for the maps of type $(2,3,d)$. That card also records the set
$\{3\cdot2^k\}$ for type $(2,3,-11)$, as a set that satisfies every
relation whose image is positive, to show that positivity cannot be
dropped from its clause (b); here it is the example in (c). In the
library,
[[../library/bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface|Bell and Lagarias's Theorem 1.1]]
reaches unions of residue classes from another hypothesis. It
concerns the integers whose orbit under $(3x+k)/2$, $k$ prime to 6,
meets a finite set of targets, and assumes that the generating
function of the positive ones is rational. It has no loss sum.
[[../library/bell_lagarias_2014_genfun_natural_boundaries/_index|The same paper]]
contains the invariance half of (b) for these maps as its Lemma 5.1:
the integers whose residue modulo $|k|$ lies in one orbit of
multiplication by 2 and 3 form a set that is forward and backward
invariant. Its Section 1.2 reports, as an experimental observation,
that the starts reaching 1, 5 and 17 under $3x-1$ each seem to have
positive density. Clause (c) at $d=-1$ proves that each has positive
lower density. The library's page on the paper extracts neither of
these two passages.

[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (tier 0)]]
counts, for every signed offset $c$ prime to 6 and every target $z$
prime to 6, at least a constant times $X/(z+|c|)$ starts in
$(X/2,3X/4)$ that reach $z$ with every earlier value above $z$, for
all large $X/(z+|c|)$. That count is the density input of (c) and (d)
for $d\ne1$. It is not stated there for invariant sets. For $d=-1$ and
$d=5$ a second source is on file.
[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757(a2) (tier 0)]]
gives every odd target $y$ prime to 3 at least a constant times $X/y$
odd starts up to $X$ that reach it, for large $X/y$. Its statement is
conditional on a density estimate from a research page, which it
names. It would give the density step for $3x-1$ and $3x+5$, and the
card does not use it.
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183 (tier 0)]]
gives every first-entry label of a finite target set under
$x/2,(3x+c)/2$, for odd $c\ge-1$ prime to 3, a natural density. It
gives existence and not positivity, and it is not used. With (c) it
gives the basin of every positive cycle of $3x+d$, for $d\ge-1$ prime
to 6, a positive natural density. For $3x-1$ the library holds
[[../library/el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|El Jaouhari's Theorem C, that the starts whose orbit under $m/2$, $3m-1$ reaches a given $a$ prime to 3 have positive lower density]];
its read status there is that the claims were checked and the proof
was not verified. It would also give the density step of (d), and
it is not used.

For $d=\pm1$ clause (a) is on the
[[research/basin_section_rigidity/quotient_failure|page on the density-zero quotient]],
from L1000 (tier 0). For the same two maps
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1) (tier 0)]]
gives a rate at every distance $h\ge1$: the share of $n$ in a complete
period of $2^k$ consecutive integers for which $n$ and $n+h$ have not
met at one time with equal odd counts by step $k$ is at most an
absolute constant times $\sqrt{(1+\ln(1+h))/k}$. Clause (a) uses only
that this share tends to zero at $h=1$, which L12442 gives. The card
of L13744 also notes that under $3x+5$ no such meeting occurs when
$5\nmid h$. The
[[research/g0_cycles/second_cycle_density_criteria/_index|page on density criteria for a second cycle]]
observes that for $3x+q$ with $q>1$ prime to 6, adjacent starts never
merge with equal counts. Clause (a) is the positive statement at
distance $q$.

The [[research/spine_potential/adjacent_pair_trace/pair_kernel|pair-kernel page]]
has a two-sided condition, that $1/n$ is summable over the $n$ whose
label differs from that of $n+1$. It notes that for $3x-1$ the
condition fails if the basins of 1 and of 5 both have positive upper
density, and that the cycles alone give neither density. By (c) both
densities are positive, so the condition fails for $3x-1$. The
[[research/basin_section_rigidity/kernel_geometry|page on the geometry of the kernel]]
counts the three basins of $3x-1$ through $2^{21}$ and says that the
cycles alone imply no positivity of the limiting proportions. Clause
(c) proves that the lower densities are positive and gives no value.

For $3x+1$,
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559(e) (tier 0)]]
gives the leading term of the loss sum of the starts that reach 1,
under the Subspace Theorem. The present result has no such input and
no rate.

New to the corpus are clause (a) for $|d|>1$, the exact
classification in (c) for every $d\ne1$ prime to 6 with its
exceptional set $X_d$, and clause (d) for every invariant set of $3x-1$.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages and the library were searched for "loss sum",
"gain sum", "harmonic sum", "boundary sum", "summable boundary",
"one-sided", "residue type", "invariant set", "positive lower
density", "positive upper density", "density 0 or 1", "Jaouhari",
"3x+d", "(3x+d)/2", "3x+q", "3x+c", "T_c", "pair fusion",
"balanced-fus", "bi-invariant", "signed", "signed arrivals",
"predecessor", "first entry", "linear mass", "harmonic criterion",
"T_q", "T_d", "3\cdot2^k", "n+|d|", "x+d)", and for "3x-1" on lines
with "density", "basin", "component" or "losses". The pages named
above are those found to hold a comparable statement. No search of the
literature was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
cited claims. No review under `docs/verification.md` is filed. The
four cited claims are at tier 0 as well. Clause (a) rests on L12442,
and (b) on L15208. Clause (c) rests on L15208 and L14133 for $d=1$,
and on L15208 and L14213 for every other $d$; clause (d) rests on
L15208 and L14213. L14213 is an unreviewed tier-0 claim with four
tier-0 inputs of its own, so (d) and (c) for $d\ne1$ stand on it.

**Dependency roles.**
[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|L12442 (tier 0)]]
supplies (a): in its first clause, with exponent 0 and shift 1, two
adjacent 2-adic starts of $T$ almost surely meet at one time with
equal odd counts. Its packet family is not used.
[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208 (tier 0)]]
supplies the second half of (b): its clause (a) and its paragraph on
maps, with multiplier 3, addend $d$ and modulus $|d|$. Neither (b)
nor what follows from it uses L12442.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 (tier 0)]]
supplies the density sentence of (c) for $d=1$.
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (tier 0)]]
supplies it for $d\ne1$: its display (1) with the class modulo
$2^03^0$, offset $c=d$ and a target $z$ prime to 6 in the invariant
set. Its other clauses are not used.

## How to verify

Read the [proof](_proof.md). The points to check are that dividing by
$d$ carries $g_d$ to $T$ on the 2-adic integers for either sign of
$d$, that merging by time $t$ depends only on the start modulo $2^t$,
the values $s=2d$ and $s=-d$ in the application of L15208, that an
invariant set not contained in $X_d$ has a member prime to 6, that
the chains in $X_d$ are invariant, and that cutting an invariant set
by a residue type leaves an invariant set.

The
[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence/_index|evidence program]]
tests the finite steps. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/evidence/main.py
~~~

## Roadmap

- [x] The classification of invariant sets with finite loss sum for
  $3x+d$, for every $d$ prime to 6, with its exceptional set.

- [ ] Give a lower bound for the partial loss sums of a basin of
  $3x-1$ that tends to infinity at a stated rate.

- [ ] For $3x+1$, bound the loss sum of the starts that enter a
  nontrivial cycle, or of the starts with unbounded orbit. By (c) this
  is equivalent to
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, which says that there is no nontrivial cycle]],
  or to
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, which says that no orbit diverges]].

A second way to recognize a union of residue types is by finite
digit kernels in place of a finite sum. For $3x+1$ the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel|page on the kernel of a basin]]
treats it.
