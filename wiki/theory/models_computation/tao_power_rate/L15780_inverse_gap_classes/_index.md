---
name: theory/models_computation/tao_power_rate/L15780_inverse_gap_classes
desc: |
  Above the critical fraction of ones, the logarithm
  of the sampled ternary class size has a stretched
  exponential tail at a sublinear threshold. This holds
  with or without a prescribed first one. Individual
  classes can still be exponentially large.
tags: []
sources: []
id: L15780
statement: |
  Use binary logs. Let H_2 be binary entropy and p_* the
  root in (0,1) of H_2(p)=p log 3. Fix p_*<p_0<1. Take
  integers 1<=n<=s with p=n/s>=p_0. Sample n positive
  gaps uniformly with sum s, or uniformly with sum at
  most s. Let S_i be the partial sums. In the chosen
  model M counts all lists with the sampled residue
  A=sum_(i<=n) 3^(i-1) 2^(-S_i) mod 3^n. The latter
  model is uniform on length s binary words with n ones
  at positions s-S_i numbered from zero. The former
  also fixes the first bit to one. There are C,c>0
  and 0<eta<1/2 depending only on p_0 such that
  Pr(log M >= t n^(1-eta)) <= C exp(-c t^(1/eta))
  for all t>=1. For fixed eta the power of t cannot
  increase uniformly over all t, even at fixed rational
  p in [p_0,1). For 0<e<eta/(1+eta) the probability at
  threshold n^(1-e) is <=exp(-n^e) for large n. Each
  model attains >=2^(s H_2(p)-O(n^(1-eta))) residues.
  [map: Syracuse offset law]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15780_inverse_gap_classes

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_proof|_proof]]: Decode successive blocks at their local residues.
Splitting a block controls all moments of the cost
from its mean. A random unit from intermediate gaps
supplies the required power bound on that mean.

[[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/_index|evidence/]]: Compare local posterior weights with full ternary
classes and count completions of both halves under
exact and bounded duration.

***

**Above the critical density of ones, the logarithm of
the class size of a random word stays below a sublinear
power of the count of ones except with stretched
exponentially small probability.**

## Statement

Use binary logs and entropy in bits. Set $\theta=\log 3$
and let $p_*$ be the unique root in $(0,1)$ of
$H_2(p)=\theta p$, where $H_2$ is binary entropy.
Fix $p_*<p_0<1$. Take integers $1\le n\le s$ with
$p=n/s\ge p_0$.

Choose a uniform list of $n$ positive gaps $G_i$ with
total exactly $s$, or choose one uniformly among all
such lists of total at most $s$. Put
$$
 S_j=\sum_{i=1}^jG_i,\qquad
 Y_j=\sum_{i=1}^j3^{i-1}2^{-S_i},\qquad A_j=[Y_j]_{3^j},
$$
with zero initial values. Brackets use unit inverses
and take the least nonnegative residue. The positions
$s-S_i$ give the ones in a length $s$ binary word,
numbered from zero. Total at most $s$ gives all words
with $n$ ones once each. Exact total fixes bit zero to one.

Let $M$ count all lists in the chosen model with the
sampled $A_n$, including the sampled list. There are
$C,c>0$ and $0<\eta<1/2$ depending only on $p_0$ with
$$
 \Pr\{\log M\ge t n^{1-\eta}\}
 \le C\exp(-c t^{1/\eta}) \qquad(t\ge1).                  \tag{1}
$$
At this normalization no larger power of $t$ works over
the whole range, even for fixed rational $p\in[p_0,1)$.

For any fixed $0<\epsilon<\eta/(1+\eta)$ and large $n$,
$$
 \Pr\{\log M\ge n^{1-\epsilon}\}\le\exp(-n^\epsilon).
$$
Each model realizes at least
$2^{sH_2(p)-O(n^{1-\eta})}$ different residues.

## What it says

The sample weights a class in proportion to its size.
One can bound even large deviations by comparing the
probabilities assigned to each word before and after
splitting its gaps into blocks. The proof allows $p$
to approach one.

## What it does not give

There is no bound of subexponential size for every
prescribed record. The proof gives neither an optimal
$\eta$ nor an estimate at $p_*$. It has no consequence
here for the fate of any given positive orbit.

## What was on file and what is new

The affine numerator of
[[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_index|L15051]]
equals $2^sY_n$. It gives the same classes modulo $3^n$.
That result treats more observations, with exponentially
small exceptional probability for each fixed linear
tolerance on compact parameter intervals, assuming the
rational Subspace Theorem. See also the entropy limit in
[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506]].

For the unrestricted layer
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives logarithms of power sums with $o(s)$ error, too
coarse by itself for (1). For $.62498\le p\le .631$,
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|L14108 (1)]]
already implies (1). Its set of source differences has
the unrestricted class size since the first differing
bit distinguishes the integer numerators. Conditioning
independent bits of bias $p$ on the count costs $O(\sqrt s)$
by Stirling's formula. Fixing bit zero to one then costs
$1/p$ and can only shrink the class. The positive moment
bound thus gives $O(\sqrt s\,2^{-a t n^{1-\eta}})$ for
some $a>0$. The exponential absorbs $\sqrt s$ since
$n\asymp s$. A nonempty event requires $t n^{1-\eta}\le s$,
so $t^{1/\eta}\ll t n^{1-\eta}$. The elementary proof
here also reaches below $.62498$ and gives the obstruction
to increasing the tail power at the stated scale.

**The search behind "new".** On 27 December 2026 the
comparison used indexed statements for gap entropy,
class size, geometric gaps and ternary records, including
the results above. It was internal to the corpus.
No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. Section 4 of
*Recovering inverse steps from ternary digits* gives
the stretched exponential estimate. The reader who
wrote *Audit of the information gain and the fixed-count
estimate* checked the information bound, the three
pieces and both duration laws. The reader who wrote
*Equation (8) and the duration transfer* checked the
last two steps assuming the information bound, and
derived the recursive moment argument for (1) and
the obstruction. These reports are separate from the
card author. The readers' models and independence from
the source writer are undocumented. The reports do
not constitute a separate review of the stronger
recursion.

The card author (GPT-6) derived the argument throughout,
using a single event estimate through conditional
probability one half and direct geometric mixing.
No formal check or verification record is claimed.

A separate GPT-6.3 Astra reader, independent of the source
and card authors, reconstructed the entropy recursion and the
two duration transfers from the working proofs at the stated
inputs.

**Dependency roles.** The proof uses elementary entropy,
counting and probability estimates. The cited claims
serve only for comparison.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_proof|proof]]
check how earlier blocks prescribe the next residue,
why the moment induction needs no independence of the
remainder, and how each half transfers to the uniform
law. The [[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/_index|finite checks]]
compare exact posterior weights and completion counts.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/main.py
~~~

## Roadmap

For which fixed $p_*<p_0<.62498$ can one replace the
sublinear scale by a bounded one with an exponential tail
in the logarithm of class size, uniformly for
$p_0\le p<.62498$?
