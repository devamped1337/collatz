---
name: theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head
desc: |
  For the odd rule (3x+q)/2 the mass of every head, of either
  sign, lies between two absolute constants times the sum of 1/z
  over a finite explicit set of record sites z above 64|q|. The
  same sums give the density of an invariant set and of the
  predecessors of a head. A negative head has positive mass
  exactly when a gate prime to 3 reaches it strictly.
tags: []
sources: []
id: L14718
statement: |
  Let q be an odd integer prime to 3, of either sign, Q=|q|, T_q
  the shortcut x/2, (3x+q)/2 on the integers, and Lambda, heads,
  w, O(.) as in L14710. For a nonzero integer e let S+(e) be the
  set of positive x with T_q^n x=e and |T_q^i x|>2^((n-i)/16)|e|
  for 0<=i<n, for some n>=0. For e>0 it is S(e) of L15327; for a
  head e it is the set of positive x with label e. Put
  R_i(z)=2^i 3^(-J), J the number of odd sites among the first i
  sites of z. Call z>0 slow if R_i(z)<=2^(i/32) for 0<=i<=h, h
  the first time with T_q^h z<=128Q. The record sites of e are
  Z0(e)={e} if e>64Q, and otherwise the slow z>64Q in S+(e);
  Z(e) is the set of those prime to 3.
  (a) For e<=64Q every member of Z0(e) is below 144^2 Q^2/|e|,
  and the sum of 1/z over Z0(e) is at most C_0 L^2/Q, with
  L=1+max(0,log_2(Q/|e|)).
  (b) There are absolute c_1,C_1>0 such that for every q and
  every nonzero e the lower and upper densities of S+(e) lie
  between c_1 s and C_1 s, s the sum of 1/z over Z(e). For real
  X>=1, #(S+(e) in (X/2,X])>=(c_1/2) X sum_(z in Z(e), z<=X) 1/z
  and #(S+(e) in [1,X])<=min(X,64Q)+C_1 X sum_(z in Z0(e),
  z<=2X) 1/z. A positive integer reaches strictly at most
  three members of Z0(e), at most two for q=1. For each q the
  stated maximum is attained at some head, with sites prime to
  3. For q=1 and q=-1 one can take e=1. So c_1 s<=w({e})<=C_1 s
  for every head e of either sign.
  (c) For q>0 negative heads have mass 0. For q<0 and a head -v:
  if w({-v})>0 then 2^(1/16) 3v<Q; w({-v})>0 iff some odd m>0
  prime to 3 with 3m<Q reaches -v strictly, and then
  w({-v})>=3ck/(2Q), k the number of such m and c the constant
  of L15327 (a); always w({-v})<=C_1 C_0 L^2/Q. The least |q|
  with a negative head of positive mass is 17: the head -1 of
  T_(-17), through m=5.
  (d) For g>=1 dividing Q: Lambda_q(gx)=g Lambda_(q/g)(x),
  Z_q(ge)=g Z_(q/g)(e) and w_q({ge})=w_(q/g)({e})/g.
  (e) Let W be the set of z>64Q prime to 3 with Lambda(z)=z, or
  with Lambda(z)<=64Q and z slow. It is the disjoint union of
  the Z(e) over the heads e. For every invariant B,
  c_1 s_B<=d(B)<=C_1 s_B, s_B the sum of 1/z over B intersect W.
  The masses of the heads with class in an orbit O sum to |O|/Q,
  and the sum of 1/z over the z in W with class in O is between
  |O|/(C_1 Q) and |O|/(c_1 Q). The sum of 1/(|e|+Q) over the
  heads e of positive mass with class in O is between
  |O|/(C_2 Q (1+log_2 Q)^2) and |O|/(cQ).
  (f) Let Lambda(y)=y, y nonzero, and P+(y) the set of positive
  integers whose orbit contains y. Then x>0 is in P+(y) iff the
  orbit of Lambda(x) contains y. So P+(y) has a natural density,
  the sum of w({e}) over the heads e whose orbit contains y,
  between c_1 s' and C_1 s', s' the sum of 1/z over W intersect
  P+(y). This holds for y=1 and y=-1 at every q.
  c_1=128c/195 and C_1=8c_2, c_2 the constant of Lemma 3.3 in
  the proof of L15324 at the tilt 1/32; C_0 and C_2=65 C_0 C_1
  are absolute. Uses L15327 (a), L14710 (a), (b), and Lemmas 3.1
  to 3.4 of the proof of L15324 at the tilt 1/32.
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L15327, L14710, L15324]
created: 2026-12-26T07:09:05Z
updated: 2026-12-26T09:24:56Z
---

# theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_proof|_proof]]: Stop an orbit at its first site at most 128|q| and cut it at
the first maximum of the tilted multiplier up to the stop. The
site of the cut is a record site, and the record estimate
bounds its cell. A start reaches strictly at most three record
sites of one target, so the lower counts of L15327 add up.
Classes, gates, common factors and the label law give the rest.

[[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/_index|evidence/]]: Exact tests of the constants, of the complete lists of record
sites for thirteen pairs of an offset and a target with their
sizes and classes, of the covering by record cells, of the
multiplicity of strict visits, of the labels of both signs and
the gates, of the scaling by a common factor, and of the
predecessors of a head.

***

**For every odd offset $q$ prime to $3$, the mass of every head
of $(3x+q)/2$, of either sign, lies between two absolute
constants times the sum of $1/z$ over a finite explicit set of
record sites $z$ above $64|q|$. For a head above $64|q|$ the set
is the head itself.**

## Statement

Let $q$ be an odd integer prime to $3$, of either sign, and
$Q=|q|$. On the integers put $T_q(x)=x/2$ for even $x$ and
$T_q(x)=(3x+q)/2$ for odd $x$, and write $x_i=T_q^ix$. The label
$\Lambda$, the heads, the invariant sets, the orbit $O(a)$ of a
class modulo $Q$ and the laws $\varpi$, $\varpi_O$ are those of
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]].
A head may be negative.

**Strict visits of either sign.** Let $\eta$ be a nonzero
integer. A positive integer $x$ *reaches $\eta$ strictly at time
$n$* if
$$
 x_n=\eta\qquad\text{and}\qquad
 |x_i|>2^{(n-i)/16}\,|\eta|\quad(0\le i<n).
$$
Let $S^+_q(\eta)$ be the set of positive integers that reach
$\eta$ strictly at some time. For $\eta>0$ this is the set
$S_q(\eta)$ of
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]].
For a head $\eta$ it is the set of positive integers with the
label $\eta$.

**Record sites.** Let $J_i(z)$ be the number of odd sites among
$z_0,\dots,z_{i-1}$ and $R_i(z)=2^i3^{-J_i(z)}$. For a positive
integer $z$ let $h(z)$ be the least $i\ge0$ with $z_i\le128Q$,
when it exists. Call $z$ *slow* if $h(z)$ exists and
$$
 R_i(z)\le2^{i/32}\qquad(0\le i\le h(z)).
$$
Every positive $z\le128Q$ is slow. For a nonzero integer $\eta$
put $Z^\circ_q(\eta)=\{\eta\}$ if $\eta>64Q$. If $\eta\le64Q$,
including every negative $\eta$, let $Z^\circ_q(\eta)$ be the
set of slow $z>64Q$ in $S^+_q(\eta)$. Let $Z_q(\eta)$ be the set
of members of $Z^\circ_q(\eta)$ prime to $3$. Write $d_-$ and
$d^+$ for the lower and upper natural densities of a set of
positive integers, and $L_\eta=1+\max(0,\log_2(Q/|\eta|))$.

**(a) Size.** Let $\eta\le64Q$ be nonzero. Every member of
$Z^\circ_q(\eta)$ is below $144^2Q^2/|\eta|$, so the set is
finite, and
$$
 \sum_{z\in Z^\circ_q(\eta)}\frac1z\le\frac{C_0L_\eta^2}Q .
$$

**(b) The record-site formula.** There are absolute constants
$c_1,C_1>0$ such that for every $q$ and every nonzero integer
$\eta$,
$$
 c_1\sum_{z\in Z_q(\eta)}\frac1z\le d_-\bigl(S^+_q(\eta)\bigr)
 \le d^+\bigl(S^+_q(\eta)\bigr)\le C_1\sum_{z\in Z_q(\eta)}\frac1z .
$$
At every scale, for real $X\ge1$,
$$
 \#\bigl(S^+_q(\eta)\cap(X/2,X]\bigr)\ge\frac{c_1}2\,X
 \sum_{z\in Z_q(\eta),\ z\le X}\frac1z ,\qquad
 \#\bigl(S^+_q(\eta)\cap[1,X]\bigr)\le\min(X,64Q)
 +C_1X\sum_{z\in Z^\circ_q(\eta),\ z\le2X}\frac1z .
$$
A positive integer reaches strictly at most three members of
$Z^\circ_q(\eta)$, and at most two for $q=1$. For each $q$ the
stated maximum is attained at some head with sites prime to
$3$. For $q=\pm1$ one can take $\eta=1$. Hence for every
head $\eta$, of either sign,
$$
 c_1\sum_{z\in Z_q(\eta)}\frac1z\le\varpi(\{\eta\})
 \le C_1\sum_{z\in Z_q(\eta)}\frac1z .
$$
For a head $\eta>64Q$ the sum is $1/\eta$.

**(c) Negative heads.** For $q>0$ every negative head has mass
$0$. Let $q<0$ and let $-w$ be a negative head. Call a positive
odd $m$ with $3m<Q$ a *gate*; these are the positive integers
with a negative image.

1. If $\varpi(\{-w\})>0$ then $2^{1/16}\cdot3w<Q$.
2. $\varpi(\{-w\})>0$ exactly when some gate prime to $3$
   reaches $-w$ strictly. With $k$ the number of such gates and
   $c$ the constant of L15327 (a),
   $$
    \frac{3c\,k}{2Q}\le\varpi(\{-w\})\le\frac{C_1C_0L_w^2}Q .
   $$
3. The least $|q|$ for which a negative head has positive mass
   is $17$: at $q=-17$ the gate $5$ has image $-1$, and
   $\varpi(\{-1\})\ge3c/34$.

**(d) Common factors.** Let $g\ge1$ divide $Q$. Then
$\Lambda_q(gx)=g\,\Lambda_{q/g}(x)$ for every $x\ne0$,
$S^+_q(g\eta)=g\,S^+_{q/g}(\eta)$,
$Z_q(g\eta)=g\,Z_{q/g}(\eta)$, and for a head $\eta$ of
$T_{q/g}$ the integer $g\eta$ is a head of $T_q$ with
$\varpi_q(\{g\eta\})=\varpi_{q/g}(\{\eta\})/g$.

**(e) Invariant sets and orbits of classes.** Let
$\mathcal W_q$ be the set of integers $z>64Q$ prime to $3$ such
that either $\Lambda(z)=z$, or $\Lambda(z)\le64Q$ and $z$ is
slow. It is the disjoint union of the sets $Z_q(\eta)$ over the
heads $\eta$. For every invariant set $B$,
$$
 c_1\sum_{z\in B\cap\mathcal W_q}\frac1z\le d(B)\le
 C_1\sum_{z\in B\cap\mathcal W_q}\frac1z .
$$
For every orbit $O$ of classes modulo $Q$,
$$
 \sum_{\eta\ {\rm a\ head},\ \eta\bmod Q\in O}\varpi(\{\eta\})
 =\frac{|O|}Q,\qquad
 \frac{|O|}{C_1Q}\le
 \sum_{z\in\mathcal W_q,\ z\bmod Q\in O}\frac1z\le\frac{|O|}{c_1Q},
$$
and the sum over the heads $\eta$ of positive mass with class in
$O$ satisfies
$$
 \frac{|O|}{C_2\,Q\,(1+\log_2Q)^2}\le
 \sum_\eta\frac1{|\eta|+Q}\le\frac{|O|}{c\,Q} .
$$
For $q>0$ these are the positive heads with class in $O$.

**(f) Predecessors of a fixed point of the label.** Let $y$ be a
nonzero integer with $\Lambda(y)=y$, and $P^+_q(y)$ the set of
positive integers whose orbit contains $y$. A positive integer
$x$ lies in $P^+_q(y)$ exactly when the orbit of $\Lambda(x)$
contains $y$. So $P^+_q(y)$ has a natural density, equal to the
sum of $\varpi(\{\eta\})$ over the heads $\eta$ whose orbit
contains $y$, and
$$
 c_1\sum_{z\in\mathcal W_q\cap P^+_q(y)}\frac1z\le
 d\bigl(P^+_q(y)\bigr)\le
 C_1\sum_{z\in\mathcal W_q\cap P^+_q(y)}\frac1z .
$$
This applies to $y=1$ and $y=-1$ at every offset, and to the
member of least absolute value of every cycle.

**The constants.** $c_1=128c/195$, with $c$ the constant of
L15327 (a). $C_1=8c_2$, where $c_2$ is the constant of Lemma 3.3
in
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|the proof of L15324]]
taken at the tilt $1/32$. $C_0$ is the sum of an explicit
series, and $C_2=65C_0C_1$. None depends on $q$. The proof gives
no numerical value for $c_1$ or $C_1$.

## What it says

L15327 (b) shows that no bound $C/(y+|q|)$ holds for the mass of
every positive head: below $|q|$ a mass can be of order
$(1+\log_2|q|)^2/|q|$. Its two bounds for a head below $|q|$
differ by the factor $L_y^2$. Clause (b) gives the order of each
mass, for every head and every offset, with the same two
constants for all of them.

Suppose $\eta\le64|q|$ and a start above $128|q|$ reaches
$\eta$ strictly. Follow it to its first site at most $128|q|$.
Up to this stop take the first maximum of $2^{-i/32}R_i$, where
$R_i=2^i3^{-J_i}$ is the reciprocal of the linear multiplier.
From that site to the stop at least three steps in five are odd
on every nonempty prefix. The site is a record site. Each record
site $z$ accounts for at most $C_1X/z$ starts up to $X$ by this
rule. If $3\nmid z$ and $X\ge z$, at least $cX/(z+|q|)$ starts
in $(X/2,X]$ reach $z$ strictly. A start reaches strictly at
most three record sites of one target, so the lower counts add
up with a loss of at most three.

For a head above $64|q|$ the formula reads
$\varpi(\{\eta\})\asymp1/\eta$, as in L15327 (b). For a head
$\eta\le64|q|$ the record sites lie in the bounded range
$(64|q|,\,144^2q^2/|\eta|)$ and a finite computation lists them.
The members of $S^+_q(\eta)$ in the window $(64|q|,128|q|]$ are
all record sites, so with $N$ the number of them prime to $3$,
$\varpi(\{\eta\})\ge c_1N/(128|q|)$. For the twelve pairs of
an offset and a target with a record site prime to $3$ that the
evidence program lists, the counted proportion of $S^+_q(\eta)$
up to $2^{14}$ is between $1.6$ and $2.4$ times the sum of
$1/z$; this is an observation on a finite range.

Clause (c) treats the labels that the positive integers take
among the negative integers. This happens only for $q<0$,
through a gate. A negative head has positive mass exactly when a
gate prime to $3$ reaches it strictly; a gate divisible by $3$
contributes only its multiples by powers of $2$. The first
offset with such a head is $-17$. Every mass of a negative head
is at most $C_1C_0(1+\log_2|q|)^2/|q|$.

Clause (e) is the form for every offset of the formula
$d(B)\asymp\sum_{z\in B,\ z\ {\rm a\ head}}1/z$, which
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives for $3x+1$. The heads above $64|q|$ enter as they do
there. Each head below that level is replaced by its record
sites. The sum of $1/z$ over all of $\mathcal W_q$ is between
$1/C_1$ and $1/c_1$.

Clause (f) gives the density of the set of positive integers
that reach $1$, for every offset of either sign, from the
statement of the label law alone.

## What it does not give

It gives no closed formula for the sum over the record sites of
a head below $64|q|$. For a positive head that sum lies between
$c/(C_1(\eta+Q))$ and $C_0L_\eta^2/Q$. By L15327 (b) the upper
order occurs for some heads, and the lower order is that of
every head between $|q|$ and $64|q|$. So the order of the mass
of $1$ as a function of the offset is reduced to a finite count
and not determined.

It does not show that the window alone decides the order. With
$N$ as above, $\varpi(\{\eta\})\ge c_1N/(128|q|)$, and no upper
bound of the form $CN/|q|$ is proved: the slow record sites
above $128|q|$ are not bounded by those in the window.

The constants $c_1$ and $C_1$ are not computed, and their ratio
is not bounded by any explicit number. The value of $c_2$ and
its effectivity are not examined. For a target $\eta$ that is
not a head, clause (b) bounds the lower and upper densities of
$S^+_q(\eta)$ and does not show that they agree.

Clause (f) concerns a target fixed by the label. For other $y$
and $q<-1$ the existence of the density of $P_q(y)$ rests on a
proof and not on statements: on the proof of L14710, as L15327
(d) records, or on the renewal estimate in the proof of L14159,
through
[[theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/_index|L14719]]
(d), which also gives a rate. The factor
$(1+\log_2Q)^2$ in the last display of (e) is not shown to be
needed. No rate of convergence is given.

## What was on file and what is new

L15327 (b) gives $c/(y+|q|)\le\varpi(\{y\})\ll L_y^2/(y+|q|)$
for each positive head, the order $1/y$ for $y\ge|q|$, and the
order $(1+\log_2|q|)^2/|q|$ of the largest mass. Its proof stops
an orbit at a level proportional to $|q|$ and counts classes and
parity words; Section 7 of the proof here repeats that count.
Section 5 of the proof of L15324 cuts an orbit at the first
maximum of the tilted multiplier and bounds a visit sum by the
sum of $1/z$ over the sites $z$ of such cuts, for a target all
of whose predecessors exceed a multiple of $|q|$. Both are upper
bounds. L15327 (e) has $S_q(gy)=g\,S_{q/g}(y)$ for positive
targets. L14710 proves the label law and states no bound for a
single head. For $q=1$, L14130 and the theorem
`landing_law_upper_bound` of the accompanying paper give
$c/z\le\varpi(\{z\})\le c'/z$ and
$d(B)\asymp\sum_{z\in B,\ z\ {\rm a\ head}}1/z$. L15327 (d)
records the density of $P_q(y)$ for $q\ge-1$, for $y$ on a
cycle, and for every $q$ and $y$ relative to the proof of
L14710.

New here are: the record sites of a target and the two-sided
formula (b), with the sharp bound of three on the multiplicity that turns
the lower counts of L15327 (a) into a matching lower bound; the
counts at every scale; the negative targets and the criterion
and bounds of (c); the scaling of labels, record sites and
masses in (d); the formula for invariant sets and the sums over
an orbit of classes in (e); and in (f) the description of
$P^+_q(y)$ by labels, which gives the density of $P_q(1)$ for
$q<-1$ from the statement of L14710.

**The search behind "new".** On 2026-12-26 the ledger was
searched for record site, record cell, reciprocal, mass of a
head, mass of each, negative head, negative label, atom,
two-sided, slow, first maximum, largest mass, harmonic sum, in
terms of its heads, sum over heads and label law, and the rows
that match were read where they concern labels, heads or
densities. The nearest rows are L14130, L14131, L14401, L14489,
L14539, L15071, L15324, L15326 and L15327. The theory, research
and problem pages and the paper sources under `paper/parts` were
searched for record site, negative head, negative label, mass of
a head, first maximum of, sum of 1/z and the relation written
`\leadsto`; the hits outside the pages named above concern other
objects. No search of the external literature was made.

## Standing

Proved at tier 0 relative to its inputs. Claude Fable wrote the
argument except for the sharp multiplicity bound in Lemma 6.1.
No independent review is filed, and no Lean declaration covers
the claim. L15327, L14710 and L15324 are at tier 0 with no review
filed.

Every inequality that bounds a density or a mass from above by
a sum over record sites rests on Lemmas 3.1 to 3.4 of the proof
of L15324 and not on a statement. These are the right sides in
(b), (c), (f) and in the first display of (e), and the two left
sides in (e) that follow from them. They use these lemmas at the
tilt $1/32$. That proof fixes a
tilt that may be smaller, and it records that Lemmas 3.1 to 3.3
of the proof of L15323, on which its Lemma 3.3 rests, hold for
every tilt below $1/16$; Section 3 of the proof here says where
the tilt enters. A gap in that reading, or in those lemmas,
would reach every upper bound here. At the tilt $1/32$ the
constant $c_2$ does not involve the Subspace Theorem. Clause
(a), the lower bounds, the bound of three, clause (d), the identity
in the second display of (e), and the description and the
existence of the density in (f) do not use the record estimate.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]]
supplies, by the statement of its clause (a), at least
$cX/(z+|q|)$ starts in $(X/2,X]$ that reach a target $z$ prime
to $3$ strictly. The proof applies it at each record site and at
each gate.
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]]
supplies the label law (a), which turns the densities of (b)
into masses and gives the density in (f), and the density of an
invariant set (b) for (e).
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_index|L15324]]
supplies, in Lemmas 3.1 to 3.4 of its proof, the record
estimate: at most $8c_2X/z$ starts up to $X$ have a record at a
site $z\ge2|q|C_a$.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_proof|proof]].
Check the paragraph on the tilt in Section 3 against Lemmas 3.1
to 3.4 of the proof of L15324 and Lemmas 3.1 to 3.3 of the proof
of L15323. Check Lemma 4.3, the size of a slow site; Lemma 5.2,
the covering; Lemma 6.1, the multiplicity; the four steps of
Proposition 7.1; Proposition 8.1 on gates; Lemma 10.1; and Lemma
11.1. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/_index|finite tests]]
check the integer inequalities of Section 2, the complete lists
of record sites for thirteen pairs with the bounds of Lemma 4.3
and step 3 of Proposition 7.1, the covering and the multiplicity
by brute force, both equality cases of Lemma 6.1, the labels
of both signs with their gates, the
scaling, and Lemma 11.1 on a range of starts. They do not test
the record estimate, the count taken from L15327, any density or
any limit.

## Roadmap

Decide whether the members of $S^+_q(\eta)$ in the window
$(64|q|,128|q|]$ alone give the order of the mass. Find the
order of the sum over the record sites of $1$ for a typical
offset of each sign. Decide whether the factor
$(1+\log_2Q)^2$ in the sum of $1/(|\eta|+Q)$ over an orbit of
classes can be removed. Other questions are admissible values of
$c_1$ and $C_1$, and the density of $P_q(y)$ for a target that
the label does not fix, from statements alone.
