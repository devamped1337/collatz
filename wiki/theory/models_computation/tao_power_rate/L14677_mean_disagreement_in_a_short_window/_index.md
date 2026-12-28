---
name: theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window
desc: |
  For windows of K consecutive integers with ln K = o(ln X), the
  mean number of places where an invariant function differs from
  its value at the left end has an explicit leading term, under
  the Subspace Theorem. As a proportion of the window it has
  exact order sqrt(ln K/ln X) for a nonconstant function. The
  existence of a nonconstant invariant is open.
tags: []
sources: []
id: L14677
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on the positive integers and the
  constants L(0,i) of L14311 for the pair u,u+i. Put
  gamma=1-(log_2 3)/2. Say that n and n+i never coalesce if
  at no common date their sites and their numbers of earlier
  odd sites both agree. Let K=K(X)>=2 be integers with
  ln K=o(ln X) as X tends to infinity, and put
  A(K)=sum over 1<=i<K of L(0,i).
  (a) The number of pairs (n,i) with 1<=n<=X, 1<=i<K such
  that n,n+i never coalesce is
  (2 sqrt(gamma/pi)+o(1)) A(K) X/sqrt(log_2 X).
  For integers b,k>=1 with k=o(b) and x uniform on the
  integers of [2^b,2^(b+1)), the mean proportion of the
  0<=i<2^k for which x,x+i never coalesce is
  (2 sqrt(gamma/pi)+o(1)) 2^(-k) A(2^k)/sqrt(b).
  (b) Assume the finite-place rational Subspace Theorem. For
  a function f on the positive integers with f(Tx)=f(x) for
  all x, let s(f) be the sum of the squares of the natural
  densities of its level sets, as in L14559. Then the sum
  over 1<=n<=X of the number of 1<=i<K with
  f(n+i) different from f(n) is
  (2 sqrt(gamma/pi)(1-s(f))+o(1)) A(K) X/sqrt(log_2 X),
  with o(1) uniform in f.
  (c) There is an absolute C with
  K sqrt(floor(log_2 K))/4 <= A(K) <= C K sqrt(ln(2K))
  for every integer K>=2.
  (d) Under the assumption of (b), if f is not constant, the
  mean over 1<=n<=X of the proportion of the 1<=i<K with
  f(n+i) different from f(n) lies, for all large X, between
  c(1-s(f)) sqrt(ln K/ln X) and C'(1-s(f)) sqrt(ln K/ln X),
  with absolute c,C'>0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14311, L14401, L14558, L14559]
created: 2026-12-24T10:36:37Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_proof|_proof]]: The asymptotic for one moving shift holds along every sequence
of shifts in the window, hence uniformly. Sum it over the
window. Averaging the pair constants over a full set of
residues compares two independent binomial counts.

[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence/_index|evidence/]]: Checks exactly the average of count differences over all pairs
of residues, its lower bound, and the growth of the fair means
with the date, for 3x+1 and 3x-1. On 3x-1 it checks that
coalesced starts have equal cycle labels. Printed window
proportions on that map are observations and prove nothing.

***

**In a window of $K=X^{o(1)}$ consecutive integers the mean
proportion of places where an invariant function differs from its
value at the left end is an explicit constant times an average of
the pair constants, divided by $\sqrt{\log_2X}$. For a nonconstant
invariant its exact order is $\sqrt{\ln K/\ln X}$, under the
Subspace Theorem.**

## Statement

On the positive integers let $T(2x)=x$, $T(2x+1)=3x+2$, let $J_t(x)$
count the odd sites $T^ix$ with $0\le i<t$ and put
$\gamma=1-\tfrac12\log_23$. Two starts $x,y$ *coalesce* if
$T^tx=T^ty$ and $J_t(x)=J_t(y)$ at some $t\ge0$. For $i\ge1$ let
$L(0,i)$ be the constant of
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
for the pair $u,u+i$. Let $K=K(X)\ge2$ be integers with
$\ln K=o(\ln X)$ as $X\to\infty$, and put
$$
                    A(K)=\sum_{1\le i<K}L(0,i).
$$

* **(a)** As $X\to\infty$, the number of pairs $(n,i)$ with
  $1\le n\le X$ and $1\le i<K$ for which $n,n+i$ never coalesce is
  $\bigl(2\sqrt{\gamma/\pi}+o(1)\bigr)A(K)\,X/\sqrt{\log_2X}$.
  Also, for integers $b,k\ge1$ with $k=o(b)$ and $x$ uniform on the
  integers of $[2^b,2^{b+1})$, the mean proportion of the shifts
  $0\le i<2^k$ for which $x,x+i$ never coalesce is
  $\bigl(2\sqrt{\gamma/\pi}+o(1)\bigr)\,2^{-k}A(2^k)/\sqrt b$ as
  $b\to\infty$.
* **(b)** Assume the
  [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
  Let $f$ be a function on the positive integers with $f(Tx)=f(x)$
  for every $x$, and let $s(f)$ be the sum of the squares of the
  natural densities of its level sets, as in
  [[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]].
  Then the sum over $1\le n\le X$ of the number of $1\le i<K$ with
  $f(n+i)\ne f(n)$ is
  $\bigl(2\sqrt{\gamma/\pi}\,(1-s(f))+o(1)\bigr)A(K)\,X/\sqrt{\log_2X}$,
  where $o(1)$ is uniform in $f$ for a given function $K(X)$.
* **(c)** There is an absolute constant $C$ such that every
  integer $K\ge2$ satisfies
  $\tfrac14K\sqrt{\lfloor\log_2K\rfloor}\le A(K)\le CK\sqrt{\ln(2K)}$.
* **(d)** Assume the Subspace Theorem as in (b), and let $f$ be not
  constant. For all large $X$ the mean over $1\le n\le X$ of the
  proportion of the $1\le i<K$ with $f(n+i)\ne f(n)$ lies between
  $c\,(1-s(f))\sqrt{\ln K/\ln X}$ and
  $C'(1-s(f))\sqrt{\ln K/\ln X}$, with absolute constants $c,C'>0$.
  How large $X$ must be may depend on $f$ and on the function $K(X)$.

## What it says

Take $f=G$, the indicator of the starts that reach 1, and suppose
that some start does not. Then $G$ takes both values in some windows of
$K$ consecutive integers, and (d) gives the average amount of
variation. It has order $\sqrt{\ln K/\ln X}$, which tends to zero, so
most windows that are short on the logarithmic scale are nearly
constant. The same order bounds the average from below. By (b)
the size depends on $f$ only through $1-s(f)$. For $G$ this number is
$2\rho(1-\rho)$ with $\rho$ the density of the starts that reach 1.

The factor $A(K)/(K-1)$ is an average of coalescence distances of
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]]
between the identity and the translations by $1,\ldots,K-1$. It is
defined from fair binary digits alone.

For $K\to\infty$,
[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]] (d)
applied with $K-1$ gives
$$
 A(K)\sim K\sqrt{\log_2K/(\pi\gamma)}.
$$
Thus in (a) the mean proportion of shifts that never coalesce is
$\bigl(\tfrac2\pi+o(1)\bigr)\sqrt{\ln K/\ln X}$ without the
Subspace Theorem. Under that theorem, (b) gives the mean proportion
of disagreements in (d) as
$\bigl(\tfrac2\pi(1-s(f))+o(1)\bigr)\sqrt{\ln K/\ln X}$. Both
formulas require $\ln K=o(\ln X)$.

## What it does not give

It does not say whether a nonconstant invariant exists, so it does not
decide the conjecture. It has the factor $1-s(f)$ on both sides and
gives no lower bound on the density of a set of exceptions. All
statements are means over the left end $n$. They do not
show that a given window, or most windows, contains a disagreement.

The method needs $\ln K=o(\ln X)$. At $K=X^\theta$ with fixed
$0<\theta<1$ the hypothesis of L14401 on the shift fails for most
shifts in the window, and by (c) the numbers $L(0,i)\sqrt{\gamma/\log_2X}$
do not tend to zero on average. Windows of that size are on file under
the Subspace Theorem. For a mark $f$ of variance $V$, $X=2^n$ and a
shift $k$ uniform on $1,\ldots,K$ with $K=o(X)$, L14560 (a) gives the
mean over $x\le X$ of $(f(x+k)-f(x))^2$ as
$\frac{4V}\pi\arcsin\sqrt{\log_2K/n}+o(1)$, in mean square over $k$.
The pair formula `rem_pair_formula` in
`paper/parts/p02_two_starts/polynomial_samples.tex`, applied to $n$ and
$n+i$ with $i$ uniform up to $X^\theta$, gives the limit
$(1-s(f))\frac2\pi\arcsin\sqrt\theta$ for the mean proportion of
disagreements. When $\ln K=o(\ln X)$ the main term of L14560 (a) tends
to zero and its error $o(1)$ is not shown to be smaller, so it does
not give (b). The variance of the means over aligned blocks is in
[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_index|L14136]].

No rate is given for the $o(1)$ terms. The asymptotic for $A(K)$
from L14667 does not remove the arithmetic hypothesis in (b).

## What was on file and what is new

* For a single shift, a moving shift $i=X^{o(1)}$ included, the
  asymptotic is on file: L14401 and, in
  `paper/parts/p02_two_starts/pair_law.tex`,
  `pair_law_fixed_shift`, `pair_mark_increment` and the remark
  `neighbours_constants`. For fixed maps it is L14558 (f) and
  L14559 (b).
* [[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
  and, in the same file, `pair_typical_shift` and
  `pair_typical_disagreement` assume the Subspace Theorem and take the
  shift $k$ uniform on $1,\ldots,K$. Clauses (b) and (c) of L14560
  have $K\to\infty$. Its clause (b) is the limit
  $L(0,k)/\sqrt{\log_2K}\to1/\sqrt{\pi\gamma}$.
  Its clause (c) says, for $\ln K=o(\ln X)$, that the proportion of
  $x\le X$ at which $x,x+k$ never coalesce, divided by
  $\frac2\pi\sqrt{\ln K/\ln X}$, tends to one. Both hold in mean
  square over $k$, which is more than convergence of the mean. So under
  the Subspace Theorem and for $K\to\infty$ L14560 contains the count
  of (a) and the size of $A(K)$ in (c), with the constants:
  $A(K)\sim K\sqrt{\log_2K}/\sqrt{\pi\gamma}$, and the count of (a) is
  $\bigl(\tfrac2\pi+o(1)\bigr)KX\sqrt{\ln K/\ln X}$. The proof of its
  clause (c) also has the asymptotic (5) of the proof here, uniformly
  in the shifts up to $K$. Clauses (a) and (c) here add that they do
  not assume the Subspace Theorem, on which the proof of L14560 (b)
  rests, and that they hold for every $K\ge2$, bounded $K$ included,
  with the explicit lower bound in (c).
* [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
  contains (b) for a window of fixed length $K$ and a bounded real
  $f$. In its test formula take the family $x,x+1,\ldots,x+K-1$ and for
  $g$ the proportion of the entries of the vector that differ from the
  first. Two independent draws from the natural law of $f$ differ with
  probability $1-s(f)$. The sum of $w_A|A^c|$ over the splits, with
  the first index in $A$, is the sum of the distances between $x$ and
  $x+i$, which is $A(K)$. L14561 also bounds the probability of three
  or more values in a window of fixed length by $O((\log X)^{-3/2})$.
  Its error terms are for a fixed family, so neither statement is on
  file for a window that grows with $X$. Clause (b) is the first of
  them for such a window. Nothing is proved here about three or more
  values in a growing window.
* The upper bound of order $\sqrt{\ln K/\ln X}$ for the mean
  proportion of shifts that never coalesce is part (ii) of
  `neighbours_coalesce` in
  `paper/parts/p02_two_starts/pair_law.tex`. Part (iii) bounds the
  number of $x\le X$ with $f(x)\ne f(x+k)$ for each shift $k$, and its
  mean over the window gives an upper bound of the same order for the
  proportion of disagreements in (d), without the factor $1-s(f)$.
  Neither part needs the Subspace Theorem.
* The page
  [[research/basin_section_rigidity/kernel_geometry|kernel geometry]],
  section "The average over shifts", has clause (c) up to the constant:
  the lower bound at powers of two, by the same average over residues,
  and the order $\sqrt{\ln N}$ of the mean of $L(0,k)$ over $k\le N$.
  It does not assume the Subspace Theorem. Clause (c) adds only the
  constant $\tfrac14$ for every $K\ge2$.
* `ik_energy` in `paper/parts/p03_long_parity_words/joint_digits.tex`
  sums the pair law over pairs of increments with fixed weights, and
  its proof has the bound $L(0,h)\ll\sqrt{\ln(2+h)}$ and the linear
  term of the error function. There the weights do not depend on $X$.
* `paper/parts/p02_two_starts/short_intervals.tex` gives the limit law
  of $\ln D_\infty$ for the proportion $D_\infty$ in the second
  sentence of (a), when $\sqrt b=o(k)$ and $k=o(b)$. Its comparison
  does not yield the mean of the proportion; (a) gives this mean in
  terms of $A(2^k)$.

The asymptotic for one shift is uniform over the shifts of the
window. L14667 (d) gives the constant for their mean as $K\to\infty$.
The following points concern the whole window.

* Clause (a) sums L14401 over the window. It includes bounded $K$,
  and with (c) gives the exact order $\sqrt{\ln K/\ln X}$ of the
  mean proportion of shifts that never coalesce without the
  Subspace Theorem.
* in clause (c), the explicit constant in the lower bound;
* clause (b): the factor $1-s(f)$ for the disagreements of an
  invariant function, summed over a window that grows with $X$, with
  an error uniform in $f$;
* in clause (d), the lower bound and the factor $1-s(f)$ in the upper
  bound, and with L14667 (d) the constant $\frac2\pi(1-s(f))$ of the
  mean proportion of disagreements for $K\to\infty$.

**The search behind "new".** Run on 2026-12-24 over the ledger
`wiki/lemmas.md`, the theory pages, the research pages and the library
cards, by fixed strings: `never coalesce`, `permanent disagreement`,
`L(0,k)`, `L(0,i)`, `L_{0,k}`, `typical shift`, `average over shifts`,
`short window`, `mean disagreement`, `exceptional fraction`,
`exceptional proportion`, `shift energy`, `A(K)`, `1-s(f)`,
`kappa(f)`, `pi gamma`, `\pi\gamma`, `(2/pi) sqrt`,
`sqrt(log K/log X)`, `sqrt(ln K/ln X)`, `\sqrt{\log K/\log X}` and
`arcsin`. The paper's part on two starts was searched for the same
strings. Every theory or research page of this subject that matched
was read at the matching lines, and the cards and proof pages of
L14560 and L14561 were read in full. Apart from L14560 and the page
on kernel geometry, no page or ledger row gives a mean over the shifts
of a window of the number of pairs that never coalesce or of the pair
constants, and none gives the number of disagreements of an invariant
function summed over a window that grows with $X$. No search of the
literature was run.

## Standing

Proved at tier 0. The statement and its argument come from a working
text written with Claude Opus (versions 5.5 and 5.6), the model
and versions of each reading and derivation below as well. A
second reader, Claude Opus in a separate fresh context with the charge
to refute the text, read it. The card's author, Claude Opus in a further
separate context that took no part in the working text or in its
reading, derived the proof on the [proof page](_proof.md). Before the
card was filed, Claude Opus in one more separate fresh context derived
each step of the proof page again and ran the evidence program. That reading is not a review under
`docs/verification.md` and confers no tier. Every reader is a language
model in its own context, and none is a human reader. The writer, the
card's author and the readers are one model family in separate
contexts. No independent verification record is filed.

All the claims it rests on are at tier 0. They were read for the
clause used and were not derived again; the heaviest is L14401.
Clauses (b) and (d) assume a published theorem, the finite-place
rational Subspace Theorem, through the label law of L14401. Clauses
(a) and (c) do not assume it.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
supplies the probability that $n,n+i$ never coalesce along every
sequence of shifts $i=X^{o(1)}$, and the limiting independence of the
two components given this event.
[[theory/models_computation/tao_power_rate/L14311_permanent_failure_of_counted_coalescence/_index|L14311]]
defines $L(0,i)$ and gives the fair survival constant
$2L(0,i)/\sqrt\pi$.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds fair survival uniformly in the shift, which gives the upper
bound in (c).
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (d)]]
supplies that $L(0,i)$ is at least one and is the limit of
nondecreasing fair means, for the lower bound in (c).
[[theory/models_computation/tao_power_rate/L14559_sections_of_an_invariant_separate_by_coalescence_distance/_index|L14559]]
supplies the densities of the level sets, the number $s(f)$ and
$s(f)<1$ for nonconstant $f$.
The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters clauses (b) and (d) only through the label law of L14401, with
the parameters used there. The library records a check of the printed
statement.

## How to verify

In the [proof](_proof.md) check first the step from sequences of shifts
to uniformity over the window. Then check that the error function may
be replaced by its linear term, that unequal values force permanent
non-coalescence, and the average over residues. The
[[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/evidence/_index|evidence program]]
checks that average exactly for small lengths.

## Roadmap

[[theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/_index|L14667]] (d)
gives $A(K)/(K\sqrt{\log_2K})\to1/\sqrt{\pi\gamma}$ without the
Subspace Theorem. The resulting coefficient in (b) matches the
small-$\theta$ expansion of $(1-s(f))\frac2\pi\arcsin\sqrt\theta$
at $K=X^\theta$.

Under the finite-place rational Subspace Theorem,
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409]]
gives the law for each deterministic shift $1\le k\le X$, including
polynomial shifts. Write $\Pi_X(k)$ for the probability that $n,n+k$
never coalesce, with $n$ uniform through $X$. For $f$ as in (b),
$\Pr(f(n)\ne f(n+k))=(1-s(f)+o(1))\Pi_X(k)$. Take the empty
visit set and trivial clock quotients. Given permanent disagreement,
the two component labels tend in total variation to independent draws.
The function $f$ is constant on each component, and coalescence forces
the two values to agree.
