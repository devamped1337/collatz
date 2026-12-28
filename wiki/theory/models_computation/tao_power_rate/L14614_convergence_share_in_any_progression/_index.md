---
name: theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression
desc: |
  In each class modulo any B a nonempty invariant set of least
  member m has at least a fixed multiple of X/m elements up to X,
  once X/m passes an explicit bound that depends on the class.
  The bound is far from sharp.
tags: []
sources: []
id: L14614
statement: |
  On positive integers let T(x)=x/2 for even x and (3x+1)/2
  for odd x. Call a set E of positive integers invariant if
  x in E iff T(x) in E for every x>=1. Let c>0 be the
  absolute constant of L14132. Fix any integer B>=1 and any
  class A mod B. Let T_* be the integer of L13769 (b1) for
  d=1 and this class, and D=2^(T_*). They depend only on the
  class. If E is invariant and nonempty, then for every
  real X>=4D min E at least cX/(4D(T_*+1) min E) elements of E
  that are A mod B lie in [1,X]. Hence the lower natural
  density and the lower logarithmic density of E relative to
  the class A mod B are at least cB/(4D(T_*+1) min E).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13769, L14132]
created: 2026-12-24T09:51:33Z
updated: 2026-12-24T09:54:20Z
---

# theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression/_proof|_proof]]: L14132 counts members of an invariant set in one half interval.
Their odd parts have distinct images prime to three, and the
transport of L13769 moves each image into the class with
bounded growth and bounded multiplicity.

***

**A set that the map neither enters nor leaves is empty or has a
positive share of every arithmetic progression, from an explicit
multiple of its least member on.**

## Statement

Let $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers. Call a
set $E$ of positive integers *invariant* if $x\in E$ exactly when
$T(x)\in E$, for every $x\ge1$. Let $c>0$ be the absolute constant
of
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
Fix an integer $B\ge1$ and a class $A\bmod B$. Let $T_*$ be the
integer that
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (b1)]]
attaches to this class for $d=1$, and put $D=2^{T_*}$. Both depend
only on the class.

If $E$ is invariant and nonempty, then for every real $X\ge4D\min E$
at least $cX/(4D(T_*+1)\min E)$ elements of $E$ congruent to $A$ modulo
$B$ lie in $[1,X]$. Hence the lower natural and the lower logarithmic
density of $E$ relative to the class are at least
$cB/(4D(T_*+1)\min E)$.

For a set $S$ and the class $K=\{x\ge1:x\equiv A\bmod B\}$ the
natural densities relative to $K$ are the limits, upper or lower, of
$\#(S\cap K\cap[1,X])\,/\,\#(K\cap[1,X])$. The logarithmic ones are
those of $\sum_{x\in S\cap K,\,x\le X}1/x$ divided by
$\sum_{x\in K,\,x\le X}1/x$.

## What it says

There is no condition on $B$ or $A$. The odd integers of a class
form a class modulo $\operatorname{lcm}(2,B)$, or no class at all, so
odd starts are covered.

Let $F$ be an invariant set. Its complement is invariant. If $F$ omits
a positive integer, the bound shows that $F$ has upper natural and
upper logarithmic density less than one in every class. The starts
that reach one form an invariant set, and so do the starts with a
bounded orbit. So upper density one in one class, for either set,
means that the set contains every positive integer. An unbounded orbit
never repeats a value and therefore tends to infinity, so the second
case is a criterion for the absence of divergent orbits,
[[theory/spine_potential/L529_no_divergent_orbit/_index|the open claim L529]].
Both criteria are on file by other arguments, listed below, and are not
part of the claim.

## What it does not give

For no class is upper density one known for the starts reaching one or
for the starts with a bounded orbit. The constants are far from sharp,
since $D$ is an upper bound for the growth along a constructed path.
The claim gives no deadline: the clauses of
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770]]
with a clock keep their hypotheses, as do its bounds for the carries
$-1$ and $5$, since L14132 concerns $3x+1$ only.

## What was on file and what is new

L13770 (a2) states both criteria for all moduli relative to L13707 (a),
which rests on sections of the entropy route. Its proof compares the
density of a set in a class with its density among all integers by
L13769 alone. L13707 (a) enters only to make the second density
positive. Mechanism 6 of the
[[research/kills_and_linear_floor/common_wall|common wall comparison]]
outlines the argument with the transport of L13769, without a proof,
under the premise of a linear lower bound for predecessor counts. Here
L14132 supplies that bound, and the result needs neither L13707 nor
those sections.

The accompanying paper gives stronger limits for fixed data in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`. The
corollary `landing_small_moduli` gives, for each fixed class modulo
$m$ and large $X/y$, at least a constant times $X/(my)$ starts of the
class in $(\alpha X,X]$ that visit a target $y$ prime to three, with a
constant independent of $m$. Read at the target $T(\min E)$, it gives a
count of the same order in $X/\min E$ as the claim, with a better
dependence on the modulus, past a threshold that it does not evaluate.
Both criteria follow for every class. The proposition
`odd_residue_classes` shows that an invariant set has, in each class
modulo an odd number, its own natural density, which
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
bounds below.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (3)]]
gives the same density statement for odd classes modulo $2^{d+1}3^e$.

Under the Subspace Theorem two claims count in every fixed class, past
thresholds that they do not evaluate.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
counts the visits to one target, and needs that theorem only when the
modulus exceeds one.
[[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_index|L15017 (i)]]
gives the following. If a start $y$ misses one, then for all large $N$
at least $\kappa N/y$ of the $N$ members of the class in $(NB,2NB]$
miss one, with $\kappa>0$ independent of $N$. The same holds for
unbounded orbits. The modulus there may grow like a fixed power of $N$
if its odd prime factors come from a fixed finite set. Clause (ii) of
that claim is a test with a deadline and a power saving in the number
of exceptions, and it also bounds the time to reach one.
[[theory/models_computation/tao_power_rate/L15016_the_slowest_visitors/_index|L15016]]
shows that, if some start misses one, the misses up to $X$ have exponent
one in every class, uniformly over all moduli $m\le M(X)$ for any fixed
function $M(X)=X^{o(1)}$. That bound gives no positive share of a fixed
class.

Other forms of the criterion for arrival at one are the following.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
states that every positive integer reaches one if, along some
$X\to\infty$, the share of the odd members of a class modulo $3^e$ in
$(X/4,X)$ that miss one tends to zero. For the modulus one the
[[research/consequences_of_joined_claims|page on joined claims]]
adds a deadline.
[[../library/monks_2006_ap_sufficiency/_index|Monks (2006)]]
proves that the conjecture follows if every element of one arithmetic
progression reaches one.
[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/_index|L14613]]
has the bound with a better constant and a smaller threshold for the
classes modulo $2^a3^b$, from L14132 alone.

So what is added is the count in the class with an explicit threshold,
a stated multiple of $\min E$, for every modulus. Apart from L14132 and
L13769, the results named here are cited for comparison and are not
used.

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages, the paper and the library cards were searched for
“density one”, “density 1”, “upper density”, “invariant set”,
“half-annul”, “full convergence”, “missing one”, “missing 1”,
“lower density zero”, “upper relative”, “with a clock” and “(X/2,X]”,
and for a density named beside a residue class or a progression. The
comparison concerns this corpus only. No search of the literature was
made.

## Standing

Proved, author-recorded, tier 0. No independent verification record
is filed.

**Where the statement came from.** The plan of the proof, the count of
L14132 followed by the transport of L13769 (b1), came from a working
text that stated the two criteria. A second reader, a separate
fresh-context session charged to refute the text, checked those
criteria and found no error.

**Derived for this card.** The card's author, a separate session that
took no part in the working text or its check, derived every step of
the proof page. The bound for all invariant sets, explicit in
$\min E$, is the card author's and was not in the text that the second
reader checked. A further separate fresh-context session rederived each
step of the proof before the card was filed, and read the proof of
L13769 (b1) step by step without running the evidence program of that
claim. That reading is not a review under the verification rules and
confers no tier.

**The readers.** The writer of the text, its second reader, the
card's author and the later reader were sessions of Claude Opus
(versions 5.5 and 5.6). They are one model family in separate
contexts. Every reader is a language model, and none is a
human reader.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
(tier 0) gives at least $cZ/y$ predecessors of $y$ in $(Z/2,Z]$. It
rests on the case $m=1$ of
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
(tier 0), which does not need the Subspace Theorem.
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (b1)]]
(tier 0) gives, for $d=1$, a start in the class within $T_*$ steps
above any integer prime to three. Its ballot counts are not used. The
claim assumes no published theorem.

## How to verify

In the [proof](_proof.md) check that the sites $T(v)$ of the distinct
odd parts are distinct and prime to three, that L13769 (b1) is used for
targets that may be even, and the multiplicity $T_*+1$. The proof uses
no computation, and no program is attached. The transport is checked on
small moduli by the evidence program of L13769. No positive integer is
known to miss one or to have an unbounded orbit, so no instance of the
bound with a proper invariant set can be tested.

## Roadmap

The bound is proved. Whether the starts reaching one, or the starts
with a bounded orbit, have upper density one is open in every class.
