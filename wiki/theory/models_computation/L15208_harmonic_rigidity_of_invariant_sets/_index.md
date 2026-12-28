---
name: theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets
desc: |
  For x/2, (ax+c)/2 with a not a power of 2 and an odd divisor q of
  c prime to a: if the sum of 1/n over the members n of an invariant
  set with 2n+q outside it is finite, the set is a union of residue
  classes mod q stable under 2 and a, up to density zero. The finite
  sum alone forces membership at distance q to change with density
  zero. It holds for 3x+1, 3x-1 and 5x+1 alike, and no basin of 3x+1
  is shown to have a finite sum.
tags: []
sources: []
id: L15208
statement: |
  Let a>=3 be an integer that is not a power of 2, let q>=1 be
  odd with gcd(q,a)=1, let eps be 1 or -1, and let s be an
  integer multiple of q. Let f be a function from the positive
  integers to {0,1} with
  (A1) f(2n)=f(n) for every n>=1;
  (A2) f(2n+eps q)=f(an+s) for all but finitely many n>=1;
  (H) the sum of f(n)(1-f(2n+eps q))/n over the n>=1 with
  2n+eps q>=1 is finite.
  (a) There is a set R of residues mod q with 2R=R=aR such that
  f(n)=1 iff n mod q lies in R, for all n outside a set of
  natural density zero. For q=1, f has natural density 0 or 1.
  (b) Conversely, for every R in Z/q with 2R=R=aR the function
  f(n)=1 iff n mod q lies in R satisfies (A1), (A2) and (H), and
  the sum in (H) is 0.
  (c) Under (A1) alone the sums of (f(n)-f(2n+eps q))/n over the
  n<=X with 2n+eps q>=1 are bounded in absolute value by a
  constant that depends only on q. So (H) holds iff the sum of
  (1-f(n))f(2n+eps q)/n over the n>=1 with 2n+eps q>=1 is
  finite.
  (d) If a is a power of 2, a>=2, and s=(a/2)eps q, some f
  satisfies (A1), (A2) and (H) and has no natural density. For
  a=3, q=eps=1, s=0 the indicator of the powers of 2 satisfies
  all hypotheses, with sum 2 in (H) and R empty; so the
  exceptional set in (a) can be infinite.
  (e) For every odd q>=1, (A1) and (H) alone imply that
  {n: f(n+q) differs from f(n)} has natural density zero.
  Let a>=3 and c be odd, and let E be a set of positive integers
  that contains x iff it contains g(x), whenever x,g(x)>=1, for
  g(x)=x/2 on even x and (ax+c)/2 on odd x. Then the indicator
  of E satisfies (A1) and (A2) for every positive divisor q of c
  and both signs eps, with s=(c+a eps q)/2. For 3x+1 this is
  q=eps=1 and s=2.
  [map: x/2, (ax+c)/2 with a, c odd; shortcut T is a=3, c=1]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_proof|_proof]]: Read f along the scales 2^h, one residue class mod q at a
time. A finite loss sum lets only finitely many drops occur at
almost every point, so the scales converge. A small translation
of the limit bounds the changes at distance q, and the limit is
invariant under dilation by 2 and by a, hence constant.

[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence/_index|evidence/]]: Exact checks of the cells, the drops, the dilation bound on the
basins of 3x-1, 3x+5, 3x+7 and 3x+23, block sums of losses for 3x-1,
the periodic instances, the identity behind clause (c), and the
examples.

***

**An invariant set with a finite harmonic sum of losses at step
$q$ is a union of residue classes modulo $q$ up to density
zero.**

## Statement

Let $a\ge3$ be an integer that is not a power of 2, let $q\ge1$ be
odd with $\gcd(q,a)=1$, let $\varepsilon\in\{1,-1\}$, and let $s$
be an integer multiple of $q$. Let
$f:\mathbb Z_{>0}\to\{0,1\}$ satisfy

* **(A1)** $f(2n)=f(n)$ for every $n\ge1$;
* **(A2)** $f(2n+\varepsilon q)=f(an+s)$ for all but finitely many
  $n\ge1$;
* **(H)** $\sum_n f(n)\bigl(1-f(2n+\varepsilon q)\bigr)/n<\infty$,
  over the $n\ge1$ with $2n+\varepsilon q\ge1$.

Call $n$ a *loss* if $f(n)=1$ and $f(2n+\varepsilon q)=0$; the sum
in (H) is the *loss sum*.

* **(a)** There is a set $R\subseteq\mathbb Z/q$ with $2R=R=aR$
  such that $f(n)=1_R(n\bmod q)$ for all $n$ outside a set of
  natural density zero. For $q=1$ this says that $f$ has natural
  density 0 or 1.
* **(b)** Conversely, for every $R\subseteq\mathbb Z/q$ with
  $2R=R=aR$ the function $f(n)=1_R(n\bmod q)$ satisfies (A1),
  (A2) and (H), and its loss sum is 0.
* **(c)** Under (A1) alone the sums
  $\sum(f(n)-f(2n+\varepsilon q))/n$ over the $n\le X$ with
  $2n+\varepsilon q\ge1$ are bounded in absolute value by a constant
  that depends only on $q$. Call
  $\sum_n(1-f(n))f(2n+\varepsilon q)/n$, over the $n\ge1$ with
  $2n+\varepsilon q\ge1$, the *gain sum*. So (H) holds if and only
  if the gain sum is finite.
* **(d)** If $a\ge2$ is a power of 2 and $s=(a/2)\varepsilon q$,
  some $f$ satisfies (A1), (A2) and (H) and has no natural
  density. For $a=3$, $q=\varepsilon=1$, $s=0$ the indicator of the
  powers of 2 satisfies all the hypotheses, with loss sum 2 and
  $R=\emptyset$. So the exceptional set in (a) can be infinite.
* **(e)** For every odd $q\ge1$, (A1) and (H) alone imply that
  $\{n:f(n+q)\ne f(n)\}$ has natural density zero. No multiplier
  enters.

**Maps.** Let $a\ge3$ and $c$ be odd, and let $g(x)=x/2$ for even $x$
and $g(x)=(ax+c)/2$ for odd $x$. Let $E$ be a set of positive
integers with $x\in E\iff g(x)\in E$ whenever $x,g(x)\ge1$. For
every positive divisor $q$ of $c$ and either sign $\varepsilon$ the
indicator of $E$ satisfies (A1) and (A2) with
$s=(c+a\varepsilon q)/2$, a multiple of $q$. For the shortcut map
$T$ of $3x+1$ this is $a=3$, $q=\varepsilon=1$, $s=2$. For $3x+d$
with $d$ prime to 6 one takes $\varepsilon q=d$ and $s=2d$.

## What it says

Multiplication by 2 and by $a$ splits $\mathbb Z/q$ into orbits,
called *residue types* here. For $q$ dividing $c$ and prime to $a$ an
orbit of $g$ never leaves its type, so a union of types is an
invariant set, and by (b) it has no loss at step $q$. Clause (a) is
the converse up to density zero: an invariant set with a finite loss
sum is such a union.

Clause (e) is a step of the proof with its own use. A loss compares
$n$ with $2n+\varepsilon q$, at two different scales. A finite sum of
such losses already forces the values at $n$ and $n+q$ to agree off a
set of density zero.

Read the other way, (a) gives a divergent sum. If an invariant set
does not agree with a union of types off a set of density zero, then
its loss sum is infinite, and by (c) so is its gain sum. For $q=1$
this holds as soon as neither the set nor its complement has density
zero.

The step has to match the modulus. Under $3x+5$ the multiples of 5
are a type for $q=5$. At step 1 every multiple of 5 is a loss,
since $2n+1$ is then not a multiple of 5, so the sum diverges.

Hypothesis (A2) allows finitely many exceptions. This covers labels
such as "the orbit of $n$ visits $t$" for an odd $t$, which can break
the odd relation only at $2n+\varepsilon q=t$.

## What it does not give

- **No basin is shown to have a finite loss sum.** Apart from the
  unions of types in (b) and the examples in (d), the theorem does not
  show that any loss sum is finite. For $3x+1$ it proves nothing about
  L526, L527, L528 or L529.
- **It does not separate $3x+1$ from the control maps.** It holds for
  $3x-1$, which has the cycles of 1, 5 and 17, and for $5x+1$, which
  has the cycles of 1, 13 and 17. For each of them it is a
  dichotomy: a finite loss sum means density 0 or 1. For $3x-1$,
  [[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (tier 0)]]
  at offset $-1$ counts, for each target $z$ prime to 6, at least a
  constant times $X/(z+1)$ starts in $(X/2,3X/4)$ that reach $z$. So
  none of the three basins has density 0 or 1, and by (a) and (c) each
  has an infinite loss sum and an infinite gain sum. A second source
  for the density is
  [[../library/el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_c|El Jaouhari's Theorem C, that the starts whose orbit reaches a given target $t$ prime to 3 have positive lower density]];
  its read status in the library is that the claims were checked and
  the proof was not verified. A proof that the loss sum is finite for
  the starts that reach 1 under $3x+1$ then has to use something that
  fails for $3x-1$. Clauses (a) to (e) use neither density result.
- **The block sums are finite data.** For $3x-1$ and
  $\varepsilon=-1$, that is with losses $n$ in the basin and $2n-1$
  outside it, the losses of each of the three basins have a sum
  strictly between $3/50$ and $2/25$ on each block $[2^h,2^{h+1})$
  with $12\le h\le15$. The evidence checks this with integers. These
  numbers do not show that the full sums diverge. The divergence
  comes from (a) with L14213, and it has no rate.
- **Only density.** The conclusion has no rate and says nothing
  about a single $n$. A nonempty invariant set of density zero is
  not excluded, by (d) with the map $x/2$, $(3x-3)/2$.

## What was on file and what is new

The method is on file for $q=1$ and $a=3$. The
[[research/basin_section_rigidity/harmonic_criterion|page on the harmonic criterion]]
proves with it that every positive orbit of $T$ reaches 1 if and only
if the loss sum of the starts that reach 1 is finite. It uses
[[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|L12442 (tier 0), by which adjacent 2-adic starts almost surely merge]],
and
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0), which counts the starts that reach a target prime to 3]].
The proof here is that argument carried out in each residue class
modulo $q$, with one change. That page takes from L12442 that adjacent
labels agree off a set of density zero. Here clause (e) derives this
from the loss sum, so the step needs no numbered claim and holds for
every multiplier. That page also states the identity of (c)
for $T$ and $q=1$. It treats a label with one exception to the odd
relation, the starts that miss 13, and shows that its loss sum
diverges. For $3x-1$ its own data are sampled shares of losses at
step 1 for the basin of 1, and it says that the loss sum diverges if
their observed decay continues. Clause (a) with L14213 gives that
divergence with no extrapolation, for all three basins and both signs
of $\varepsilon$. For $c=\pm1$ and multiplier 3 the
[[research/basin_section_rigidity/quotient_failure|page on the density-zero quotient]]
proves the conclusion of (e) at distance 1 with no hypothesis on
losses, from
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000 (tier 0), by which the fair pair kernel is absorbed almost surely]],
and says that its estimate does not supply the multiplier 5.

A companion claim applies the theorem to one family of maps.
[[theory/models_computation/L15209_loss_sums_of_invariant_sets_of_3x_plus_d/_index|L15209 (tier 0)]]
uses (a), with the densities from L14133 and L14213, for $3x+d$ with
$d$ prime to 6. It determines exactly which invariant sets have a
finite loss sum at step $d$ or $-d$, and it states the infinite loss
sums for $3x-1$ as a clause. For every odd $d$ it also proves the
conclusion of (e) at distance $|d|$ for the invariant sets of $3x+d$,
with no hypothesis on losses. That proof rests on L12442 and is
confined to the multiplier 3.

The page on
[[research/g0_cycles/second_cycle_density_criteria/_index|density criteria for a second cycle]]
has a one-sided sum over odd children, with the same scale profiles
and the same rotation. It concerns $3x+1$ only, takes a time average
over the orbit in place of a set, and states L526 as a limit inferior
of finite sums, with one direction conditional on Lau's theorem. The
[[research/spine_potential/adjacent_pair_trace/pair_kernel|pair-kernel page]]
proves for $3x+1$ and $3x-1$ that an invariant label has density 0
or 1 if the sum of $1/n$ over all $n$ with $f(n)\ne f(n+1)$ is
finite. That two-sided sum bounds the loss sum: a loss $n$ at step 1
gives $f(2n)\ne f(2n+1)$. The
[[research/consequences_of_joined_claims|page on consequences of joined claims]]
combines that dichotomy with
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133 (tier 0), which gives every nonempty invariant set of $3x+1$ a positive natural density]],
and with L715 (tier 2). It finds that the two-sided sum for the starts
that never reach 1 is finite if and only if there are none. Its
derivation treats that one set and the two-sided sum. The proof of
[[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_index|L14509 (tier 0)]]
contains a dichotomy of the same kind on the odd integers, from
two-sided sums along the moves $3x+1$ and $3x+3$.

For $3x+1$ more is known on other hypotheses.
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559 (tier 0)]]
states that every level set of an invariant function has a natural
density, and its clause (e), which assumes the Subspace Theorem, gives
the leading term of the loss sum of the starts that reach 1. The
present theorem has no such input and gives no growth rate. L14133
sharpens (a) for $3x+1$. An invariant set and its complement are both
invariant, so a set with a finite loss sum, which has density 0 or 1,
is empty or contains every positive integer.

For functions that are eventually periodic,
[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_index|L5052 (tier 0)]]
shows that the least period divides $c$, with no hypothesis on
losses, and
[[theory/models_computation/L15206_periodic_sections_force_residue_types/_index|L15206 (tier 0)]]
shows that the eventually periodic invariant functions are exactly
those constant on residue types. The second result contains the
invariance half of (b) for genuine maps. There periodicity is the
hypothesis; here it is a finite loss sum, and the conclusion holds
up to density zero.
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050 (tier 0)]]
has another exact hypothesis for $3x+1$: an invariant $f$ with
$f(3n+1)=f(3n+2)$ for all large $n$ is constant. In the library,
[[../library/bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface|Bell and Lagarias's Theorem 1.1 treats the integers whose orbit under $(3x+k)/2$, $k$ prime to 6, reaches a finite set of targets]].
If the generating function of the positive ones is rational, they are,
from some integer on, a union of residue classes modulo $|k|$ closed
under multiplication by 2 and 3. There too the hypothesis is of
another kind. The read status there is that the claims were checked
and the proofs were not verified.

New to the corpus are the modulus $q>1$, where the conclusion for a
finite loss sum is a union of residue types and not a constant, the
general multiplier $a$, clause (e), and the examples in (d).

**The search behind "new".** On 2026-12-24 the ledger, the theory and
research pages and the library's cards were searched for "harmonic
criterion", "loss sum", "harmonic sum", "boundary sum", "one-sided
sum", "residue type", "invariant set", "density zero or one",
"density 0 or 1", "zero-one law", "Borel-Cantelli", "irrational
rotation", "continuity of translation", "summable boundary", "almost
invariant", "odd child", "union of residue classes" and the relations
$f(2n)=f(n)$ and $f(2n+1)=f(3n+2)$ in the letters $f$ and $b$. The
pages named above are those found to hold a comparable statement. No
search of the literature was made.

## Standing

Proved at tier 0. The argument is that of the harmonic-criterion page
for $q=1$ and $a=3$, carried out for general $a$ and $q$. Clause (e)
derives from the loss sum the density-zero statement that the
harmonic-criterion page takes from L12442. The card's author derived
each step of the proof as written here. No review under
`docs/verification.md` is filed.

**Dependency roles.** The proof uses no numbered claim and no
published theorem beyond textbook measure theory and Fourier series.
L14213, El Jaouhari's Theorem C and the claims named for comparison
or on the Roadmap are not used in it.

## How to verify

Read the [proof](_proof.md). The points to check are the two halves
of a cell for both signs of $\varepsilon$, that only the drops have
to be summable, that the translation by $q2^{-h}$ moves every cell to
the next one of its class, the offsets $0\le k<a$ in the dilation by
$a$, and the common exponent $\omega$ that returns each residue to
itself.

The
[[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence/_index|evidence program]]
tests the halves, the translation, the drops and the offsets exactly,
and classifies the functions of odd period with the hypotheses. The
limit itself is not a finite statement and is not tested. From the
repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/evidence/main.py
~~~

## Roadmap

- [x] The theorem for every modulus $q$ prime to $2a$ and every
  multiplier $a$ that is not a power of 2.

- [ ] For $3x+1$, bound the loss sum of the starts that enter a
  nontrivial cycle, or of the starts with divergent orbit. This is
  not a weaker step than the targets
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, which says that there is no nontrivial cycle]],
  and
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529, which says that no orbit diverges]].
  [[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (tier 0) gives every class of starts with intersecting forward orbits a positive natural density]].
  So each of the two sets, if it is not empty, has neither density 0
  nor density 1, and by (a) its loss sum is infinite. With L13901 the
  finiteness of the first sum is equivalent to L526, and that of the
  second to L529.
