---
name: theory/models_computation/tao_power_rate/L14621_three_sites_under_the_subspace_theorem_alone
desc: |
  The two analytic hypotheses of L14121 hold for every centered
  component indicator. Its three-site separation, class record
  and third moment therefore rest on the finite-place Subspace
  Theorem alone.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Theor. Nombres Bordeaux 17 (2005), no. 3, 737-748, Subspace Theorem, p. 741"
id: L14621
statement: |
  Assume the finite-place rational Subspace Theorem. For
  T(2n)=n, T(2n+1)=3n+2 on positive integers let C(x) be the
  meeting component and mu its natural density law. For each
  fixed component D the function f=1_{C=D}-mu(D) on positive
  integers, zero elsewhere, satisfies normal smoothing (S) and
  the integer cube estimate (U) of L14121. Hence the conclusions
  of L14121 hold with no further hypothesis. For x uniform on
  the integers of XI, I a fixed compact positive interval of
  positive length, uniformly in integers h,k with aX<=|h|<=AX,
  aX<=|k|<=AX and all three scaled ranges in a fixed compact
  positive interval, 0<a<A fixed, C(x) separates in total
  variation up to o(1) from the joint law of C(x+h),C(x+k),
  and the three labels are asymptotically independent with law
  mu when |h-k|>=aX. For every modulus the record of three draws
  with replacement from the class of x in XI has o(1) total
  variation error against independent mu labels per site,
  uniformly in the modulus. For a union of components of density
  p the third moment of its class fraction centered at p is
  p(1-p)(1-2p) E[1/M^2]+o(1), M the class size.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14121, L14164]
created: 2026-12-24T10:59:04Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L14621_three_sites_under_the_subspace_theorem_alone

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14621_three_sites_under_the_subspace_theorem_alone/_proof|_proof]]: The cube sum in (U) is the number of cubes times the cube
average of L14164. Estimate (S) is the normal averaging of
rows in the manuscript at mean zero, after the floor at
nonpositive arguments is accounted for.

***

**The three-site results of L14121 need only the finite-place Subspace
Theorem: its normal smoothing and cube hypotheses hold for every centered
component indicator.**

## Statement

Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. Two starts have the
same label $C$ when their forward paths meet, allowing different times.
Let $\mu$ be the natural density law of these labels. For each fixed
label $D$ put
$$
 f_D(n)=\mathbf 1_{\{C(n)=D\}}-\mu(D)\quad(n\ge1),\qquad
 f_D(n)=0\quad(n\le0).
$$

1. **(S) holds.** With $\theta=\log_23$, $\gamma=1-\theta/2$ and $Z$
   centered normal of variance $1/(4\gamma)$, on every fixed compact
   interval $J\subset(0,\infty)$ and for real $M=M(w,\delta)$ with
   $M/w\to\delta$ at each fixed $\delta>0$,
   $$
    \lim_{\delta\downarrow0}\limsup_{w\to\infty}
    \left\|\mathbb E_Z f_D(\lfloor 2^M3^{\lfloor Z\sqrt w\rfloor}z\rfloor)
                     \right\|_{L^2(J,dz)}=0 .
   $$
2. **(U) holds.** For $D_L=f_D\mathbf 1_{[1,L]}$ on the integers,
   $$
    \sum_{n\in\mathbb Z,\ h\in\mathbb Z^3}
           \prod_{\omega\in\{0,1\}^3}D_L(n+\omega\cdot h)=o(L^4)
    \qquad(L\to\infty).
   $$
3. **The conclusions of L14121 hold.** Fix $0<a<A$ and a nondegenerate
   compact interval $I\subset(0,\infty)$, and sample $x$ uniformly on
   $S=XI\cap\mathbb Z$. Uniformly in integers $h,k$ with
   $aX\le|h|\le AX$ and $aX\le|k|\le AX$, keeping $I,I+h/X,I+k/X$ in a
   fixed compact positive interval,
   $$
    d_{\rm TV}\bigl(\mathcal L(C(x),C(x+h),C(x+k)),\
           \mu\otimes\mathcal L(C(x+h),C(x+k))\bigr)=o(1),
   $$
   and $\mu^{\otimes3}$ may replace the comparison law when
   $|h-k|\ge aX$. For every integer $Q\ge1$ let $M$ count the members of
   $S$ congruent to $x$ modulo $Q$, and draw three sites independently
   and uniformly from that class. The record of $M$, the three labels,
   the coincidences among the draws and, for $M\le3$, the whole label
   list in increasing site order has error $o(1)$ in total variation
   against $M$ slots filled with independent labels of law $\mu$ and
   three indices drawn with replacement, uniformly in $Q$. For a union
   of components of density $p$ with class fraction $\eta$,
   $$
    \mathbb E(\eta-p)^3=p(1-p)(1-2p)\,\mathbb E M^{-2}+o(1).
   $$

[map: shortcut T]

## What it says

The finite-place Subspace Theorem is the only assumption left in
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]].
Estimate (U) is the order-three case of
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
multiplied by the number of cubes, which is at most $L^4$. Estimate (S)
is the normal averaging of rows proved in the manuscript in the
repository, read with mean zero and variance $1/(4\gamma)$. Both
arguments use only that $\mathbf 1_{\{C=D\}}$ is a mark with natural
mean $\mu(D)$, so (S) holds for every fixed mark centered at its mean
and (U) for every fixed mark of mean zero.

## What it does not give

It proves no new estimate for three sites: every conclusion in 3 is
the conclusion of L14121. It gives nothing without the Subspace Theorem,
which the restart in §2 of the L14121 proof uses, and it has no
effective threshold. Estimate (S) comes from a proposition of the
manuscript that has no claim card, so a reader must check that
proposition as well as the cards. The varying-function cube bound (V)
that L14122 and L14442 also assume is not supplied here, and neither
is the prescribed residue class that L14121 excludes.

## What was on file and what is new

L14121 proves 3 from (S), (U), the Subspace Theorem and filed inputs,
and states both estimates as hypotheses. L14164 proves cube
averages of every centered mark at every fixed order and notes that
L14121 assumes the order-three estimate (U).
[[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|L14165]]
proves the product law for completed labels under the Subspace Theorem
alone, at ordered shifts $h\ge aX$, $k-h\ge aX$, $k\le BX$. Its proof
quotes the normal averaging of rows in the form of (S), and the proof of
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
uses the same proposition at nonzero means. The corollary
`triple_residue` in `paper/parts/p02_two_starts/three_translates.tex`
derives from the theorem that L14165 files, for $x$ uniform on
$[X,2X)$ and every mark, the third moment
$\kappa_3\,\mathbb E m^{-2}+o(1)$ of the centered class mean uniformly
in $Q\ge1$, with $\kappa_3=p(1-p)(1-2p)$ for an indicator of density
$p$. For $Q\ge L/3$ it also gives the joint law of the class size and
the full label list. It has no claim card.

New here is the check that (S) and (U) of L14121 are these two results,
and the resulting standing of L14121's conclusions. The product law at
$|h-k|\ge aX$ is that of L14165 for shifts of either sign: list the three
sites in increasing order and translate $I$. Beyond L14165 and the
corollary the conclusions cover a gap $h-k$ that is small or zero, where
only one row separates, and the record of three draws with replacement
uniformly in every modulus, on a general compact interval $I$. The third
moment on $[X,2X)$ is proved in the manuscript.

**The search behind "new".** The search on 2026-12-24 covered the
ledger, the research and theory pages, the library's cards and the
paper, for normal smoothing, integer cubes, `tracks_normal_averages`
and `triple_residue`. Normal smoothing appears only on L14121 and the
two cards that assume it, L14122 and L14442; the other terms lead to
L14164, L14165, L14138 and the paper sections compared above. No search
of the literature outside the repository was made.

## Standing

Author-recorded at tier 0. No independent verification record is filed.
Every session named here is a session of Claude Opus (versions 5.5 and
5.6). The join comes from a working text written by one session. A
second reader, a separate session in a fresh context charged to refute
that text, checked it. No third reader is recorded. The card's author, a
separate session that took no part in the working text or its check,
derived both reductions for the card. A further session in a fresh
context rederived each step of the proof before the card was filed. That
reading is not a review under the verification rules and confers no
tier. Every reader is a language model in its own context, and none is a
human reader. The author and the readers are of one model family, in
separate contexts.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]]
(tier 0) supplies 3 under (S), (U) and the Subspace Theorem.
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]]
(tier 0) supplies the cube average at order three behind (U).
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(b)]]
(tier 0) supplies the natural density of the invariant set
$\{C=D\}$, so $f_D$ has mean zero. The proposition
`tracks_normal_averages` in `paper/parts/p02_two_starts/several_tracks.tex`
supplies (S). It is proved in the manuscript and has no claim card or
verification record. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters through L14121. The library records its statement and imports
the theorem without verifying its proof.

## How to verify

Read the [proof](_proof.md). Check the change of notation between the
proposition and (S), including the floor at nonpositive arguments and
the passage from integer to real $w$. Check that the cube sum in (U)
runs exactly over the tuples that L14164 samples.

## Roadmap

For shifts of arbitrary spacing,
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]]
identifies the joint law up to a vanishing additive error in total
variation. Sample the partition by eventual agreement of sites and
counts, then sample a component independently for each block.
This also covers close pairs. A prescribed residue class is not
treated here. An independent
check of the proposition behind (S), or a claim card for it, would
remove the one input outside the ledger.
