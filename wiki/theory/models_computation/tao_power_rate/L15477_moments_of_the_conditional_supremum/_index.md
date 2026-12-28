---
name: theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum
desc: |
  For a conditional offset that splits into two independent
  factors, a strict one-word test decides every positive
  moment of the supremum of its density. A second estimate
  bounds the high Fourier coefficients of each factor.
tags: []
sources: []
id: L15477
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Take iid labels D of a finite law on its support. Given them
  choose independently and uniformly from N_D distinct binary
  words of fixed length t with common count r_D at each label,
  positive at some label. Let mu be the conditional law on Z_3 of
  sum_j 3^(j-1)2^(-s_j), s_j the one positions from 1. Use
  R_D=3^r_D/N_D and Haar probability. (a) If E R_D^alpha<1,
  alpha>0, the alpha-moment of the sum of squared absolute
  Fourier coefficients of mu at orders above 3^d is
  O_A((1+d)^(-A)) for every A>0. (b) Suppose each word set
  is in bijection with a product of two word sets of the same
  length and count, of sizes N_(u,D), u=1,2. The word numerator
  sum_j 3^(j-1)2^(t-s_j) equals the sum of the two numerators
  plus a label constant. Assume E ln(3^r_D/N_(u,D))<0 for each u.
  Then mu almost surely has a continuous density f, and for
  any v>0, E ||f||_infinity^v<infinity iff E R_D^v<1.
  The bounds in (a) and (b) are uniform on compact families
  of positive label laws with the respective strict tests,
  word sets and exponents fixed. [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L14301, L15032, L15043]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_proof|_proof]]: A new frequency forces a nonzero first carry. To bound a
supremum, compare the largest possible ratio of log norm to
label divergence on a string with the ratio on its pieces.

[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence/_index|evidence/]]: Test the two-factor example and every cut on short label
strings. Compare reversed lifts with the direct phases
and detect new characters by the first carry.

[[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths|paths]]: The entropy of the Fourier paths pays for phase energy
after charging the total deficit on disjoint marked
intervals. The chosen list costs an arbitrarily small
fraction of the label divergence to describe.

***

**The full word set decides the supremum moment even when
neither factor has the corresponding square moment.**

## Statement

Assume the rational Subspace Theorem at infinity, two, and three.
Take independent labels with the same probability law $\Pi$ on a
finite alphabet, keeping only the support. A label $D$ specifies
$N_D$ distinct binary words of length $t$ with $r_D$ ones. The
length is common to all labels and some $r_D$ is positive.
Conditional on the entire label sequence choose the words
independently and uniformly in their respective sets.

Let $\mu$ be the resulting conditional law on $\mathbb Z_3$ of

$$
 Y=\sum_{j\ge1}3^{j-1}2^{-s_j},
$$

where $s_j$ are the successive one positions in the concatenation,
numbered from one. Write $R_D=3^{r_D}/N_D$ and use Haar probability.

**(a) Fourier tail.** For fixed $\alpha>0$ with
$\mathbb E_\Pi R_D^\alpha<1$, for every integer $d\ge0$ and $A>0$,

$$
 \mathbb E\left(\sum_{\operatorname{ord}\chi>3^d}
                    |\widehat\mu(\chi)|^2\right)^\alpha
       \ll_A (1+d)^{-A}.
$$

**(b) Supremum test.** Suppose the word set at each $D$ is in
bijection with a product of two sets of distinct binary words
of the same length $t$ and count $r_D$, with respective sizes
$N_{1,D},N_{2,D}$. Require that the word corresponding to a pair
$(w_1,w_2)$ satisfy

$$
 C(w)=C(w_1)+C(w_2)+k_D,\qquad
 C(w)=\sum_{j=1}^{r_D}3^{j-1}2^{t-s_j(w)},
$$

where positions now refer to one word and $k_D$ depends only
on $D$. Suppose

$$
 \mathbb E_\Pi\ln(3^{r_D}/N_{u,D})<0
                 \qquad(u=1,2).
$$

Almost surely $\mu$ has a continuous density $f$. For every $v>0$,

$$
          \mathbb E\|f\|_\infty^v<\infty
             \quad\Longleftrightarrow\quad
          \mathbb E_\Pi R_D^v<1.
$$

The bounds are uniform on compact sets of strictly positive label
laws satisfying the respective strict tests, with the word sets,
decomposition, and exponents fixed.

## What it says

Take words of length twenty with a single one in each half.
With probability $49/50$ allow all such words and with probability
$1/50$ fix both ones at the start of their respective halves.
Keep one half random per factor and freeze the other at the first
position. The count in the first half fixes the multiplier of
the second, giving the required numerator equation.

The two log tests hold since $10^{49}>9^{50}$. At $v=1$ the full
mean ratio is $(49\cdot9/100+9)/50<1$. The corresponding mean
ratio for either factor is $(49\cdot9/10+9)/50>1$. Thus the
supremum has finite mean although the mean squared density norm
of either factor is infinite by
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|the square norm test of L15043]].

## What it does not give

The two log inequalities are assumptions. This gives no general
test for an arbitrary word set without such a splitting. Part (a)
uses a squared Fourier tail. It need not bound the sum of absolute
coefficients of one factor. Neither estimate decides the orbit
of a specified positive integer.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
and L15043 give the conditional square norm test. The path
argument below keeps track of the cost of a new frequency
and localizes the loss to intervals with few choices. For the
supremum test one can then use all choices on those intervals,
including the frozen positions of each separate factor.

**The search behind "new".** On 2026-12-26 the ledger and the
theory, research, and library Markdown were searched for L14301,
L15043, conditional offset, conditional supremum, Wiener norm,
and biased rows. No outside literature search was made.

## Standing

Author-recorded, tier 0. Astra working arguments supplied the
localized entropy estimate, extremal slope, and Fourier tail.
A second Astra reader examined these arguments. The Astra card
author read the working proofs, derived the path bound with both
a phase penalty and a charge for marked deficits, and derived
the supremum criterion and uniform estimates. The manuscript
results named below are inputs at their recorded standing.
No independence of the readings is assumed. No verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
bounds collisions in the stationary estimate and the maximum
mass on intervals with too few choices. The proof uses the
small-input, prediction, return, and real summand arguments of
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
with the label and numerator changes of
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
The last also gives the square integrable factors in (b).
The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three supplies the fixed-dimensional input
for the small-input estimate in both parts. The library has
checked the statement and imports the theorem.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/paths|localized entropy bound]]
and the [[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/_proof|proof of both tests]].
From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence/main.py
```

The [[theory/models_computation/tao_power_rate/L15477_moments_of_the_conditional_supremum/evidence/_index|finite checks]]
cover the two-factor example, the cut inequality, and the
reversed character calculation.

## Roadmap

The strict test includes the failure of finiteness at equality.
No additional case is needed under the stated log inequalities.
