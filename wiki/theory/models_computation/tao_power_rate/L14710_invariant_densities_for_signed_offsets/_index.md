---
name: theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets
desc: |
  For the odd rule (3x+q)/2, q odd and prime to three of either
  sign, every invariant set of nonzero integers has a natural
  density on the positive integers and in every progression whose
  modulus q divides, given by a limiting label law. The density
  on all positive integers is positive exactly when the set has
  a positive member prime to three. No bound for single heads
  and no rate.
tags: []
sources: []
id: L14710
statement: |
  Let q be an odd integer prime to three, of either sign. On the
  nonzero integers put T_q(x)=x/2 for even x and (3x+q)/2 for odd
  x; no orbit reaches 0. Call a set B of nonzero integers
  invariant if x in B iff T_q(x) in B, for every x. Let
  Lambda(x)=T_q^t(x) for the earliest t>=0 minimizing
  2^(t/16)|T_q^t(x)|, and call the fixed points of Lambda that are
  prime to three heads. For a residue a mod |q| let O(a) be its
  orbit under multiplication by 2 and 3 in Z/|q|.
  (a) For each class s mod |q| the law of Lambda(x), for x uniform
  among the positive integers x<=X with x=s mod |q|, converges in
  total variation as real X tends to infinity to a probability
  w_O carried by the heads, depending only on O=O(s). Over all
  positive x<=X the law converges to w=(1/|q|) sum_(s mod |q|)
  w_O(s).
  (b) Every invariant B has a natural density d(B) on the positive
  integers, d(B)=w(B), uniformly in B, and d is countably additive
  on disjoint invariant sets. For every integer m>=1 divisible by
  q and every class a mod m, the density of B relative to the
  positive integers x=a mod m exists and equals w_O(a)(B),
  uniformly in B.
  (c) There is an absolute c>0 such that d(B)>=c/(y+|q|) whenever
  B is invariant and contains a positive integer y prime to three.
  If B contains no such integer, then every positive member of B
  is 2^j m with j>=0, m odd, 3|m and 3m<-q, and d(B)=0. Thus for
  q>0 every invariant set meeting the positive integers has
  positive density. For q=-23 the set of nonzero integers whose
  orbits reach the cycle through -7 meets the positive integers
  exactly in the numbers 3*2^j, j>=0.
  [map: shortcut T_q on the nonzero integers]
status: proved
tier: 0
depends_on: [L14213]
created: 2026-12-25T06:24:06Z
updated: 2026-12-26T08:55:44Z
---

# theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof|_proof]]: Translate each class modulo q to consecutive starts of the
ordinary shortcut, which carries the residue estimates over.
Average the label law over one step inside a class, then over
the orbit of the class under 2 and 3. Remove a power of two in
the modulus by the exact prefix map.

[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/_index|evidence/]]: Integer checks of the prefix identity, the class translation,
the action on classes, the label, the orbits of the example
q=-23 and the cycles named on the card.

***

**Every set that the map $(3x+q)/2$ neither enters nor leaves has
a natural density on the positive integers, for each odd $q$
prime to three of either sign, and the density is positive exactly
when the set has a positive member prime to three.**

## Statement

Let $q$ be an odd integer prime to three, of either sign. On the
nonzero integers put
$$
 T_q(x)=\begin{cases}x/2,&x\text{ even},\\(3x+q)/2,&x\text{ odd}.
 \end{cases}
$$
Since $3\nmid q$, no orbit reaches $0$. A set $B$ of nonzero
integers is *invariant* if $x\in B$ exactly when $T_qx\in B$, for
every $x$. Let $\Lambda(x)=T_q^tx$, where $t\ge0$ is the earliest
time minimizing $2^{t/16}|T_q^tx|$. A *head* is a fixed point of
$\Lambda$ prime to three. For a residue $a$ modulo $|q|$ let $O(a)$
be its orbit under multiplication by $2$ and $3$ in
$\mathbb Z/|q|$.

**(a) The label law.** For each class $s\bmod|q|$ let $x$ be
uniform among the positive integers $x\le X$ with
$x\equiv s\bmod|q|$. As real $X\to\infty$ the law of $\Lambda(x)$
converges in total variation to a probability $\varpi_O$ carried by
the heads. It depends only on $O=O(s)$. For $x$ uniform among all
positive integers $x\le X$ the law converges to
$$
 \varpi=\frac1{|q|}\sum_{s\bmod|q|}\varpi_{O(s)} .
$$

**(b) Densities.** Every invariant $B$ has the natural density
$$
 d(B)=\lim_{X\to\infty}\frac{\#(B\cap[1,X])}{X}=\varpi(B),
$$
the convergence is uniform over all invariant $B$, and $d$ is
countably additive on disjoint invariant sets. Let $m\ge1$ be
divisible by $q$ and let $a\bmod m$ be a class. Then
$$
 \lim_{X\to\infty}
 \frac{\#\{x\in B:\ 1\le x\le X,\ x\equiv a\bmod m\}}
      {\#\{x:\ 1\le x\le X,\ x\equiv a\bmod m\}}
   =\varpi_{O(a)}(B),
$$
uniformly over all invariant $B$.

**(c) Positivity.** There is an absolute constant $c>0$ with the
following property. If an invariant $B$ contains a positive integer
$y$ prime to three, then $d(B)\ge c/(y+|q|)$. If $B$ contains no
such integer, then every positive member of $B$ has the form
$2^jm$ with $j\ge0$, $m$ odd, $3\mid m$ and $3m<-q$, and $d(B)=0$.
Thus for $q>0$ every invariant set meeting the positive integers
has positive density. For $q=-23$ the set of nonzero integers
whose orbits reach the cycle
$-7\to-22\to-11\to-28\to-14\to-7$ is invariant and meets the
positive integers exactly in the numbers $3\cdot2^j$, $j\ge0$.

## What it says

Components, the set of starts reaching a given cycle, and the set
of divergent starts are invariant, so each has a natural density.
For $q\ge-1$ the positive integers are closed under $T_q$, and every
set of positive integers that the map neither enters nor leaves
there is the positive part of an invariant set of nonzero integers,
so (b) applies to it. The relation $T_{-q}(-x)=-T_q(x)$ carries
invariant sets of $T_q$ to invariant sets of $T_{-q}$, so the
densities on the negative integers are those of (b) for $-q$.

The class of $T_qx$ modulo $|q|$ is $x/2$ or $3x/2$. By (b) a
density in a progression depends on the class only through its
orbit, and it can differ between orbits. The nonzero multiples of $|q|$
form an invariant set, on which $T_q(|q|y)=|q|T_{\pm1}(y)$ with the
sign of $q$. Its relative density is one on the class of $0$ and
zero on every other class.

Sites on cycles are prime to three, so by (c) the component of
every cycle with a positive member has positive density. For $q=5$ the cycles through $1$, $5$, $19$,
$23$, $187$, and $347$ give six components of positive density.
For $q<0$ the cycles $|q|\cdot\{1\}$, $|q|\cdot\{5,7,10\}$ and the
cycle of $17|q|$, images of the cycles of $T_{-1}$, give three. The
example $q=-23$ shows that for negative $q$ a component can meet the
positive integers in an infinite set of density zero.

## What it does not give

There is no formula for $\varpi_O$, no rate of convergence and no
bound for the mass of an individual head. A rate for the law on
all positive starts and for invariant sets is L14719; none is on
file inside a class modulo $|q|$. The theorem does not
decide which cycles or divergent orbits exist. A finite computation
exhibits the density-zero alternative of (c) at $q=-23$.
Since $\Lambda(x)\equiv x\,2^{-t}3^{J}$ modulo $|q|$,
with $J$ the number of odd steps before the label time, starts in
classes with different orbits never share a label. No law for pairs
of starts is given.

## What was on file and what is new

For $q=1$ the paper's `landing_law` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
gives (a) and the first half of (b). There `odd_residue_classes`
gives the progressions with odd moduli, and `theorem_b_densities`
(2) and
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
give positivity. For $q\ge-1$ the proof of `entrance_level_mass` in
`paper/parts/p01_one_random_start/entrance_rates.tex`, filed as
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]],
uses the translation of a class modulo $q$ to consecutive ordinary
starts and notes that its density argument applies to every set of
positive integers whose indicator is unchanged by $T_q$ off a finite
interval. That gives the existence of $d(B)$ for each invariant $B$
when $q\ge-1$. The count of
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (1)]]
gives the lower bound in (c) without the label law. For
$d\in\{1,-1,5\}$,
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770]]
compares densities on progressions prime to $d$ and records an
invariant set of $3x+5$ that is unbalanced modulo five.

New here are the theorem for $q<-1$, where the positive integers are
not closed under the map; for every $q\ne1$, the limiting label law,
the identity $d=\varpi$ with uniformity and countable additivity,
and the densities in every progression whose modulus $q$ divides,
with their dependence on the orbit of the class alone; and the
dichotomy in (c), with its density-zero alternative and the example.

**The search behind "new".** The comparison on 2026-12-25 covered
the ledger, the theory and research pages, the library cards and
the paper's parts for “3x+q”, “3x-1”, “3x+5”, “3x+c”, $T_c$, $T_d$,
$T_q$, “minus map”, “signed offset”, “invariant set”, “density”,
“component”, “all moduli”, “lattice”, “denominator”, “label law”
and “head law”. No literature search or priority assessment is
claimed.

## Standing

Proved at tier 0 on the inputs below, recorded by Plasma AI. The
argument and this card were written by Claude Opus. One
independent referee, also Claude Opus, read an earlier draft of the
argument and supplied the class translation of the
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof|proof, Section 1]].
There has been no further review. No independent verification
record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (1)]]
supplies the visitors behind the lower bound in (c). The rest uses
statements of the paper: `def_state_offset_correction` and
`lem_binomial_estimates` for the count of fixed points of the label
and the coupling of odd counts, `eng_residue_lemma` with its part
(iii) for removing a class after the translation, and
`walk_averaging` and `landing_law_and_densities_rotation`, which
concern the fair walk and the rotation by $\log_23$ and involve no
map.

## How to verify

In the
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof|proof]]
check that the state of $T_q$ after $p$ steps is a one-to-one
function of the ordinary state on consecutive integers, that the
averaging operator on an orbit of classes is doubly stochastic and
irreducible, and that a power of two in the modulus is removed by
an exact prefix map. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/main.py
~~~

The
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/_index|finite tests]]
check the identities, the orbits of the example and the cycles
named above. They do not test any limit.

## Roadmap

- [ ] Determine how often the mass at $1$ has the order of the
  largest mass among positive heads.
  [[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]]
  (b) gives order $(1+\log_2|q|)^2/|q|$ for that maximum. For
  each sign this order occurs at $1$ for at least
  $c_\eta W^{1-\eta}$ offsets in $W\le |q|<2W$, for each
  $0<\eta<1$ and all sufficiently large $W$.
- [ ] A rate of convergence for the class laws $\varpi_O$ in (a)
  and for the densities in progressions in (b).
  [[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]]
  gives the rate $D(\log_2(X/|q|))$ for the law on all positive
  starts and for every invariant set, and none inside a class.
- [ ] Are there infinitely many negative offsets $q$ with a gate
  prime to $q$ whose component meets the positive integers in a
  set of density zero? L15327 (f) gives a finite criterion.
  Without the coprimality condition, every negative multiple of
  $23$ prime to $6$ has such a component.
