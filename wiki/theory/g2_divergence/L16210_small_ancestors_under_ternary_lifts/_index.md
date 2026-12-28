---
name: theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts
desc: |
  All odd arrivals from below a multiple of a target can
  be prescribed on progressions. The exceptional densities
  are summable in the number of fixed ternary digits.
tags: []
sources: []
id: L16210
statement: |
  Let S(y) be the odd part of 3y+1 on positive odd y, z positive
  odd, C>0, d positive even and prime to three. Each arrival
  S^j y=z has a word w of successive binary valuations and
  b(w)=2^(sum w)/3^j. For K>=1 put Z=z+d 3^K n. The list of words
  of all arrivals from 0<x<=C Z, x odd, has a limiting law in
  total variation for n uniform on [1,N], N -> infinity. Except
  on a set of n of natural density e_K, these (x,w) are precisely
  (y+b(w)(Z-z),w) for arrivals at z with b(w)<=C, preserving
  residue modulo six. This fixed list is finite. For K larger
  than all its lengths e_K<=C^2 sum_(S^K y=z) b(w)^(-2).
  Sum_K e_K^s is finite for every s>1/2. The results hold also
  if starts on both lists are restricted to units modulo six.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof|_proof]]: After K odd inversions, each further division by three
costs a ternary digit. Stop at the first affordable slope.
The shortcut image controls arbitrarily late arrivals.

[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence/_index|evidence/]]: Test all words of up to five letters with exponents
one to four at sixteen odd targets. Include periodic
arrivals on the boundary.

***

**A slope test at a single target gives a finite list of paths.
Fixing enough ternary digits makes this the entire list on
almost all of a progression.**

## Statement

Let $S$ send a positive odd integer $y$ to the odd part of
$3y+1$. An arrival $S^j y=z$ has a word $w$ of $j$ exponents
$g_i=\nu_2(3S^iy+1)$, $0\le i<j$. Set
$$
 E(w)=\sum_i g_i,\qquad b(w)=2^{E(w)}/3^j.
$$
Allow the empty word. Fix a positive odd $z$, a real $C>0$,
and an even positive $d$ coprime to three. Write
$$
 \mathcal F=\{(y,w):S^j y=z,\ b(w)\le C\},\qquad
 Z=z+d3^K n,\quad n,K\ge1.
$$
Then $\mathcal F$ is finite. For fixed $K$, the set of words
of all arrivals at $Z$ from odd starts $x\le CZ$ has a limiting
law in total variation as $n$ ranges uniformly from $1$ to $N$
and $N\to\infty$. The random object records the words, including
all repeated visits, without the numerical values of the starts.
It may also record their residues modulo six.

The exception to the following identity, including the residue
condition, has a natural density $e_K$ in $n$:
$$
 \{(x,w): S^{|w|} x=Z,\ x\le CZ\}
 =\{(y+b(w)(Z-z),w):(y,w)\in\mathcal F\},
 \qquad x\equiv y\pmod6
$$
for corresponding words. All starts are positive odd integers.
If every word in $\mathcal F$ has length less than $K$ then
$$
 e_K\le C^2 W_K,\qquad
 W_K=\sum_{S^K y=z}b(w)^{-2}.
$$
In particular $\sum_{K\ge1} e_K^s<\infty$ for every $s>1/2$.
One may restrict both lists to starts prime to three, with the
same bound using the **unrestricted** $W_K$. The density
statements apply jointly to finitely many such progressions
with the same parameter $n$.

## What it says

At equality the word remains present. At $z=1$ the repeated
visits of $1$ have slopes $(4/3)^j$. Thus the number of
prescribed returns from that start is finite even though the
list of all visits to $1$ is infinite.
[[theory/g2_divergence/L16211_meetings_on_specified_rises/_index|L16211]]
uses four targets together.

## What it does not give

The density limit in $n$ comes first. This gives neither
success for every fixed $n$ at all large $K$ nor a uniform
rate for a growing $K$ in a finite sample. It places no time
limit on competitors and needs no conjecture on cycles.

## What was on file and what is new

The [[theory/models_computation/L15007_three_adic_anchor_transfer/_index|affine transfer]]
and the [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|inverse square estimate]]
apply to fixed ternary digits and to smaller visitors.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_proof|L14217]]
specifies the visitors of a special path, and
[[theory/g2_divergence/L14433_first_contact_after_repeated_110/_proof|L14433]]
stops inverse paths at a prescribed slope. Here the same
arguments determine all words at any odd target with a fixed
proportional bound. The application was suggested by
Muralidhara Subbarao's
[[../library/subbarao_2026_collatz_companion/section_22_4|fourth-rise question]].
The comparison is within this collection.

## Standing

Proved, tier 0. The proof derives the finite list, the counting
estimate, and the limiting law. A separate mathematical reader
(GPT-6) checked the transfer, including repeated visits and the
distinction between integrality and preservation of units.
No formal verification is claimed.

**Dependency roles.** The proof is self-contained. The related
results above supply context only.

## How to verify

Check the last visit before the final block, the integrality
condition after the $K$th odd inversion, and the order of limits.
The [[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/evidence/_index|examples]]
test equality and the loss of one ternary digit.

## Roadmap

Apply the result at all the required targets with fixed $K$
first. Summability allows one to choose a progression where all
the conclusions hold at once on a set of positive density.
