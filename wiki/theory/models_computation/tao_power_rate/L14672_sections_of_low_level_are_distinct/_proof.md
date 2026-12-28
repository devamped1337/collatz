---
name: theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_proof
desc: |
  Substituting 3n+r or 2n+r into a section gives another
  section. From an equality of two sections for large n,
  substitution and residue classes lead in finitely many steps
  to f(3n+1)=f(3n+2) for large n, and L5050 concludes.
tags: []
sources: []
created: 2026-12-24T10:42:38Z
updated: 2026-12-24T10:42:38Z
---

# theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_index|L14672]].
The proof uses
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]]
once, at the end, and a finite computation in Section 3.

## 1. Labels and substitutions

A *label* is a pair $x=(a,I)$ of integers with $a\ge0$ and
$0\le I<3^a$. Its level is $a$. The *section* of $f$ with this
label is
$$
 S_x(n)=f(3^an+I)\qquad(n\ge1).
$$
Consider the five maps $t_r(n)=3n+r$ for $r=0,1,2$ and
$b_r(n)=2n+r$ for $r=0,1$. Let them act on labels from the right
as follows. For $x=(a,I)$ put
$$
 xt_r=(a+1,\ I+3^ar),
$$
and, with $J=I+3^ar$,
$$
 xb_r=\begin{cases}
 (a,\ J/2) & J \text{ even},\\
 (a+1,\ (3J+1)/2) & J \text{ odd}.
 \end{cases}
$$

**Lemma 1.** For every label $x$ and each of the five maps $g$,
$xg$ is a label and $S_x(g(n))=S_{xg}(n)$ for every $n\ge1$.

*Proof.* For $g=t_r$, $3^a(3n+r)+I=3^{a+1}n+I+3^ar$, and
$I+3^ar<3^{a+1}$. For $g=b_r$,
$3^a(2n+r)+I=2\cdot3^an+J$ with $0\le J\le2\cdot3^a-1$. If $J$ is
even, this is $2(3^an+J/2)$. The map $T$ sends it to $3^an+J/2$,
and $0\le J/2<3^a$. If $J$ is odd, it is $2m+1$ with
$m=3^an+(J-1)/2$. The map $T$ sends it to
$3m+2=3^{a+1}n+(3J+1)/2$, and
$(3J+1)/2\le(6\cdot3^a-2)/2<3^{a+1}$. The function $f$ has the
same value before and after the step. $\square$

## 2. Three rules

For labels $x,y$ write $x\sim y$ if there is an $N\ge1$ with
$S_x(n)=S_y(n)$ for all $n\ge N$. This depends on $f$.

* **(i)** $\sim$ is an equivalence relation.
* **(ii)** If $x\sim y$, then $xg\sim yg$ for each of the five
  maps $g$.
* **(iii)** If $xt_r\sim yt_r$ for $r=0,1,2$, or if
  $xb_r\sim yb_r$ for $r=0,1$, then $x\sim y$.

*Proof.* For (i) take the larger of two thresholds. For (ii) let
$S_x=S_y$ from $N$ on. Each $g$ satisfies $g(n)\ge n$, so
$S_{xg}(n)=S_x(g(n))=S_y(g(n))=S_{yg}(n)$ for $n\ge N$. For (iii)
let $m=3$ or $m=2$ be the number of maps, and let $N\ge1$ be the
largest of the $m$ thresholds. Any $n\ge mN+m$ has the form
$mq+r$ with $0\le r<m$ and $q\ge N$. Lemma 1 at $q$ gives
$S_x(n)=S_{xg}(q)=S_{yg}(q)=S_y(n)$, where $g$ is the map of
modulus $m$ and residue $r$. $\square$

A *derivation* of $x'\sim y'$ from $x\sim y$ is a finite list of
relations. It starts with $x\sim y$. Each later entry follows from
earlier entries by one of the rules, and the last one is
$x'\sim y'$. By the rules, if such a list exists and $x\sim y$
holds for $f$, then $x'\sim y'$ holds for $f$. The list does not
depend on $f$.

**An example.** Let $f(n)=f(3n+1)$ for all large $n$, that is
$(0,0)\sim(1,1)$. The following list is a derivation of
$(1,1)\sim(1,2)$.

| Step | Relation | Reason |
| ---: | --- | --- |
| 1 | $(0,0)\sim(1,1)$ | hypothesis |
| 2 | $(1,2)\sim(2,7)$ | step 1 with $3n+2$ |
| 3 | $(0,0)\sim(2,2)$ | step 1 with $2n$ |
| 4 | $(0,0)\sim(2,1)$ | step 3 with $2n$ |
| 5 | $(1,2)\sim(2,5)$ | step 4 with $2n+1$ |
| 6 | $(2,8)\sim(2,7)$ | step 5 with $2n+1$ |
| 7 | $(0,0)\sim(1,2)$ | both residues modulo 2: step 1; steps 2 and 6 |
| 8 | $(1,1)\sim(1,2)$ | steps 1 and 7 |

For step 7 note that $(0,0)b_0=(0,0)$, $(1,2)b_0=(1,1)$,
$(0,0)b_1=(1,2)$ and $(1,2)b_1=(2,8)$. The even residue asks for
$(0,0)\sim(1,1)$ and the odd one for $(1,2)\sim(2,8)$.

## 3. The 780 pairs

There are 40 labels of level at most three, hence
$\binom{40}2=780$ unordered pairs of different labels. One of them
is $(1,1),(1,2)$.

**Lemma 2.** The 780 pairs can be listed as $p_0,p_1,\ldots,p_{779}$
with $p_0=\{(1,1),(1,2)\}$ so that for each $i\ge1$ the relation
$p_i$ has a derivation ending in some $p_k$ with $k<i$.

*Proof.* The
[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/evidence/_index|evidence program]]
finds the list and the derivations. For a pair $p$ it closes the
relation $p$ under rules (i) to (iii) on the labels of level at
most $A$, for $A=4,6,7,8,9$ in turn, until the closure contains a
pair that is already listed. It then writes the derivation out
and checks each step with a separate routine. That routine
accepts a step only as the hypothesis, as an earlier relation
after one of the five substitutions, or by rule (iii) when for
each residue the two labels are joined by a chain of earlier
relations. All arithmetic is on integers. The 779 derivations have
86,091 steps together and at most 3,433 steps each. $\square$

By induction on $i$, every pair $p_i$ has a derivation of
$(1,1)\sim(1,2)$, so $p_i$ for $f$ gives
$f(3n+1)=f(3n+2)$ for all large $n$.

## 4. Conclusion

Let $f(3^jn+s)=f(3^{j'}n+s')$ for all large $n$, with different
labels $(j,s),(j',s')$ of level at most three. By Section 3 there
is an $N$ with $f(3n+1)=f(3n+2)$ for all $n\ge N$. The identities
$f(2n)=f(n)$ and $f(2n+1)=f(3n+2)$ for $n\ge1$, and
$f(1)=f(T1)=f(2)$ for the second one at $n=0$, are the invariance
of $f$. These are the hypotheses of L5050, so $f$ is constant.

If $f$ is not constant, no two of the 40 sections agree for all
large $n$. So any two of them differ at infinitely many $n$, and
in particular they are different functions. $\square$
