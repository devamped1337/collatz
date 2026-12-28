---
name: theory/models_computation/L15205_two_sided_rotation_stability/evidence
desc: |
  Exact checks of clauses (i)-(iii) on every word of a box for eight
  base pairs and random positive weights, clause (iv) on all small
  positive words of (2,3), the letter bound and the finite steps of
  clause (v), its comparison with L2983 and L15011, and the 3x-1
  and 5x+1 controls. Clause (v) has no testable instance.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15205_two_sided_rotation_stability/evidence

[[theory/models_computation/L15205_two_sided_rotation_stability/_index|..]]

[[theory/models_computation/L15205_two_sided_rotation_stability/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15205_two_sided_rotation_stability/evidence/main.py
~~~

Allow about two minutes. With `--quick` the word box stops at
$K=3$, clause (iv) at $K=4$, the steps of (v) at $K=12$ and the
comparison with L15011 below $K=100$, and the run takes a few seconds.
The program uses Python integers and fractions and the repository
checker, and needs no external data.

Rotation values, weights and profiles are exact rationals. The only
irrational constant is $\ln\alpha$, which the program encloses
between two rationals by the atanh series with a certified tail;
every comparison with $\kappa_\pm$ or with the sharpness envelopes uses
the end of the enclosure, and a rational lower bound for
$\alpha^{1/k}$, that makes the check harder. The powers
$\alpha^{\pm|\delta|}$ are the exact rationals $\alpha^A/\beta^K$ and
their inverses. It checks:

* on every word of type $(K,A)$ with letters within 2 of $A/K$, for
  $K\le5$, $-K\le A\le3K$ and the base pairs $(2,3)$, $(3,2)$,
  $(2,1/3)$, $(2,5)$, $(11/10,5)$, $(5/4,3)$, $(3/2,7/3)$, $(7,50)$
  (132152 words, a count pinned per mode): the profiles are
  nonnegative and vanish at the cut, $\Theta^\pm$, $\sigma$ and the
  multiset of excesses agree at every cut, clauses (i) and (ii) hold
  for the geometric weights and for two seeded random positive weight
  vectors per type, every weight lies in $[\kappa_-,\kappa_+]$,
  $\kappa_-\Theta^\pm\le\rho^\pm\le\kappa_+\Theta^\pm$, and the two
  sharpness bounds of (iii) hold. The box includes negative and zero
  letters, both signs of $\delta$, and types with $g=1$ and $g>1$;
* that the upper halves of (i) and (ii) are not the identity at the
  cut: on many of these words the largest (smallest) rotation value
  is attained at no min-cut (max-cut);
* at $(K,A)=(306,485)$ and $(665,1054)$ for $(2,3)$:
  $K\min_j\pi^\pm_j<1.002\ln2$ and $K\max_j\pi^\pm_j>1.99\ln2$, so the
  window of (iii) is nearly attained;
* clause (iv) on every word with letters at least 1, $K\le6$ and
  $K\log_23<A\le2K+3$: running $T$ exactly from $V_0/D$ returns after
  $A$ steps, the odd elements met on the way are the $V_r/D$ in order
  with the word as halving counts, these repeat exactly when the word
  is a power of a shorter word, the least element is
  $\min_rV_r/D$, and both displayed bounds hold. On the same words
  the product of $3+1/x_r$ is exactly $2^A$, the identity behind the
  letter bound of (v); every word of support one with $A\le2K$ has
  deficit depth 1; and words of support one and depth 2 or more do
  occur, all with $A>2K$, so support one alone does not give depth 1;
* the steps of clause (v) for $2\le K\le24$ and $3^K<2^A\le2^{3K}$: on
  coprime types no rotation of the lower mechanical word has numerator
  divisible by $D$, and its two cuts at phases $(K-1)/K$ and
  $(K-2)/K$ differ by $3^{K-1-j_0}2^{U_{j_0}-1}$; on noncoprime types
  the word is a $g$-th power and $P$ is an integer above 1, prime to 6,
  dividing its numerator. The words of support one are built from
  $l$ as carries $d\,1_m$ of every depth $d$ that leaves the letters
  positive: each has path $L-d\,1_m$ with max-cut 0, depth $d\ge2$
  occurs only for $A>2K$, no rotation has numerator divisible by $D$,
  and on noncoprime types a carry of depth 1 changes the mechanical
  numerator by $3^{K-1-m}2^{L_m-1}$. Since these words are built from
  their profile, the path check confirms the construction rather than
  testing the proof; the test of the depth step is the one on all
  positive words above;
* the positive integer cycles of $3x-1$ and $5x+1$ through odd starts
  below 200: their points are $dV_r/D$, they satisfy (ii), (iii) and
  the bound of (iv) with $\beta=m$, and $\{5,7\}$ of $3x-1$ has
  $\sigma=0$ and $\{1,3\}$ of $5x+1$ has $\sigma=1$;
* the card's comparison with L2983, for the word whose only deficit is
  one unit at the position $m$ with $mA\equiv1\pmod K$. The letters are
  positive, the bound of L2983 with $K$ bins at the max-cut exceeds the
  rotation value there, and it lies below the first bound of (iv) at
  $(5,8)$, $(41,65)$ and $(306,485)$ and above $N_L/D$ at $(8,13)$. The
  roots $2^{1/K}$ are enclosed between rationals, and the leading digits
  the card quotes are checked at both ends of the enclosure;
* the card's comparison of (v) with L15011 (a), on every type with
  $2\le K<400$ and $K\log_23<A<2K$ (32920 types): the bound of (v) is
  below the largest odd integer at most $N_L/D$ at exactly 150 of them,
  79 of these are among the 100 types with $\delta<1/4$, every type
  with $\delta<0.147$ is one of them, the absolute gap of (v) is below
  $0.81$ at every type with $\delta\ge1/4$, $D$ never divides $N_L$,
  and the values quoted at $(5,8)$, $(8,13)$, $(10,16)$, $(41,65)$
  and $(306,485)$ hold at both ends of the enclosure of $\ln2$. This
  compares two bounds; it tests neither;
* the witness at $(8,13)$ that the card quotes: the gap word
  $(2,2,1,2,1,2,1,2)$ has
  $N_U=26815$, largest rotation value $29407$, excess profile a single
  unit, and $\rho^+=2592/26815$ equal to the middle sum of (i).

Tightening either constant of (iii) (dropping the factor $\alpha$ from
$\kappa_+$, or the factor $\alpha^{-|\delta|}$ from $\kappa_-$) makes
the weight and window checks fail.

Not checked: the clauses for irrational bases, for words outside the
box, and for $K$ beyond the stated ranges; these rest on the proof.
Clause (v) concerns integer cycles that are not known to exist, so no
instance of it is tested: the program checks the steps of its proof,
and on coprime types of support one it reproduces finite cases of
L1064 rather than testing L1064's proof.
