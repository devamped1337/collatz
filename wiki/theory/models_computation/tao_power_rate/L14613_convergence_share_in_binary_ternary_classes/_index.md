---
name: theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes
desc: |
  In each residue class modulo 2^a 3^b a nonempty invariant set
  of least member m has at least a fixed multiple of X/m elements
  up to X, once X/m is large. The constant and the threshold are
  explicit up to the constant of L14132, and they are not sharp.
tags: []
sources: []
id: L14613
statement: |
  On positive integers let T(x)=x/2 for even x and (3x+1)/2
  for odd x. Call a set E of positive integers invariant if
  x in E iff T(x) in E for every x>=1. Let c>0 be the
  absolute constant of L14132. Fix integers a,b>=0 and R with
  1<=R<=Q=2^a 3^b. Put u=T^a(R), let s be the number of odd
  T^i(R) with 0<=i<a, let e_0 be the least integer e>=1 with
  2^e>=3u+1, and put M=2*3^(s+b), G=R+2^(a+e_0+M).
  (a) Every positive odd w prime to 3 has a positive integer
  x=x(w)=R mod Q with x<=G w that reaches w in at most
  a+e_0+M-1 steps of T, exactly s+1 of them taken at odd sites.
  The map w->x(w) is injective. (b) If E is invariant and
  nonempty, then for every real X>=10 G min E at least
  cX/(20 G min E) elements of E that are R mod Q lie in [1,X].
  Hence the lower natural density and the lower logarithmic
  density of E relative to the class R mod Q are at least
  cQ/(20 G min E). [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132]
created: 2026-12-24T09:51:33Z
updated: 2026-12-24T23:11:04Z
---

# theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/_proof|_proof]]: Prescribe the first parities of the start and choose one
inverse odd step by its residue modulo a power of three. This
injects the odd members prime to three of an invariant set
into the class, and L14132 counts those members.

[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence/_index|evidence/]]: Exact construction of the transported start for every class
modulo 2^a 3^b in a small range and every odd target prime to
three up to a bound, and the counting steps on predecessors
of five targets. No proper invariant set is available to test
the bound for invariant sets.

***

**A set that the map neither enters nor leaves is empty or has a
positive share of every residue class modulo $2^a3^b$, with an
explicit dependence on its least member and on the class.**

## Statement

Let $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers. Call a
set $E$ of positive integers *invariant* if $x\in E$ exactly when
$T(x)\in E$, for every $x\ge1$. Let $c>0$ be the absolute constant
of
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
Fix integers $a,b\ge0$, put $Q=2^a3^b$ and let $1\le R\le Q$. Let
$u=T^a(R)$, let $s$ be the number of odd sites $T^iR$ with
$0\le i<a$, let $e_0$ be the least integer $e\ge1$ with
$2^e\ge3u+1$, and put
$$
 M=2\cdot3^{\,s+b},\qquad G=R+2^{\,a+e_0+M}.
$$

* **(a)** For every positive odd $w$ prime to three there is a
  positive integer $x(w)\equiv R\pmod Q$ with $x(w)\le Gw$ that
  reaches $w$ in at most $a+e_0+M-1$ steps of $T$, exactly $s+1$ of
  them taken at odd sites. The map $w\mapsto x(w)$ is injective.
* **(b)** If $E$ is invariant and nonempty, then for every real
  $X\ge10G\min E$ at least $cX/(20G\min E)$ elements of $E$
  congruent to $R$ modulo $Q$ lie in $[1,X]$. Hence the lower
  natural and the lower logarithmic density of $E$ relative to this
  class are at least $cQ/(20G\min E)$.

For a set $S$ and the class $A=\{x\ge1:x\equiv R\bmod Q\}$ the
natural densities relative to $A$ are the limits, upper or lower, of
$\#(S\cap A\cap[1,X])\,/\,\#(A\cap[1,X])$. The logarithmic ones are
those of $\sum_{x\in S\cap A,\,x\le X}1/x$ divided by
$\sum_{x\in A,\,x\le X}1/x$.

## What it says

The class may be any class modulo $2^a3^b$. An odd class modulo
$2^a3^b$ with $a\ge1$ is included, and so are the odd integers of a
class modulo $3^b$, which form a class modulo $2\cdot3^b$. The
residue may be divisible by three, as for $x\equiv3\pmod6$.

Part (a) moves a start into the class at a fixed cost: the number of
steps and the ratio $x(w)/w$ are bounded in terms of the class only.
Part (b) holds for any invariant set. The starts that miss one form
such a set, and so do the starts with an unbounded orbit. If some
start misses one, then by (b) the starts reaching one have upper
natural and upper logarithmic density less than one in the class. So
density one along a single sequence of cutoffs in one class gives
convergence of all starts. That criterion is on file by other
arguments, listed below, and is not part of the claim.

## What it does not give

Upper density one of the starts reaching one is not established for
any class. The number $G$ contains the power $2^M$ with
$M=2\cdot3^{s+b}$ and is not optimized, and $c$ is not evaluated. The
claim gives no deadline for the arrival at one. The clauses of
[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757]]
with a clock, (a2) and (a3), keep their hypotheses.

## What was on file and what is new

The proof of L13757 (a1) contains a transport into the odd classes. It
is injective, takes a fixed number of odd steps and multiplies the
size by at most a constant that depends on the class. Even classes are
reduced to odd ones by doubling. Part (a) follows that construction
with the first $a$ parities prescribed in place of the first
valuations. What it adds is the explicit number $G$, the explicit
bound on the number of steps and one construction for all classes.

L13757 (a1) states the criterion for convergence by density in one
class relative to L13707 (a), which rests on sections of the entropy
route. It uses that input at one point, to give a nonempty set of
starts missing one a positive lower density. In (b) the count of L14132
takes this place. The count is explicit in $\min E$ and holds for every
$X\ge10G\min E$.

The criterion also follows without L13707 from results on file. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (3)]]
the share of an invariant set in each odd class modulo $2^{d+1}3^e$
tends to its natural density, and
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
bounds that density below by $c/(2\min E)$. This gives the odd classes,
and halving gives the others.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
contains the criterion for $a\le1$, stated with the share of the odd
members of a class modulo $3^e$ in $(X/4,X)$ that miss one. For the
modulus one the [[research/consequences_of_joined_claims|page on joined claims]]
adds a deadline.
[[../library/monks_2006_ap_sufficiency/_index|Monks (2006)]]
proves that the conjecture follows if every element of one arithmetic
progression reaches one.

Two results count the members of a fixed class directly. The corollary
`landing_small_moduli` in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
counts the visits to one target from the class. At the target
$T(\min E)$ it gives a count of the same order in $X/\min E$ as (b),
with a better dependence on the modulus, past a threshold that it does
not evaluate. Under the Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_index|L15017 (i)]]
gives the following. If a start $y$ misses one, then for all large $N$
at least $\kappa N/y$ of the $N$ members of the class in $(NQ,2NQ]$
miss one, with $\kappa>0$ independent of $N$. The modulus there may
grow like a fixed power of $N$, and the threshold is not evaluated.

[[theory/models_computation/tao_power_rate/L14614_convergence_share_in_any_progression/_index|L14614]]
gives a bound like (b) for all moduli, with the transport of L13769 as
an additional input. For the classes here its number $D$ is larger than
$G$, by the formula for $T_*$ in L13769 (b1), so (b) has the better
constant and the smaller threshold.

So what is added is the explicit form of the transport in (a) and the
count (b) with its explicit threshold. The proof uses no limiting law.
Apart from L14132, the results named here are cited for comparison and
are not used.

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
is filed. Part (a) uses no other claim.

**Where the statement came from.** The plan of the proof, the count of
L14132 followed by the transport of L13757 (a1), came from a working
text that stated the criterion for convergence. A second reader, a
separate fresh-context session charged to refute the text, checked that
criterion and found no error.

**Derived for this card.** The card's author, a separate session that
took no part in the working text or its check, derived every step of
the proof page. The explicit transport (a) with the number $G$ and the
count (b) for all invariant sets are the card author's and were not in
the text that the second reader checked. A further separate
fresh-context session rederived each step of the proof and ran the
evidence program before the card was filed. That reading is not a
review under the verification rules and confers no tier.

**The readers.** The writer of the text, its second reader, the
card's author and the later reader were sessions of Claude Opus
(versions 5.5 and 5.6). They are one model family in separate
contexts. Every reader is a language model, and none is a
human reader.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
(tier 0) gives at least $cZ/y$ predecessors of $y$ in $(Z/2,Z]$,
used in (b). It rests on the case $m=1$ of
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
(tier 0), which does not need the Subspace Theorem. The claim assumes
no published theorem.

## How to verify

In the [proof](_proof.md) check the choice of the exponent $e$ modulo
$3^{s+b+1}$, that the resulting site is at least $u$, and that an odd
$w$ can be read off from $x(w)$. Then run the
[[theory/models_computation/tao_power_rate/L14613_convergence_share_in_binary_ternary_classes/evidence/_index|evidence program]],
which checks (a) and the counting steps of (b) exactly on small
classes. It does not test (b) on a proper invariant set, since none is
known.

## Roadmap

The transport and the bound are proved. Whether the starts reaching one
have upper density one is open in every class.
