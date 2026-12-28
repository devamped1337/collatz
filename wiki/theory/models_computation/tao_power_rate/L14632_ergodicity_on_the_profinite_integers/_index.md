---
name: theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers
desc: |
  The maps 3x+1 and 3x-1, extended to the profinite integers,
  do not preserve Haar measure, but every set they leave
  invariant has Haar measure zero or one. Haar almost every
  profinite integer has the same residue frequencies. Nothing
  follows for a given integer, and the two signs are conjugate.
tags: []
sources:
  - K. R. Matthews, Some Borel measures associated with the
    generalized Collatz mapping, Colloq. Math. 63 (1992), 191-202.
id: L14632
statement: |
  For c in {1,-1} let T_c be the continuous map of the profinite
  integers Zhat with T_c(x)=x/2 for x in 2 Zhat and
  T_c(x)=(3x+c)/2 otherwise. Let H be Haar probability on Zhat.
  (a) The image of H under T_c has density
  1/2+(3/2)[y=2c mod 3] with respect to H. So T_c does not
  preserve H, and T_c^(-1)(E) is H-null exactly when E is.
  (b) If g is bounded and Haar measurable with g(T_c x)=g(x)
  for H-almost every x, then g is H-almost everywhere constant.
  So a measurable set A for which T_c^(-1)(A) and A differ by a
  null set has H(A)=0 or H(A)=1.
  (c) Let g_1,g_2,... be independent with Pr(g_i=e)=2^(-e) for
  integers e>=1, H_k=g_1+...+g_k, and let Y be the 3-adic
  integer sum_(k>=1) 3^(k-1) 2^(-H_k). Let lambda_c be the law
  on Zhat, the product of Z_p over primes p, whose coordinates
  are independent, Haar for p other than 3 and distributed as
  c Y for p=3. Then lambda_c is the only T_c-invariant Borel
  probability that is absolutely continuous with respect to H.
  For every bounded Borel function F and H-almost every x the
  means of F(T_c^i x) over 0<=i<n tend to the integral of F
  against lambda_c as n tends to infinity.
  [map: shortcut 3x+1 and 3x-1 on the profinite integers]
status: proved
tier: 0
depends_on: [L13756]
created: 2026-12-24T09:53:42Z
updated: 2026-12-26T02:29:55Z
---

# theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/_proof|_proof]]: An invariant function depends on the odd coordinates only
through a function that equals its mean over one step. The
walk of whole odd returns forgets its starting class, and
its densities converge in mean, so that function is constant.

[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence/_index|evidence/]]: Integer enumeration checks the image density, the absence of
proper invariant unions of classes for every modulus through
600, the parity bijection, the reachability of one fixed class
and the exact laws of the 3-adic sum through modulus 729.

***

**On the profinite integers the map $3x+1$ has no measurable
invariant set of Haar measure strictly between zero and one,
although it does not preserve Haar measure. The same holds for
$3x-1$.**

## Statement

Let $\widehat{\mathbb Z}=\prod_p\mathbb Z_p$ be the profinite
integers with Haar probability $H$, which gives each class
modulo $N$ the measure $1/N$. For $c\in\{1,-1\}$ let
$$
 T_c(x)=x/2\quad(x\in2\widehat{\mathbb Z}),\qquad
 T_c(x)=(3x+c)/2\quad(x\notin2\widehat{\mathbb Z}).
$$
This is the continuous extension of the shortcut $3x+1$ map for
$c=1$ and of the shortcut $3x-1$ map for $c=-1$. Brackets are
indicators.

* **(a)** The image of $H$ under $T_c$ has density
  $\tfrac12+\tfrac32[y\equiv2c\bmod3]$ with respect to $H$. So
  $T_c$ does not preserve $H$. It is *nonsingular*:
  $H(T_c^{-1}E)=0$ exactly when $H(E)=0$.
* **(b)** If $g$ is bounded and Haar measurable with
  $g\circ T_c=g$ almost everywhere, then $g$ is almost everywhere
  constant. So a measurable set $A$ that differs from
  $T_c^{-1}A$ by a null set has $H(A)\in\{0,1\}$.
* **(c)** Let $g_1,g_2,\ldots$ be independent with
  $\Pr(g_i=e)=2^{-e}$ for $e\ge1$, let $H_k=g_1+\cdots+g_k$ and
  $$
   Y=\sum_{k\ge1}3^{k-1}2^{-H_k}\in\mathbb Z_3 .                \tag{1}
  $$
  Let $\lambda_c$ be the law on $\prod_p\mathbb Z_p$ with
  independent coordinates, Haar for $p\ne3$ and distributed as
  $cY$ for $p=3$. Then $\lambda_c$ is the only $T_c$-invariant
  Borel probability that is absolutely continuous with respect to
  $H$. For every bounded Borel function $F$ and $H$-almost every
  $x$,
  $$
   \frac1n\sum_{0\le i<n}F(T_c^i x)\longrightarrow
         \int F\,d\lambda_c .                                    \tag{2}
  $$

## What it says

Clause (b) is ergodicity for a nonsingular map: Haar measure is
not invariant, and the invariant sets are still trivial. Clause
(c) describes one orbit of a random profinite integer. For
Haar-almost every $x$ and every $N$ at once, the orbit of $x$
visits each class $r$ modulo $N$ with frequency
$\lambda_c(r+N\widehat{\mathbb Z})$. For moduli prime to three
that is $1/N$. Modulo three it is $0,\tfrac13,\tfrac23$ on the
classes $0,c,2c$. So $\lambda_c$ and $H$ are not equivalent:
$\lambda_c(3\widehat{\mathbb Z})=0$.

There is a reading for sets of positive integers. Let $U$ be a set
of positive integers with $n\in U$ exactly when $T_c n\in U$. For
each class take the sum of $1/n$ over the members $n\le X$ of $U$ in
it, divided by $\ln X$. The substitutions $n=2m$ and $n=2m+1$ show
that every limit along a sequence of cutoffs $X$ has the form $gH$
with $0\le g\le1$ and $g\circ T_c=g$, so (b) makes $g$ constant.
The conclusion is that along every such sequence $U$ has the same
logarithmic share in all classes of a modulus. It is on file for
both signs:
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|clause (d2) of L13770 gives it for the odd members of U and every modulus]],
and the factorization of $n$ into a power of two and an odd number
extends it to $U$.

## What it does not give

Every integer lies in a set of Haar measure zero, so (b) and (c)
say nothing about the orbit of a given integer. They say nothing
about how many positive integers reach one.
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
reads the densities of the components of the positive integers from
reciprocal masses, and (b) puts no bound on those densities.

The map $x\mapsto-x$ carries $T_1$ to $T_{-1}$ and preserves $H$,
so the claim cannot separate $3x+1$ from $3x-1$, which has three
known positive cycles. Sums over positive integers can separate the
two ternary laws.
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]
samples the density of $\pm Y$ modulo $3^j$ at the positive odd
integers. The centered harmonic sums grow like $(3/2)^j$ for $-Y$,
and for $Y$ each increment is at most $\tfrac12\ln\tfrac43$.

No rate is given in (2). On the 3-adic coordinate the $L^p$ norms
show no contraction that is uniform over the starting density. For
$c=1$ and $1<p<\infty$,
[[theory/models_computation/tao_power_rate/L15048_essential_norms_of_syracuse_powers/_index|L15048]]
shows that $n$ odd returns act on the functions of mean zero in
$L^p(\mathbb Z_3)$ with norm at least one, for every $n$. In the
3-adic distance the start is forgotten at a uniform rate: after $n$
odd returns with the same gaps, the difference of two starts is
multiplied by $3^n$ and a unit.

The additive constant matters. For
$x\mapsto x/2,\ (3x+5)/2$ the set $5\widehat{\mathbb Z}$ is
invariant and has measure $1/5$. The proof uses $c=\pm1$ to move
between all classes modulo every integer prime to six.

## What was on file and what is new

Two proofs on file contain the main step for the odd part of the
problem.
[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_proof|The proof of L13759 (b2)]]
shows that a bounded function on $\mathbb Z_3$ equal to its mean
over the odd-to-odd step is constant, and
[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_proof|the proof of L13770 (d2)]]
extends this to $\mathbb Z_3\times\mathbb Z/m\mathbb Z$ with $m$
prime to six. Both use the digit estimate (E3) of L13756, as the
proof here does. What is new is the passage to the map itself on
all of $\widehat{\mathbb Z}$, with its binary coordinate: the
statement (b), the uniqueness in (c) and the frequencies (2) at
Haar-almost every point.

The law of $Y$ is on file.
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159 shows from Tao's Proposition 1.14 that it is absolutely continuous on the 3-adic integers]],
and
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 states that the densities of its finite sums converge in mean]].
The proof here derives both facts from (E3) in a few lines.
[[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]]
at bias $1/2$ says more about this density: it lies in $L^q$ for
every $1<q<2$ and not in $L^2$.
[[theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_proof|The proof of L15044]],
for the two words of length one with equal weights, says that the law
of $Y$ is the only law on $\mathbb Z_3$ invariant under the random
choice of $y/2$ or $(3y+1)/2$. That is a statement on $\mathbb Z_3$
with fresh randomness. Clause (c) concerns the invariant
probabilities of the map $T_c$ on $\widehat{\mathbb Z}$.

[[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]] meets $\lambda_1$ on the positive integers. Its law $\lambda_M$ on
the residues modulo $M$ is the image of $\lambda_1$. Take $x$ uniform on
$[1,X]$, dates $t$ comparable with $\log X$ and
$\gamma=1-\tfrac12\log_23$. If
$(\log_2X-\gamma t-\log_2m)/\sqrt t\to\infty$, the claim gives that the
law of $T_1^tx$ modulo $m$ is within $o(1)$ in total variation of the
image of $\lambda_1$, uniformly in $m$. That is a statement about one
date and a growing range of starts. It says nothing about invariant sets
or about time means along one orbit.

Even without (b) or (E3), there is at most one absolutely continuous
invariant probability in (c). Take $c=1$ and approximate an absolutely continuous
probability in total variation by one whose density is constant on
the classes of a modulus. After finitely many steps the binary
coordinate of the approximation is Haar and independent of the odd
coordinates, which from then on follow the fair choice above. On the
classes modulo an odd integer that choice keeps $-1$ in place with
probability at least $1/2$, and it leads to $-1$ from every class, by
the lemma in Section 4 of the [proof](_proof.md). So the image laws
converge weakly to $\lambda_1$, and an absolutely continuous
invariant probability must equal $\lambda_1$. This argument alone
does not show that $\lambda_1$ is absolutely continuous.

For $3x+1$ the image densities are on file too. The functions
$K_j$ of
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (2)]],
read on $\mathbb Z_3$, are the densities of the images of $H$ under
$T_1^j$. So $K_1$ is the density in (a), and L13901 (4) gives the
convergence in mean of the $K_j$. That claim draws no conclusion
about invariant sets of $\widehat{\mathbb Z}$.

The measure $\lambda_c$ is not new either. Matthews (*Colloq. Math.* 63
(1992), 191–202) extends a class of maps containing these two to
$\widehat{\mathbb Z}$ and constructs finitely many invariant
probabilities. His Lemma 4.5 says that each of them is ergodic
for its own null sets. That gives (2) at $\lambda_c$-almost every
point. It does not say that the measure is absolutely continuous,
and it leaves open the invariant sets that it does not see.
[[../library/matthews_1992_borel_measures/_index|The library holds the paper; it is cited for comparison and nothing here rests on it]].
[[../library/matthews_watts_1984_generalized_syracuse/theorem_3|Theorem 3 of Matthews and Watts]]
gives uniform frequencies on $\mathbb Z_2$ alone, where Haar
measure is preserved.

[[theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_index|L15026]]
classifies the stationary laws of random rules on the 3-adic units
that apply inverse branches $z\mapsto(2^gz-1)/3$ with gaps from a
finite set. Such a rule can have several stationary laws, and the
high digits of each are independent and uniform. Here the steps go
forward and the gaps are unbounded. Neither claim implies the other.

**The search behind "new".** The ledger, the theory and research
pages, the paper and the library were searched on 2026-12-24 for
profinite, polyadic, ergodic, nonsingular, invariant measure,
invariant probability, stationary law, skew product, harmonic
function, Haar-almost, $\mathbb Z_2\times\mathbb Z_3$ and residue
class near the words component and invariant set. No page found
determines the invariant sets of the map on $\widehat{\mathbb Z}$ or
the frequencies of Haar-almost every orbit there. The comparison with
the ledger covers the claims through L15093 (2026-12-25). Outside the
sources named above no literature search was made.

## Standing

Author-recorded, tier 0. No independent verification record is
filed.

The statement of clause (b) and a first argument for it come from a
working text written by Claude Opus. That argument follows a fixed
number of shortcut steps. It uses the density in (a) and an
absolutely continuous limit law, but it states neither the
uniqueness in (c) nor the frequencies (2). A second reader, also
Claude Opus, in a fresh context, was charged to refute the text. It
derived the argument again and identified the limit law with the law
of $Y$.

The card's author, also Claude Opus, took no part in the working text
or its check. It stated clauses (a) and (c) and derived the argument
on the [proof page](_proof.md) for this card.
That argument shares two steps with the first one: the finite chain
that reaches $-1$ from every class, and uniform integrability of the
densities. It works with whole odd returns, so it needs no estimate
for a fixed number of shortcut steps. A third reader, also Claude
Opus, in a fresh context, derived each of its steps again, those of
clause (c) included, and ran the evidence program. That reading is
not a review under the verification rules and confers no tier.

These four roles were filled by Claude Opus (versions 5.5 and 5.6).
The author and the readers are one model family in separate
contexts. Every reader is a language model in its own context, and
none is a human reader.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), estimate (E3) (tier 0)]]
is the only input, used in clauses (b) and (c). It gives convergence
in mean of the densities of the finite sums of (1), and only that
convergence is used, not its rate. The proof of (E3) was read once
for this card and was not derived again. The martingale convergence
theorem, the pointwise ergodic theorem and the convergence of finite
Markov chains are used as textbook facts.
[[../library/tao_2019_almost_all_orbits/proposition_1_14|Tao's Proposition 1.14]]
states the same convergence and could replace the input. It is not
used.

## How to verify

In the [proof](_proof.md) check that the next binary coordinate
is Haar given the parities read and the odd coordinates, that the
order of the gaps may be reversed in law, and that the bound for
the approximation error is uniform in the number of returns. Then
run the
[[theory/models_computation/tao_power_rate/L14632_ergodicity_on_the_profinite_integers/evidence/_index|evidence program]],
which checks the finite levels exactly.

## Roadmap

The claim has no open obligation. An independent verification
remains.
