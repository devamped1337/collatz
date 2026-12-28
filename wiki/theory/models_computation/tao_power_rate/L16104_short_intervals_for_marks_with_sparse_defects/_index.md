---
name: theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects
desc: |
  A rotation exponent determines the sharp power of the logarithm
  for uniform means of labels changing at few sites. One indicator
  witnesses failure. The obstruction concerns sparse changes,
  leaving the finite-change threshold open.
tags: []
sources: []
id: L16104
statement: |
  On positive integers let T(2n)=n,T(2n+1)=3n+2, log binary,
  theta=log 3, t=limsup(-log ||q theta||)/log q over positive
  integers q tending to infinity with ||.|| distance to integers.
  Suppose t finite. Fix C>0, 0<e<=0.105. For |g|<=1 with
  #{n<=N:g(n)!=g(Tn)}<=C N^(1-e) for all N>=1, let d(g) be the
  natural mean. Put h=log X with integer X tending to infinity.
  Take the supremum of |mean_I g-d(g)| over these g and integer
  intervals I in [X,2X] of size >=X/K(h), K>=1. Use L13806,
  L13897 and the strict offset row estimate (R) in the proof.
  Put b=1/(2 max(1-e,t(1-e)-e)). For K=h^beta, 0<beta<b,
  the supremum is O_A((ln h)^(-A)) for all A>0, also with C
  enlarged by h^c for some fixed c>0 depending on beta,e,t.
  At beta=b it tends to zero if t>1/(1-e) and
  liminf q^t ||q theta|| is infinite. For t<1/(1-e), arbitrary
  K with K^(1-e)=o(sqrt h) gives convergence to zero.
  For 0<e<=0.093689 these power and arbitrary-K criteria are
  necessary as well, including failure at beta=b for t=1/(1-e).
  More generally K^(1-e)=o(sqrt h) is always necessary in this
  latter range. Each failure has a single indicator as witness
  with arbitrarily small natural density and local means bounded
  below away from it along a subsequence. Necessity uses L14147
  and, only for e>=1-H_2(1/theta), L15072 with its finite-place
  rational Subspace Theorem and vector inputs. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13806, L13897, L14147, L15072]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/_proof|_proof]]: Compare successive smoothing scales by keeping the near
resonances in a single quadratic estimate. For the converse
collect strict arrivals whose target phases fit in one interval.

[[theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/evidence/_index|evidence/]]: Check the exponents by rational bounds, compare pair classes
with direct matches, and enumerate strict and failed arrivals.

***

**The width needed for uniform local means depends on both
the defect count and the arithmetic of $\log_2 3$.**

## Statement

Let $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers, and
write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$.
With $\|\cdot\|$ denoting distance to the nearest integer,
assume
$$
 t=\limsup_{q\to\infty}\frac{-\log\|q\theta\|}{\log q}<\infty
$$
for integer $q$. Fix $C>0$ and $0<\epsilon\le0.105$. Consider
complex marks $|g|\le1$ changing under $T$ at most
$C N^{1-\epsilon}$ times through every $N\ge1$. Write $d(g)$
for the natural mean. For integer $X\to\infty$, $h=\log X$,
$K=K(h)\ge1$, put
$$
 E(h,K)=\sup_{g,I}
 \left|\frac1{|I|}\sum_{n\in I}g(n)-d(g)\right|,
 \quad
 b=\frac1{2\max(1-\epsilon,t(1-\epsilon)-\epsilon)}.
$$
Here $I$ runs over intervals of consecutive integers in
$[X,2X]$ with $|I|\ge X/K$. Use L13806, L13897 and the
strict offset estimate (R) in the [proof](_proof.md).

- For $K=h^\beta$, $0<\beta<b$, one has
  $E(h,K)\ll_A(\ln h)^{-A}$ for every $A>0$. Even enlarging
  $C$ by a factor $h^c$ for some sufficiently small fixed
  $c=c(\beta,\epsilon,t)>0$ preserves this rate.
- At $\beta=b$ one has $E(h,K)\to0$ if $t>1/(1-\epsilon)$
  and $\liminf q^t\|q\theta\|=\infty$.
- If $t<1/(1-\epsilon)$ then $E(h,K)\to0$ for arbitrary $K$
  with $K^{1-\epsilon}=o(\sqrt h)$.

For $0<\epsilon\le0.093689$ the following converses hold.
Use also L14147, and for $\epsilon\ge1-H_2(1/\theta)$
use L15072 with its finite-place rational Subspace Theorem
and vector premises. Here $H_2$ is binary entropy.

- For any $t$ as above, $K^{1-\epsilon}=o(\sqrt h)$ is
  necessary for convergence to zero.
- For $K=h^\beta$, $\beta>0$, convergence to zero holds
  exactly below $b$ and in the stated convergent equality
  case. In particular equality fails at $t=1/(1-\epsilon)$.

Every stated failure allows **one** indicator with arbitrarily
small natural density, satisfying the prescribed defect bound
and having local means bounded away from that density along
a subsequence.

## What it says

In particular, under the arithmetic hypothesis $t=1$, or
irrationality exponent two, the exact criterion through
$\epsilon=0.093689$ is $K^{1-\epsilon}=o(\sqrt h)$. Testing
events gives the upper bounds in total variation also for
countable labels with the same bound on changes.

## What it does not give

The proof does not estimate $t$ sharply. The lower construction
uses infinitely many possible defects. It leaves open how
short the intervals can be for a fixed finite defect set.

## What was on file and what is new

The ledger and related density, strict arrival, and short
interval claims were compared. L13806 treats convergence
through a cutoff, and L14159 treats first entrance laws.
L15460 gives decay for first-visit marks. Here the same
defect budget controls every interval of prescribed length
inside an octave, with a matching obstruction for a single
mark in the specified range. There is no outside priority
assertion.

## Standing

The statement and method come from working notes on renewal
and sparse changes. The card author (GPT-6) derived the proof
below with a common comparison of consecutive smoothing scales
and a terminal estimate by frequency separation alone. The
listed inputs were read as premises. A separate GPT-6 reader
examined the smaller-exponent argument in the working notes
independently of their writer and this card. That reading
does not cover this proof or the enlarged range.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives existence of the limiting label laws.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes a fixed residue test after a short delay.
The strict row and offset measure in (R) are used to
bound visits to an individual defect.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
supplies the lower examples. For the extended range only,
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
bounds the number of images with counts on a translated
interval, using L14098's three vector inequalities and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through that claim. The library checks the statement and
imports its proof.

## How to verify

Check the scale of the Fourier sum on both sides of $K$,
the short offset interval common to all arrival times, and
the counting of pairs after retaining both frequencies.
For necessity check the number of distinct targets and the
cost of a failed first inequality. The
[finite checks](evidence/_index.md) exercise these identities
and margins.

## Roadmap

The case of general $K$ for larger $t$ and the sharp range
for finite defects are separate questions.
