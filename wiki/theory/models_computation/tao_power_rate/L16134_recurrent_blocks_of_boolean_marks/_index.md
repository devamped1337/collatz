---
name: theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks
desc: |
  A Boolean mark with positive variance needs many
  recurrent blocks even with symbol errors. A finite
  sampling bound counts missed starts. Every fixed
  morphic word is asymptotically independent of a mark.
  The results assume the finite-place rational Subspace Theorem.
tags: []
sources: []
id: L16134
statement: |
  Assume the finite-place rational Subspace Theorem.
  On positive integers use T(2u)=u, T(2u+1)=3u+2 and
  bounded real marks f with f(Tx)=f(x) off a finite set.
  Use binary logs, theta=log 3, h binary entropy, and p_*
  solving h(p_*)=theta p_* in (1/2,1).
  For fixed Boolean f with natural mean in (0,1), take
  1/2<p<p_*, g=1-theta p, R=h(p)-theta p, 0<=rho<R/g,
  0<xi<1/g. Some c,C>0 give the following for all large
  n and log X>=C(log n)^2. Every dictionary of at most
  n^(1/g-xi) binary words of length n misses at least
  c X log n/sqrt(log X) positive starts through X at
  Hamming radius floor(n^rho) in the word of consecutive
  marks. The same size and radius also miss some word
  whose occurrence count through Y times sqrt(log Y)/Y
  has a positive finite limit as Y grows with n fixed.
  Thus the liminf of log recurrent block count divided
  by log n is at least 1/(1-theta p_*).
  For every fixed finite vector of marks and fixed morphic
  word (letter coding of a prolongable fixed point, erasures
  allowed in the morphism), at a uniform position from 1
  through X their joint law approaches in total variation
  the natural mark law times the empirical letter law
  through X. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14137, L14148, L14401, L14560, L14561, L15032]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/_proof|_proof]]: Build many tests of a low bit using histories with
different biases. A count deficit gives simultaneous
disagreement on enough tests to withstand errors.
Compare repeated substituted words at their length scales.

[[theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence/_index|evidence/]]: Compare inverse words with actual parity prefixes.
Check every shift for one pair of forms, the resulting
parity votes, and the per-coordinate incidence bound.

***

**Long blocks of a nondegenerate Boolean mark require
large dictionaries even among the blocks recurring at
a positive multiple of the change frequency.**

## Statement

Use positive $T(2x)=x$, $T(2x+1)=3x+2$. A mark is a
bounded real $f$ with $f(Tx)=f(x)$ except at finitely
many sites. Assume the finite-place rational Subspace
Theorem. Write $\log=\log_2$, $\theta=\log 3$, and
$h(p)=-p\log p-(1-p)\log(1-p)$. There is a unique
$p_*\in(1/2,1)$ with $h(p_*)=\theta p_*$ by monotonicity.
In fact $p_*<1/\theta$ since $h(1/\theta)<1$.

### Dictionaries

Fix a Boolean mark of natural mean in $(0,1)$ and put
$W_n(x)=f(x)\ldots f(x+n-1)$. Take
$$
 1/2<p<p_*,\quad g=1-\theta p,\quad R=h(p)-\theta p,\quad
 0\le\rho<R/g,\qquad 0<\xi<1/g .
$$
There are $c,C>0$ depending only on the mark and these
parameters such that for all sufficiently large integers
$n$ and all $X$ with $\log X\ge C(\log n)^2$, every
dictionary of at most $n^{1/g-\xi}$ binary words of length
$n$ misses at least
$$
                    cX\log n/\sqrt{\log X}                       \tag{1}
$$
positive starts $x\le X$. A miss means Hamming distance
greater than $n^\rho$ from every entry. For the same size
and radius some missed word $w$ satisfies
$$
 0<\lim_{Y\to\infty}\frac{\sqrt{\log Y}}Y
         \#\{1\le x\le Y:W_n(x)=w\}<\infty.                       \tag{2}
$$
In particular if $P(n)$ counts the distinct blocks
occurring infinitely often, then
$$
 \liminf_{n\to\infty}\frac{\log P(n)}{\log n}
                      \ge\frac1{1-\theta p_*}.
$$

### A fixed morphic predictor

Let a morphism $\sigma$ on a finite alphabet satisfy
$\sigma(a)=aw$ with $\sigma^j(w)$ nonempty for all $j\ge0$.
Other letters may be erased. Code each letter of
$\sigma^\infty(a)$ by a single letter to obtain $u$, starting
at position one. For any such fixed $u$ and any fixed
finite vector $F$ of marks, the law of $(F(x),u_x)$ at a
uniform integer $1\le x\le X$ differs by $o(1)$ in total
variation from the natural law of $F$ times the empirical
law of $u_x$ at that cutoff.

## What it says

In (1) a positive proportion is missed at
$X=2^{C(\log n)^2}$. In (2) the word is held fixed while
the sample grows. For a binary predictor the last assertion
gives limiting inferior error at least the smaller natural
letter frequency of the Boolean mark. A constant attains it.

## What it does not give

There is no bound here on the optimal dictionary at
fixed positive relative distortion or on predictors
varying their morphism with $X$. A mark may have genuine
defects. This argument does not exclude any orbit.

## Comparison

[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
describes occurrence weights for fixed windows.
Here an increasing window supplies enough reliable
comparisons to decode most low bits, even with errors.
[[theory/models_computation/tao_power_rate/L14510_predicting_marks_from_digits/_index|L14510]]
treats readers with fixed state and pass bounds. The
morphic conclusion allows substitutions with unequal
lengths and words without limiting letter frequencies.
These are comparisons with the cited statements.

## Standing

Proved, tier 0. A working text supplied the biased parity
tests, the translation argument, and the morphic comparison.
The GPT-6 card author read these derivations and derived
the proof here, using one finite-sample argument also for
recurrence, and the dyadic Fourier law for polynomial growth.
The cited estimates were read as inputs. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
gives absolute continuity conditional on exact block counts.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
provides multiple strict arrivals for each parity test.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the affine disagreement estimate and the bound on
the fair constant in Section 1 of its proof.
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
gives existence of the scaled limits for nonconstant blocks.
For morphic words
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
gives the vector law and macroscopic decorrelation, and
[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_index|L14560]]
gives the dyadic spectral limit in its proof. These are
tier 0 inputs. The last four use the fixed-dimensional
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem, printed page 741]]
through their integer mark laws. We assume that theorem
in dimensions at least two. Its library reading is at
statement level.

## How to verify

In the [proof](_proof.md) check which bits determine a
query, the order of choices of tolerances and block sizes,
the incidence count per error, and the frequency bands
left by polynomial substitutions. The
[[theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/evidence/_index|finite checks]]
compare parity tests from integer and rational lifts.

## Roadmap

The lower bounds and the fixed-predictor limit leave
the actual growth rate of $P(n)$ undetermined.
