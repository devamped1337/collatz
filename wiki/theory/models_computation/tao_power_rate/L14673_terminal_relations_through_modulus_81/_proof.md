---
name: theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_proof
desc: |
  A stored certificate derives f(3n+1)=f(3n+2) from each of 121
  relations. Two different labels with equal images under one
  binary letter have the form (b+1,3K+1) and (b,K), and a
  coalescing binary word leads every pair of labels to such a
  pair.
tags: []
sources: []
created: 2026-12-24T10:46:02Z
updated: 2026-12-24T10:46:02Z
---

# theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/_index|L14673]].
Labels, sections $S_x$, the maps $t_r(n)=3n+r$ and $b_r(n)=2n+r$,
their action on labels, the relation $x\sim y$ and the rules (i) to
(iii) are those of Sections 1 and 2 of the proof of
[[theory/models_computation/tao_power_rate/L14672_sections_of_low_level_are_distinct/_proof|L14672]].
In short, $x\sim y$ means that $S_x(n)=S_y(n)$ for all large $n$.
It is an equivalence relation. It implies $xg\sim yg$ for each of
the five maps $g$. It follows from $xg\sim yg$ for all $g$ of
modulus 3, or for all $g$ of modulus 2.

## 1. Terminal relations as relations of labels

Let $b\ge0$ and $0\le K<3^b$. Then $(b,K)$ and $(b+1,3K+1)$ are
labels, since $3K+1<3^{b+1}$. If $w=3^bn+K$, then
$3w+1=3^{b+1}n+3K+1$. So
$$
 (b,K)\sim(b+1,3K+1)
 \iff f(3w+1)=f(w)\ \text{for all large } w\equiv K\pmod{3^b}. \tag{1}
$$

## 2. Clause (a)

The
[[theory/models_computation/tao_power_rate/L14673_terminal_relations_through_modulus_81/evidence/_index|evidence folder]]
holds a list of the 121 pairs $(b,K)$ with $0\le b\le4$ and
$0\le K<3^b$, and one derivation for each. The derivation for
$(b,K)$ starts from the relation (1). It ends with
$(1,1)\sim(1,2)$ or with the relation (1) of a pair that comes
earlier in the list.

The program replays each derivation. It keeps the relations
obtained so far as a partition of labels, which accounts for rule
(i). A new relation enters in one of two ways. Either it is
$xg\sim yg$ for a relation $x\sim y$ that has entered before,
which is rule (ii). Or it is a relation $x\sim y$ for which the
program first finds that $xg$ and $yg$ lie in one class for every
$g$ of modulus $m$, with $m=2$ or $m=3$, which is rule (iii). At
the end the program checks that the two labels of the final
relation lie in one class. All 121 derivations pass. Together they
have 1,492,056 relations, and 46,705 of these enter by rule (iii).

By induction along the list, the relation (1) for any of the 121
pairs implies $(1,1)\sim(1,2)$, that is $f(3n+1)=f(3n+2)$ for all
large $n$. Since $f(2n)=f(n)$ for $n\ge1$ and $f(2n+1)=f(3n+2)$
for $n\ge0$,
[[theory/models_computation/L5050_eventual_unit_section_rigidity/_index|L5050]]
shows that $f$ is constant. This proves (a).

**Remark.** Constancy for the 81 relations with $b=4$ implies it for
the other 40, since each terminal relation $(b,K)$ implies three
with $b+1$ in place of $b$. Indeed, substituting $n\mapsto3n+r$ in
(1) gives $(b+1,K+3^br)\sim(b+2,3(K+3^br)+1)$, which is the terminal
relation $(b+1,K+3^br)$.

## 3. One binary letter

**Lemma.** Let $x\ne y$ be labels with $xb_r=yb_r$ for some
$r\in\{0,1\}$. Then, up to the order of $x$ and $y$,
$x=(b+1,3K+1)$ and $y=(b,K)$ for some $b\ge0$ and $0\le K<3^b$.

*Proof.* Let $x=(p,I)$, $y=(q,K)$, $J=I+3^pr$ and $J'=K+3^qr$.

If $J$ and $J'$ are both even, then $xb_r=(p,J/2)$ and
$yb_r=(q,J'/2)$. Equality gives $p=q$ and $J=J'$, so $I=K$ and
$x=y$. If both are odd, then $xb_r=(p+1,(3J+1)/2)$ and
$yb_r=(q+1,(3J'+1)/2)$, and equality again gives $x=y$. So one of
them is even and the other is odd. Let $J$ be even and $J'$ odd,
exchanging the labels otherwise. Then
$(p,J/2)=(q+1,(3J'+1)/2)$. So $p=q+1$ and $J=3J'+1$, that is
$I+3^{q+1}r=3K+3^{q+1}r+1$. Hence $I=3K+1$, and the claim holds
with $b=q$. $\square$

## 4. Clause (b)

**Words.** Let $x=(a,I)$ be a label and
$\alpha(u)=3^au+I$. Let $r_0,\ldots,r_{m-1}\in\{0,1\}$ and
$u=\sum_{i<m}r_i2^i$. With $J_m$ the number of odd inputs among
the first $m$ steps,
$$
 x\,b_{r_0}b_{r_1}\cdots b_{r_{m-1}}
   =\bigl(a+J_m(\alpha(u)),\ T^m\alpha(u)\bigr).                \tag{2}
$$
The maps $T$ and $J_m$ are used on all integers here, by the same
formulas. For the proof use induction on $m$. The case $m=0$ is
clear, since then $u=0$ and $\alpha(0)=I$. For $m\ge1$ put
$u=2u'+r_0$ and $xb_{r_0}=(a_1,I_1)$. The computation in Lemma 1
of the proof of L14672 holds for every integer $n\ge0$. It gives
$T\alpha(2n+r_0)=3^{a_1}n+I_1$, and $a_1-a$ is 1 or 0 according to
whether $\alpha(2n+r_0)$ is odd or even. Take $n=u'$ and apply the
case $m-1$ to the label $(a_1,I_1)$ and the start $u'$.

**A coalescing word.** Let $x=(a,I)$ and $y=(a',I')$ be different
labels, with maps $\alpha$ and $\beta$. By
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (c)]]
the probability of $\sigma_{\alpha,\beta}>m$, for $u$ uniform
modulo $2^m$, tends to zero as $m$ grows. So for some $m$ there is
an integer $0\le u<2^m$ and a date $j\le m$ with
$T^j\alpha(u)=T^j\beta(u)$ and
$a+J_j(\alpha(u))=a'+J_j(\beta(u))$. Both equalities persist at
later dates, because equal sites have equal parity and equal
images. So they hold at date $m$. By (2) the word of the binary
digits of $u$, of length $m$, carries $x$ and $y$ to the same
label.

**The last letter.** Among all binary words that carry $x$ and $y$
to one label take a shortest one, $wb_r$. It is not empty, since
$x\ne y$. Its proper prefix $w$ gives $xw\ne yw$, and
$xwb_r=ywb_r$. By the lemma the labels $xw,yw$ are $(b+1,3K+1)$ and
$(b,K)$ in some order.

Now let $S_x(n)=S_y(n)$ for all large $n$, that is $x\sim y$. By
rule (ii), applied to each letter of $w$, $xw\sim yw$. By (1) this
is $f(3w'+1)=f(w')$ for all large $w'\equiv K\pmod{3^b}$. This
proves (b). $\square$
