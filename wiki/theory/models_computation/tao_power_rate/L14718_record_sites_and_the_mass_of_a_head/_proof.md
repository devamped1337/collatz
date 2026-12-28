---
name: theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_proof
desc: |
  Stop an orbit at its first site at most 128|q| and cut it at
  the first maximum of the tilted multiplier up to the stop. The
  site of the cut is a record site, and the record estimate
  bounds its cell. A start reaches strictly at most three record
  sites of one target, so the lower counts of L15327 add up.
  Classes, gates, common factors and the label law give the rest.
tags: []
sources: []
created: 2026-12-26T07:04:38Z
updated: 2026-12-26T08:34:49Z
---

# theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_proof

***

For [[theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/_index|L14718]].
The proof uses the statement of clause (a) of
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]],
the statements of clauses (a) and (b) of
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|L14710]],
and Lemmas 3.1 to 3.4 of
[[theory/models_computation/tao_power_rate/L15324_density_bounds_uniform_in_the_offset/_proof|the proof of L15324]],
read at the tilt $1/32$ (Section 3 below). The last input is a
proof and not a statement. Everything else is proved here.

Two steps follow arguments on file. The cut at the first maximum
of the tilted multiplier is the argument of Section 5 of the
proof of L15324, which treats a target all of whose predecessors
exceed a multiple of $|q|$. The stop at a level proportional to
$|q|$, and the count of classes and parity words in Section 7,
are those of Section 6.1 of
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_proof|the proof of L15327]],
which gives the upper bound $L_y^2/(y+|q|)$ for the mass of a
positive head. The matching lower bound through a bounded
multiplicity (Section 6), the targets of negative sign
(Section 8) and the consequences in Sections 9 to 11 are not on
those pages.

**Where the offset enters.**

1. *The levels.* A site above $128|q|$ changes the multiplier by
   a factor within $1/384$ of that of the ordinary shortcut. A
   record site is taken above $64|q|$, where a record cell is
   narrow enough for the record estimate.
2. *Classes.* The class of a record site modulo $|q|$ is
   $2^n3^{-J}$ times the class of its target. This bounds the
   number of classes by a square of a logarithm (Section 7).
3. *Signs.* A negative target is reached from a positive start
   only for $q<0$, through an odd site $m$ with $3m<|q|$
   (Section 8).
4. *Common factors.* A divisor $g$ of $q$ scales the map on the
   multiples of $g$ (Section 9).

No constant of the proof depends on $q$.

## 1. Notation and elementary facts

Throughout, $q$ is an odd integer prime to $3$, $Q=|q|$, and
$T_q(x)=x/2$ for even $x$, $T_q(x)=(3x+q)/2$ for odd $x$, on the
integers. Write $x_i=T_q^ix$ and $\theta=\log_23$. A *site* of
$x$ is one of the $x_i$. The letters $c$, $c_1$, $c_2$, $C_0$,
$C_1$, $C_2$ denote absolute constants.

**(1.1) Zero and signs.** If $x\ne0$ then $T_qx\ne0$, because
$3x+q=0$ is impossible for $3\nmid q$. If $q>0$ and $x>0$ then
$T_qx>0$. If $q<0$ and $x<0$ then $T_qx<0$. If $q<0$ and $x>0$,
then $T_qx<0$ exactly when $x$ is odd and $3x<Q$; such an $x$ is
called a *gate*. So the orbit of a positive integer stays
positive when $q>0$. When $q<0$ it either stays positive or
contains exactly one gate, is positive up to the gate and
negative after it. In both cases, if $x>0$ and $x_n>0$ then
$x_0,\dots,x_n$ are positive.

**(1.2) Preimages.** $T_qu=x$ holds exactly when $u=2x$, or $u$
is odd and $3u+q=2x$. If $3\mid x$ the second case is impossible,
so the integers whose orbit contains $x$ are the $2^jx$, $j\ge0$.
If $u$ is odd then $T_qu\equiv q/2\not\equiv0\bmod3$, and if $u$
is even and prime to $3$ then so is $u/2$. So a site prime to
$3$ is followed by sites prime to $3$.

**(1.3) Multipliers.** Let $J_i(x)$ be the number of odd sites
among $x_0,\dots,x_{i-1}$ and $R_i(x)=2^i3^{-J_i(x)}$. Then
$R_{i+l}(x)=R_i(x)R_l(x_i)$. For every integer $x$ and $i\ge0$,
$$
 R_i(x)\,x_i=x+\frac q3\sum_{l<i,\ x_l\ {\rm odd}}R_l(x) ,\qquad
 2^ix_i\equiv3^{J_i(x)}x \pmod Q . \tag{1.1}
$$
Indeed an even step doubles $R$ and halves the site, and an odd
step multiplies $R$ by $2/3$ and sends $x_l$ to $(3x_l+q)/2$,
which adds $qR_l/3$ to the product. The congruence is the
identity multiplied by $3^{J_i(x)}$, in which
$3^{J_i-1}R_l=2^l3^{J_i-J_l-1}$ is an integer for odd $x_l$,
$l<i$. If $x_0,\dots,x_{i-1}$ are positive then
$$
 R_i(x)\,x_i=x\prod_{l<i,\ x_l\ {\rm odd}}
 \Bigl(1+\frac q{3x_l}\Bigr). \tag{1.2}
$$

**(1.4) Common factors.** For every $x$,
$\gcd(T_qx,q)=\gcd(x,q)$: for even $x$ because $q$ is odd, for
odd $x$ because $\gcd(3x+q,q)=\gcd(x,q)$. For an integer $g\ge1$
dividing $Q$ and $r=q/g$, $T_q(gx)=g\,T_r(x)$, since $gx$ and
$x$ have the same parity and $(3gx+q)/2=g(3x+r)/2$.

**(1.5) Parity words.** Let $b\ge0$. If $x-x'=2^lm$ with $m$ odd
and $l\ge1$, then $x$ and $x'$ have the same parity and
$T_qx-T_qx'$ is $2^{l-1}m$ or $2^{l-1}\cdot3m$. By induction the
parities of $x_i$ and $x'_i$ agree for $i<l$ and differ for
$i=l$. So the parities of $x_0,\dots,x_{b-1}$ depend only on $x$
modulo $2^b$, and integers that are distinct modulo $2^b$ have
distinct words of $b$ parities.

**(1.6) Strict visits.** Let $\eta$ be a nonzero integer, $x$ a
positive integer and $n\ge0$. Say that $x$ *reaches $\eta$
strictly at time $n$* if
$$
 x_n=\eta\qquad\text{and}\qquad
 |x_i|>2^{(n-i)/16}\,|\eta|\quad(0\le i<n).
$$
Then $|x_i|>|\eta|$ for $i<n$, so $n$ is the first time of $x$
at $\eta$. Let $S^+_q(\eta)$ be the set of positive integers
that reach $\eta$ strictly at some time. For $\eta>0$ the sites
$x_0,\dots,x_n$ are positive by (1.1), so $S^+_q(\eta)$ is the
set $S_q(\eta)$ of L15327. Three properties are used.

1. *Later sites.* If $x$ reaches $\eta$ strictly at time $n$,
   $0\le i\le n$ and $x_i>0$, then $x_i$ reaches $\eta$ strictly
   at time $n-i$: the conditions for $x_i$ are among those for
   $x$.
2. *Composition.* If $x$ reaches a positive integer $u$ strictly
   at time $n_1$ and $u$ reaches $\eta$ strictly at time $n_2$,
   then $x$ reaches $\eta$ strictly at time $n_1+n_2$. Indeed for
   $i<n_1$, $x_i>2^{(n_1-i)/16}u\ge2^{(n_1+n_2-i)/16}|\eta|$, and
   the later sites are those of $u$. Hence
   $S_q(u)\subset S^+_q(\eta)$ for every positive
   $u\in S^+_q(\eta)$.
3. *Order.* If $x$ reaches positive integers $z$ and $z'$
   strictly at times $s<s'$, then $z>2^{(s'-s)/16}z'$, by the
   condition at $i=s$ for the target $z'$.

**(1.7) Labels.** As in L14710, for $x\ne0$ let $\Lambda(x)=x_t$
for the earliest $t\ge0$ that minimizes $2^{t/16}|x_t|$; the
minimum exists because $|x_t|\ge1$. A *head* is an integer
$\eta$ prime to $3$ with $\Lambda(\eta)=\eta$.

1. $\Lambda(\Lambda(x))=\Lambda(x)$. Indeed with
   $\eta=x_t=\Lambda(x)$ and $s\ge0$,
   $2^{s/16}|\eta_s|=2^{-t/16}\,2^{(t+s)/16}|x_{t+s}|\ge|\eta|$.
   If $3\nmid x$ then $\Lambda(x)$ is prime to $3$ by (1.2), so
   it is a head.
2. Let $\Lambda(\eta)=\eta$. Then a positive integer $x$ has
   $\Lambda(x)=\eta$ exactly when $x\in S^+_q(\eta)$. If
   $\Lambda(x)=x_t=\eta$, then $2^{i/16}|x_i|>2^{t/16}|\eta|$ for
   $i<t$ because $t$ is the earliest minimizing time, which is
   the strict visit. Conversely let $x$ reach $\eta$ strictly at
   time $n$. For $i<n$, $2^{i/16}|x_i|>2^{n/16}|\eta|$. For
   $t\ge n$,
   $2^{t/16}|x_t|=2^{n/16}\cdot2^{(t-n)/16}|\eta_{t-n}|
   \ge2^{n/16}|\eta|$, as $\Lambda(\eta)=\eta$. So $n$ is the
   earliest minimizing time and $\Lambda(x)=\eta$.
3. $\Lambda(1)=1$ and $\Lambda(-1)=-1$ for every $q$, because
   every site has absolute value at least $1$. So $1$ and $-1$
   are heads of every $T_q$.

## 2. Constants

Each statement below is an inequality between integers, which
the evidence program evaluates.

**(2.1)** $2\cdot48^{32}>49^{32}$. So $2^{1/32}>49/48$, and
$$
 C:=\frac1{3(2^{1/32}-1)}<16 .
$$

**(2.2)** $2\cdot383^{32}>384^{32}$. So $383/384>2^{-1/32}$.

**(2.3)** $2\cdot191^{32}>192^{32}$. So $191/192>2^{-1/32}$.

**(2.4)** $2^{155}>3^{96}$. So $31/(32\theta)>3/5$.

**(2.5)** $144^4<2^{29}$. So $144<2^{29/4}$.

**(2.6)** $25000<29\cdot864$. So
$(5/2)^5(2/3)^3=25000/864<29$.

Put $M=128Q$.

## 3. Record cells and the record estimate

Put $D_i(x)=\log_2R_i(x)-i/32$. For an integer $z\ge1$ and
integers $t,j\ge0$ let $A_z(t,j)$ be the set of integers
$x\ge1$ with
$$
 x_t=z,\qquad J_t(x)=j,\qquad D_t(x)>D_i(x)\quad(0\le i<t).
$$
So $A_z(0,0)=\{z\}$. The union of the $A_z(t,j)$ over $t$ and
$j$ is called the *record set* of $z$. These are the cells
$A^q_z(t,j)$ of the proof of L15324 at the tilt $a=1/32$, for
which $C_a$ is the number $C$ of (2.1).

**(3.1) Width.** Let $x\in A_z(t,j)$ and $R=2^t3^{-j}$. Then
$D_t\ge D_0=0$ gives $R\ge2^{t/32}\ge1$, and $D_t>D_i$ gives
$R_i(x)<R\,2^{-(t-i)/32}$ for $i<t$. By (1.1),
$$
 |x-Rz|\le\frac Q3\sum_{i<t}R_i(x)\le\frac Q3\,R\sum_{n\ge1}2^{-n/32}
 =QCR .
$$
If $z\ge2QC$ then $x\ge Rz/2\ge z/2$. By (2.1) this holds for
$z\ge32Q$. This is Lemma 3.1 of the proof of L15324.

**(3.2) The record estimate.** There is an absolute constant
$c_2\ge1$ such that for every $q$, every integer $z\ge32Q$ and
every real $X\ge1$,
$$
 \#\bigl([1,X]\cap\text{record set of }z\bigr)\le\frac{8c_2X}z .
$$
This is Lemma 3.4 of the proof of L15324 at the tilt $1/32$, and
$c_2$ is the constant of Lemma 3.3 there at this tilt.

**The tilt.** The proof of L15324 fixes a tilt
$a=\min(e/(2k),1/32)$, where $k$ comes from
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]],
so its tilt may be smaller than $1/32$. Its Lemmas 3.1, 3.2 and
3.4 use the tilt only through the definition of the cells and
the number $C_a$. Its Lemma 3.3 rests on Lemmas 3.1 to 3.3 of
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof|the proof of L15323]]
at $q=1$, and its proof records that these use of the tilt only
that $0<a<1/16$. In the proof of L15323 the tilt enters Lemma
3.2 through $C_a$, the threshold $t_0\ge8/a$, the date
$r=\lfloor at/4\rfloor$ and the inequality
$(1-a)/\theta>15/(16\theta)$, and it enters Lemmas 3.1 and 3.3
through the cells only. So Lemmas 3.1 to 3.4 of the proof of
L15324 hold at the tilt $1/32$. The constant $c_2$ then depends
on the residue estimate for $T$, which is
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]]
(c) at $q=1$ with the exponent $B=4$, and on the walk estimate
`walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.
It does not depend on L15072. The present proof relies on this
reading of the two proofs.

## 4. Record sites

**Definition 4.1.** For a positive integer $z$ let $h(z)$ be the
least $i\ge0$ with $z_i\le M$, when such $i$ exists; it is the
*stop time* of $z$ and $z_{h(z)}$ is its *stop*. Call $z$ *slow*
if $h(z)$ exists and
$$
 R_i(z)\le2^{i/32}\qquad(0\le i\le h(z)).
$$
Every positive $z\le M$ has $h(z)=0$ and is slow.

**Lemma 4.2.** Let $z>M$ have the stop time $h$. Then
$z_0,\dots,z_{h-1}>M$ and $64Q<z_h\le M$.

*Proof.* The first statement is the definition of $h$, and
$h\ge1$. Put $u=z_{h-1}>M$. If $u$ were odd, then
$z_h\ge(3u-Q)/2>u>M$, since $u>Q$. So $u$ is even and
$z_h=u/2>64Q$. $\square$

**Lemma 4.3.** Let $z>M$ be slow with the stop time $h$. Then
$$
 z<144\,Q\,2^{h/32} .
$$
If moreover $z$ reaches a nonzero integer $\eta\le64Q$ strictly
at time $n$, then $h<n$, $2^{h/32}<144Q/|\eta|$ and
$z<144^2Q^2/|\eta|$.

*Proof.* By (1.1) at $i=h$, with $z_h\le128Q$ and
$R_l(z)\le2^{l/32}$ for $l\le h$,
$$
 z\le R_h(z)z_h+\frac Q3\sum_{l<h}R_l(z)
 <2^{h/32}\Bigl(128Q+\frac Q{3(2^{1/32}-1)}\Bigr)
 =(128+C)\,Q\,2^{h/32} ,
$$
and $128+C<144$ by (2.1). Let $z$ reach $\eta\le64Q$ strictly at
time $n$. The sites before the time $h$ exceed $M$, and
$z_n=\eta\le M$, so $h\le n$; and $z_h>64Q\ge\eta$ by Lemma 4.2,
so $h<n$. The condition at $i=0$ gives
$z>2^{n/16}|\eta|>2^{h/16}|\eta|$. With the first bound,
$2^{h/16}|\eta|<144Q\,2^{h/32}$, so $2^{h/32}<144Q/|\eta|$ and
$z<144^2Q^2/|\eta|$. $\square$

**Definition 4.4 (record sites).** Let $\eta$ be a nonzero
integer. If $\eta>64Q$ put $Z^\circ_q(\eta)=\{\eta\}$. If
$\eta\le64Q$, including every negative $\eta$, let
$Z^\circ_q(\eta)$ be the set of slow $z>64Q$ in $S^+_q(\eta)$.
Let $Z_q(\eta)$ be the set of members of $Z^\circ_q(\eta)$ prime
to $3$. Every member is a positive integer above $64Q$.

For $\eta\le64Q$ the set $Z^\circ_q(\eta)$ consists of the
members of $S^+_q(\eta)$ in $(64Q,128Q]$ and of the slow members
above $128Q$. By Lemma 4.3 every member is below
$144^2Q^2/|\eta|$; for a member $z\le128Q$ this holds because
$|\eta|\le z$, so $z|\eta|\le128^2Q^2$. So $Z^\circ_q(\eta)$ is
finite, and a finite computation lists it. This is the first
statement of clause (a).

If $3\mid\eta$ then $Z_q(\eta)$ is empty, since by (1.2) every
integer whose orbit contains $\eta$ is $2^j\eta$.

## 5. The covering and the upper count

**Lemma 5.1.** Let $\eta>64Q$ and let $x$ reach $\eta$ strictly
at time $n$. Then $x\in A_\eta(n,J_n(x))$.

*Proof.* The sites $x_0,\dots,x_n$ are positive and at least
$\eta>64Q$, so each factor of (1.2) exceeds
$1-1/192=191/192$. Let $i<n$. Dividing (1.2) at $n$ by (1.2) at
$i$,
$$
 \frac{R_n(x)}{R_i(x)}=\frac{x_i}{x_n}
 \prod_{i\le l<n,\ x_l\ {\rm odd}}\Bigl(1+\frac q{3x_l}\Bigr)
 >2^{(n-i)/16}\Bigl(\frac{191}{192}\Bigr)^{n-i}>2^{(n-i)/32},
$$
by the strict visit and (2.3). So $D_n(x)>D_i(x)$. $\square$

**Lemma 5.2 (covering).** Let $\eta\le64Q$ be nonzero and
$x\in S^+_q(\eta)$ with $x>64Q$. Then there is $\tau\ge0$ such
that $z=x_\tau$ lies in $Z^\circ_q(\eta)$ and
$x\in A_z(\tau,J_\tau(x))$.

*Proof.* If $x\le M$ take $\tau=0$: $x$ is slow, so
$x\in Z^\circ_q(\eta)$, and $x\in A_x(0,0)$. Let $x>M$ reach
$\eta$ strictly at time $n$. Since $x_n=\eta\le M$, the stop
time $h=h(x)$ exists and $h\le n$. By Lemma 4.2 the sites
$x_0,\dots,x_h$ are positive, those before $h$ exceed $M$, and
$x_h>64Q$. Let $\tau$ be the first index in $[0,h]$ at which
$\max_{0\le i\le h}D_i(x)$ is attained, and $z=x_\tau$.

Then $D_\tau(x)>D_i(x)$ for $i<\tau$, so
$x\in A_z(\tau,J_\tau(x))$. Also $z>64Q$, and $z$ reaches $\eta$
strictly at time $n-\tau$ by (1.6), item 1. The stop time of $z$
is $h-\tau$: if $\tau<h$ the sites $z_0,\dots,z_{h-\tau-1}$
exceed $M$ and $z_{h-\tau}=x_h\le M$, and if $\tau=h$ then
$z=x_h\le M$. For $0\le i\le h-\tau$, by (1.3),
$$
 \log_2R_i(z)-\frac i{32}=D_{\tau+i}(x)-D_\tau(x)\le0 .
$$
So $z$ is slow and $z\in Z^\circ_q(\eta)$. $\square$

**Proposition 5.3 (upper count).** For every nonzero integer
$\eta$ and every real $X\ge1$,
$$
 \#\bigl(S^+_q(\eta)\cap[1,X]\bigr)\le\min(X,64Q)
 +8c_2X\sum_{z\in Z^\circ_q(\eta),\ z\le2X}\frac1z , \tag{5.1}
$$
and the upper density of $S^+_q(\eta)$ is at most
$8c_2\sum_{z\in Z_q(\eta)}1/z$.

*Proof.* At most $\min(X,64Q)$ members are at most $64Q$. By
Lemma 5.1 for $\eta>64Q$, where every member is at least
$\eta$, and by Lemma 5.2 for $\eta\le64Q$, every member above
$64Q$ lies in the record set of some $z\in Z^\circ_q(\eta)$.
Each such $z$ exceeds $64Q\ge32Q$. By (3.1) a member $x\le X$ of
its record set has $x\ge z/2$, so $z\le2X$. By (3.2) the record
set of $z$ has at most $8c_2X/z$ members up to $X$. This gives
(5.1).

Let $z\in Z^\circ_q(\eta)$ with $3\mid z$. By (1.2) its record
set lies in $\{2^jz:j\ge0\}$, which has at most $1+\log_2X$
members up to $X$. So for $X\ge1$
$$
 \#\bigl(S^+_q(\eta)\cap[1,X]\bigr)\le64Q
 +8c_2X\sum_{z\in Z_q(\eta)}\frac1z
 +\#Z^\circ_q(\eta)\,(1+\log_2X) .
$$
Divide by $X$ and let $X\to\infty$; the set $Z^\circ_q(\eta)$ is
finite. $\square$

## 6. The multiplicity and the lower count

**Lemma 6.1 (multiplicity).** Let $\eta\le64Q$ be nonzero and
let a positive integer $x$ reach $z$ strictly at time $s$ and
$z'$ strictly at time $s'>s$, with $z,z'\in Z^\circ_q(\eta)$.
Then $s'-s>h(z)$ and $z'<M$. Hence, for every nonzero $\eta$, a
positive integer reaches strictly at most three members of
$Z^\circ_q(\eta)$.

*Proof.* Put $i=s'-s\ge1$, so $z'=z_i$, and $z>2^{i/16}z'$ by
(1.6), item 3. Suppose $i\le h(z)$. Then $z>M$, the sites
$z_0,\dots,z_{i-1}$ exceed $M=128Q$, and $z_i=z'>0$. Each factor
of (1.2) exceeds $1-1/384$, and $R_i(z)\le2^{i/32}$ because $z$
is slow. So by (1.2) and (2.2)
$$
 z'=z_i>\frac{z\,(383/384)^i}{R_i(z)}
 \ge z\Bigl(\frac{383}{384}\Bigr)^i2^{-i/32}>z\,2^{-i/16},
$$
a contradiction. So $i>h(z)$. The stop $v=z_{h(z)}=x_{s+h(z)}$
is then a site of $x$ before the time $s'$, so $v>z'$ by the
strict visit of $x$ to $z'$, and $z'<v\le M$.

We claim that at most three sites can occur, and at most two
for $q=1$. For $\eta>64Q$ there is only one candidate. Otherwise
suppose there are at least two visits. Replace the first site
$z$ in the list by its stop $v$ at time $s+h(z)$. The first part
shows that $z'>64Q$ lies strictly below $v\le128Q$, and the
segment from $v$ to $z'$ is still strict. Thus we have the same
number of sites in $(64Q,128Q]$, each reaching the next strictly.

Consider any two consecutive sites $a,b$ on this list. Write
$i$ for the number of steps between them and $j$ for the number
of odd departures. Every intermediate absolute value exceeds
$b$, so the intervening sites are positive, by induction from
$a>64Q$. Using $2^{25/16}<191/64$ and $193/64<2^{8/5}$ gives
$$
 2^{25j/16-i}\le b/a\le 2^{8j/5-i},\qquad b/a<2^{-i/16}.
$$
It follows that $5j<3i$. If $i\ge10$ the drop
$\log_2(a/b)$ exceeds $3/5$ by strictness. For $1\le i\le9$,
the lower bounds $i-8j/5$ are at least
$$
 1,\quad 2/5,\quad 7/5,\quad 4/5,\quad 9/5,\quad
 6/5,\quad 3/5,\quad 8/5,\quad 1
$$
respectively. Thus every drop costs at least $2/5$ of an octave
and every gap other than two costs at least $3/5$. The total
drop is less than one. This proves the bound of three.

Three sites require two gaps of length two. In each the first
step must be odd, since halving would leave the interval and
violate strictness. The second step is even by $5j<3i$.
Writing $a$ for the first site, the third is
$(9a+7q)/16$, so $a\equiv q\bmod16$. For $q=1$ one has
$a\le113$ and the third site is at most $64$, a contradiction.

Both bounds are sharp even for $\eta=1$ and sites prime to $3$.
For $q=-1$ start at $127$. The successive sites are
$$
 127,190,95,142,71,106,53,79,118,59,88,44,22,11,16,8,4,2,1 .
$$
For $q=1$ start at $89$, with successive sites
$$
 89,134,67,101,152,76,38,19,29,44,22,11,17,26,13,20,10,5,8,4,2,1 .
$$
Both starts reach $1$ strictly. In the first list the visits to
$127,95,71$ are strict, and in the second those to $89,67$ are
strict. These sites lie in $(64,128]$, hence are slow, and
each reaches $1$ strictly by (1.6).

For the remaining offsets $Q\ge5$, choose
$
 \frac{1024Q-7q}{9}<a\le128Q,\qquad
 a=q+16k,\quad k\text{ odd},\quad 3\nmid a .
$
The interval has length at least $121Q/9>64$. It contains two
successive candidates in the prescribed class modulo $32$, so at
least one is prime to $3$. Two odd-even pairs give successive
endpoints $b=q+12k$ and $d=q+9k$. Both are prime to $3$, and
$64Q<d<b<a\le128Q$. The odd step in each pair increases the site,
and the ratio of the endpoint to the start of the pair is at
most $193/256<2^{-2/16}$. Thus the visits to $b,d$ are strict.
Since $d$ is even, one more halving gives a strict visit to
$u=d/2\le64Q$. Let $\eta=\Lambda_q(u)$. This is a head with
$|\eta|\le64Q$. The three sites $a,b,d$ are slow and reach
$\eta$ strictly by composition. $\square$

**Proposition 6.2 (lower count).** Let $c$ be the constant of
L15327 (a). For every nonzero integer $\eta$ and every real
$X\ge1$,
$$
 \#\bigl(S^+_q(\eta)\cap(X/2,X]\bigr)\ge\frac{64c}{195}\,X
 \sum_{z\in Z_q(\eta),\ z\le X}\frac1z , \tag{6.1}
$$
and the lower density of $S^+_q(\eta)$ is at least
$(128c/195)\sum_{z\in Z_q(\eta)}1/z$.

*Proof.* Let $z\in Z_q(\eta)$ with $z\le X$. It is a positive
integer prime to $3$, so by L15327 (a) at least $cX/(z+Q)$
integers in $(X/2,X]$ lie in $S_q(z)$. Since $z>64Q$,
$z+Q<65z/64$. By (1.6), item 2, $S_q(z)\subset S^+_q(\eta)$; for
$\eta>64Q$ this is trivial, as $z=\eta$. By Lemma 6.1 an integer
lies in $S_q(z)$ for at most three members $z$ of
$Z^\circ_q(\eta)$. So
$$
 3\,\#\bigl(S^+_q(\eta)\cap(X/2,X]\bigr)\ge
 \sum_{z\in Z_q(\eta),\ z\le X}\frac{64\,c\,X}{65\,z} ,
$$
which is (6.1), as $3\cdot65=195$. If $Z_q(\eta)$ is empty
there is nothing more to prove. Otherwise let $z_*$ be its
largest member and $Y\ge z_*$. Summing (6.1) over the intervals
$(Y/2^{k+1},Y/2^k]$ with $Y/2^k\ge z_*$ gives
$$
 \#\bigl(S^+_q(\eta)\cap[1,Y]\bigr)\ge\frac{64c}{195}\,
 Y\bigl(2-2^{-\lfloor\log_2(Y/z_*)\rfloor}\bigr)
 \sum_{z\in Z_q(\eta)}\frac1z ,
$$
and the lower density follows. $\square$

**Proof of clause (b).** Put $c_1=128c/195$ and $C_1=8c_2$.
Propositions 5.3 and 6.2 give the two counts and
$$
 c_1\sum_{z\in Z_q(\eta)}\frac1z\le d_-\bigl(S^+_q(\eta)\bigr)
 \le d^+\bigl(S^+_q(\eta)\bigr)\le C_1\sum_{z\in Z_q(\eta)}\frac1z
 \tag{6.2}
$$
for every nonzero $\eta$, where $d_-$ and $d^+$ are the lower
and upper natural densities. Lemma 6.1 is the statement on three
members. Let $\eta$ be a head. By (1.7), item 2, $S^+_q(\eta)$
is the set of positive integers with the label $\eta$. By
L14710 (a) the law of $\Lambda(x)$, for $x$ uniform among the
positive integers up to $X$, converges in total variation to
$\varpi$. So this set has the natural density
$\varpi(\{\eta\})$, and (6.2) reads
$$
 c_1\sum_{z\in Z_q(\eta)}\frac1z\le\varpi(\{\eta\})
 \le C_1\sum_{z\in Z_q(\eta)}\frac1z . \tag{6.3}
$$
For a head $\eta>64Q$ the sum is $1/\eta$. $\square$

## 7. The size of the sum

For a nonzero integer $\eta$ put
$\lambda_\eta=\max(0,\log_2(Q/|\eta|))$ and
$L_\eta=1+\lambda_\eta$.

**Proposition 7.1.** For every nonzero integer $\eta\le64Q$,
$$
 \sum_{z\in Z^\circ_q(\eta)}\frac1z\le\frac{C_0L_\eta^2}Q,\qquad
 C_0=2^7\Bigl(145+\sum_{b\ge8}(b+2)^2\Bigl(\frac{29}{32}\Bigr)^{b/5}
 \Bigr).
$$

*Proof.* Write $\lambda=\lambda_\eta$. Every member of
$Z^\circ_q(\eta)$ exceeds $64Q$. For an integer $b\ge6$ let
$Z_b$ be the set of members in $[2^bQ,2^{b+1}Q)$.

1. *Classes.* Let $z\in Z_b$ reach $\eta$ strictly at time $n$,
   and $J=J_n(z)\le n$. Then $2^{n/16}|\eta|\le z<2^{b+1}Q$, so
   $n\le16(b+1+\lambda)$. By (1.1),
   $z\equiv2^n3^{-J}\eta\bmod Q$. So the class of $z$ modulo $Q$
   is determined by the pair $(n,J)$ with
   $0\le J\le n\le16u$, $u=b+1+\lambda$. The number of such
   pairs is at most $(16u+1)(16u+2)/2=128u^2+24u+1\le2^7(u+1)^2$.
   So the members of $Z_b$ lie in at most $2^7(b+2+\lambda)^2$
   classes modulo $Q$.
2. *The levels $b=6,7$.* The interval $[2^bQ,2^{b+1}Q)$ holds
   $2^b$ members of each class modulo $Q$. So
   $\sum_{z\in Z_b}1/z\le2^7(b+2+\lambda)^2/Q$.
3. *The levels $b\ge8$.* Let $z\in Z_b$. Then $z\ge256Q>M$, and
   $z$ is slow with a stop time $h$. By Lemma 4.3 and (2.5),
   $2^b\le z/Q<144\cdot2^{h/32}<2^{29/4+h/32}$, so
   $h>32b-232\ge b$. So $R_b(z)\le2^{b/32}$, that is,
   $3^{J_b(z)}\ge2^{31b/32}$, and by (2.4)
   $$
    J_b(z)\ge\frac{31\,b}{32\,\theta}>\frac{3b}5 .
   $$
   The $2^b$ members of a class modulo $Q$ in
   $[2^bQ,2^{b+1}Q)$ are pairwise distinct modulo $2^b$, since
   $Q$ is odd. By (1.5) their words of $b$ parities are pairwise
   distinct. The words $w$ of length $b$ with at least $3b/5$
   letters $1$ number at most
   $$
    \sum_w\Bigl(\frac32\Bigr)^{|w|-3b/5}
    =\Bigl(\frac52\Bigr)^b\Bigl(\frac23\Bigr)^{3b/5}
    =\Bigl(\frac{25000}{864}\Bigr)^{b/5}<29^{b/5},
   $$
   where $w$ runs over all words of length $b$, $|w|$ counts
   the ones, and (2.6) gives the strict inequality. So each
   class holds fewer than $29^{b/5}$ members of $Z_b$, and
   $$
    \sum_{z\in Z_b}\frac1z\le
    \frac{2^7(b+2+\lambda)^2\,29^{b/5}}{2^bQ}
    =\frac{2^7(b+2+\lambda)^2}Q\Bigl(\frac{29}{32}\Bigr)^{b/5}.
   $$
4. *The sum.* Since $b+2+\lambda\le(b+2)(1+\lambda)$, the three
   steps give
   $$
    \sum_{z\in Z^\circ_q(\eta)}\frac1z\le\frac{2^7(1+\lambda)^2}Q
    \Bigl(8^2+9^2+\sum_{b\ge8}(b+2)^2
    \Bigl(\frac{29}{32}\Bigr)^{b/5}\Bigr) .
   $$
   The series converges, and $8^2+9^2=145$. $\square$

This is the second statement of clause (a). With (5.1), for
every nonzero $\eta\le64Q$ and $X\ge1$,
$$
 \#\bigl(S^+_q(\eta)\cap[1,X]\bigr)\le\min(X,64Q)
 +\frac{8c_2C_0\,X\,L_\eta^2}Q . \tag{7.1}
$$
For a bound uniform in $Q$ at small $X$, count the starts
$x\le64Q$ separately. Strictness gives
$n\le16(6+\max(0,\log_2(Q/|\eta|)))$ for each such visit,
including time zero when it occurs. Step 1 fixes a single class
of $x$ modulo $Q$ for each $(n,J_n)$, with at most $64$
representatives in this range. Thus the first term of (7.1)
can be replaced by $O(L_\eta^2)$. For $0<\eta\le64Q$ this
recovers the upper estimate of L15327 (b) since $\eta+Q\le65Q$.
The argument also applies to negative targets.

## 8. Heads of both signs: clause (c)

**Proposition 8.1.** Let $w\ge1$ be an integer.

1. If $q>0$ then $S^+_q(-w)$ is empty.
2. Let $q<0$ and let $x$ reach $-w$ strictly at time $n$. Then
   exactly one site $m=x_g$ with $g<n$ is a gate, $m$ reaches
   $-w$ strictly at time $n-g\ge1$, and
   $$
    2^{1/16}\cdot3w<3m<Q .
   $$
3. Let $q<0$. For distinct gates $m,m'$ the sets $P_q(m)$ and
   $P_q(m')$ of positive integers whose orbits contain $m$,
   $m'$ are disjoint. For a gate $m\in S^+_q(-w)$,
   $S_q(m)\subset S^+_q(-w)$.
4. Let $q<0$. If no gate prime to $3$ lies in $S^+_q(-w)$, then
   every member of $S^+_q(-w)$ is $2^jm$ with $j\ge0$ and $m$ a
   gate divisible by $3$.

*Proof.* Item 1 is (1.1). For item 2, $x>0$ and $x_n<0$, so by
(1.1) the orbit contains exactly one gate $m=x_g$, with $g<n$.
By (1.6), item 1, $m$ reaches $-w$ strictly at time $n-g\ge1$,
so $m>2^{(n-g)/16}w\ge2^{1/16}w$, and $3m<Q$. For item 3, the
orbit of a positive integer contains at most one gate, and
$S_q(m)\subset S^+_q(-w)$ is (1.6), item 2. For item 4, a member
$x$ passes through a gate $m\in S^+_q(-w)$ by item 2. Then
$3\mid m$, and $x=2^jm$ by (1.2). $\square$

**Proof of clause (c).** Let $-w$ be a negative head. For $q>0$,
$S^+_q(-w)$ is empty and $\varpi(\{-w\})=0$. Let $q<0$. If
$\varpi(\{-w\})>0$ then $S^+_q(-w)$ is not empty, so
$2^{1/16}\cdot3w<Q$ by item 2.

Let $m_1,\dots,m_k$ be the gates prime to $3$ in $S^+_q(-w)$.
If $k=0$, item 4 puts $S^+_q(-w)$ in a finite union of sets
$\{2^jm\}$, of density $0$; so $\varpi(\{-w\})=0$. Let $k\ge1$
and $X\ge Q$. By L15327 (a) at least
$cX/(m_i+Q)>3cX/(4Q)$ integers in $(X/2,X]$ lie in
$S_q(m_i)$, as $m_i<Q/3$. By item 3 these sets are disjoint
subsets of $S^+_q(-w)$. So
$\#(S^+_q(-w)\cap(X/2,X])\ge3ckX/(4Q)$ for every $X\ge Q$, and
summing over the intervals $(Y/2^{l+1},Y/2^l]$ with
$Y/2^l\ge Q$ gives
$$
 \varpi(\{-w\})\ge\frac{3c}{2Q}\,k .
$$
The upper bound $\varpi(\{-w\})\le C_1C_0L_w^2/Q$ is (6.3) with
Proposition 7.1, and $L_{-w}=L_w$.

*The least offset.* A gate $m=1$ reaches no site strictly at a
time $n\ge1$, since that needs $1>2^{n/16}|\eta|$. For $Q<17$
prime to $6$ a gate has $3m<Q\le13$, so $m\in\{1,3\}$, and the
only gate prime to $3$ is $1$. So no negative head has positive
mass for $-17<q<0$. At $q=-17$ the gate $5$ has
$T_q(5)=-1$ and $5>2^{1/16}$, so $5\in S^+_q(-1)$; by (1.7),
item 3, $-1$ is a head, and $\varpi(\{-1\})\ge3c/34$. $\square$

## 9. Common factors: clause (d)

Let $g\ge1$ divide $Q$ and $r=q/g$. By (1.4) the orbit of $gx$
under $T_q$ is $g$ times the orbit of $x$ under $T_r$, with the
same parities, so with the same $J_i$ and $R_i$. Hence:

1. $\Lambda_q(gx)=g\,\Lambda_r(x)$, since the two tilted heights
   differ by the factor $g$. As $g$ is prime to $3$, $g\eta$ is
   a head of $T_q$ exactly when $\eta$ is a head of $T_r$.
2. $S^+_q(g\eta)=g\,S^+_r(\eta)$. The inclusion $\supset$ is
   clear. If $x_n=g\eta$ under $T_q$ then
   $\gcd(x,q)=\gcd(g\eta,q)$ is a multiple of $g$ by (1.4), so
   $x=gx'$, and $x'$ reaches $\eta$ strictly under $T_r$.
3. $Z^\circ_q(g\eta)=g\,Z^\circ_r(\eta)$ and
   $Z_q(g\eta)=g\,Z_r(\eta)$. The levels $64Q$ and $128Q$ are $g$
   times those of $r$, so $g\eta>64Q$ exactly when
   $\eta>64|r|$, the stop time of $gz$ under $T_q$ is that of
   $z$ under $T_r$, and $gz$ is slow exactly when $z$ is.
4. For a head $\eta$ of $T_r$, the set of positive integers with
   the label $g\eta$ under $T_q$ is $g$ times the set with the
   label $\eta$ under $T_r$, by items 1 and 2. So
   $\varpi_q(\{g\eta\})=\varpi_r(\{\eta\})/g$.

## 10. Invariant sets and orbits of classes: clause (e)

Let $\mathcal W_q$ be the set of integers $z>64Q$ prime to $3$
such that either $\Lambda(z)=z$, or $\Lambda(z)\le64Q$ and $z$ is
slow.

**Lemma 10.1.** $\mathcal W_q$ is the disjoint union of the
sets $Z_q(\eta)$ over the heads $\eta$, and $z\in Z_q(\eta)$
implies $\Lambda(z)=\eta$.

*Proof.* Let $\eta$ be a head and $z\in Z_q(\eta)$. Then
$z\in S^+_q(\eta)$, so $\Lambda(z)=\eta$ by (1.7), item 2. So
the sets are disjoint. If $\eta>64Q$ then $z=\eta=\Lambda(z)$.
If $\eta\le64Q$ then $\Lambda(z)=\eta\le64Q$ and $z$ is slow. In
both cases $z\in\mathcal W_q$. Conversely let
$z\in\mathcal W_q$ and $\eta=\Lambda(z)$, a head by (1.7), item
1. If $\eta=z$ then $Z_q(\eta)=\{z\}$. Otherwise $\eta\le64Q$,
$z\in S^+_q(\eta)$ by (1.7), item 2, and $z$ is slow, so
$z\in Z_q(\eta)$. $\square$

**Invariant sets.** Let $B$ be an invariant set of nonzero
integers, as in L14710. By L14710 (b) it has the natural density
$d(B)=\varpi(B)$ on the positive integers, and $\varpi$ is
carried by the heads by L14710 (a). So $d(B)$ is the sum of
$\varpi(\{\eta\})$ over the heads $\eta\in B$. A member of
$Z_q(\eta)$ has $\eta$ in its orbit, so it lies in $B$ exactly
when $\eta$ does. Summing (6.3) over the heads in $B$ and using
Lemma 10.1,
$$
 c_1\sum_{z\in B\cap\mathcal W_q}\frac1z\le d(B)\le
 C_1\sum_{z\in B\cap\mathcal W_q}\frac1z . \tag{10.1}
$$

**Orbits of classes.** Let $O$ be an orbit of classes modulo $Q$
under multiplication by $2$ and $3$. In a finite group the
semigroup generated by $2$ and $3$ is the group they generate,
so $O$ is closed under division by $2$ and $3$. By (1.1) the
classes satisfy $2T_qx\equiv x$ or $3x$. So the set $B_O$ of
nonzero integers with class in $O$ is invariant. It consists of
$|O|$ classes, so $d(B_O)=|O|/Q$. Hence
$$
 \sum_{\eta\ {\rm a\ head},\ \eta\bmod Q\in O}\varpi(\{\eta\})
 =\frac{|O|}Q,\qquad
 \frac{|O|}{C_1Q}\le
 \sum_{z\in\mathcal W_q,\ z\bmod Q\in O}\frac1z\le\frac{|O|}{c_1Q},
 \tag{10.2}
$$
by L14710 (b) and (10.1).

**The sum of $1/(|\eta|+Q)$.** Let $\eta$ be a head with
$\varpi(\{\eta\})>0$. If $\eta>64Q$ then
$\varpi(\{\eta\})\le C_1/\eta\le65C_1/(64(\eta+Q))$ by (6.3). If
$\eta\le64Q$ then $|\eta|\le64Q$, because a negative head of
positive mass has $3|\eta|<Q$ by clause (c). So
$1/Q\le65/(|\eta|+Q)$, and by (6.3) and Proposition 7.1, with
$L_\eta\le1+\log_2Q$,
$$
 \varpi(\{\eta\})\le\frac{C_2(1+\log_2Q)^2}{|\eta|+Q},\qquad
 C_2=65\,C_0C_1 .
$$
This bound holds in both cases, as $C_0\ge1$. For the lower
bound, summing L15327 (a) over the intervals
$(Y/2^{k+1},Y/2^k]$ with $Y/2^k\ge\eta$ gives
$d_-(S_q(\eta))\ge2c/(\eta+Q)$ for a positive head $\eta$, so
$\varpi(\{\eta\})\ge c/(\eta+Q)$ by (1.7), item 2; this is the
lower bound of L15327 (b). A negative head of positive mass has
$\varpi(\{\eta\})\ge3c/(2Q)\ge c/(|\eta|+Q)$ by clause (c). With
the first identity of (10.2), the sum over the heads $\eta$ of
positive mass with class in $O$ satisfies
$$
 \frac{|O|}{C_2\,Q\,(1+\log_2Q)^2}\le
 \sum_\eta\frac1{|\eta|+Q}\le\frac{|O|}{c\,Q} . \tag{10.3}
$$
For $q>0$ these are the positive heads with class in $O$.

## 11. Predecessors of a fixed point of the label: clause (f)

For a nonzero integer $y$ let $P^+_q(y)$ be the set of positive
integers whose orbit contains $y$. For $y>0$ this is the set
$P_q(y)$ of L15327.

**Lemma 11.1.** Let $y\ne0$ with $\Lambda(y)=y$. A positive
integer $x$ lies in $P^+_q(y)$ exactly when the orbit of
$\Lambda(x)$ contains $y$.

*Proof.* $\Lambda(x)$ is a site of $x$, so one direction is
clear. Let $x_n=y$ and $\Lambda(x)=x_t$. If $t>n$, then
$2^{t/16}|x_t|<2^{n/16}|x_n|$, because $t$ is the earliest
minimizing time. So $2^{(t-n)/16}|y_{t-n}|<|y|$, against
$\Lambda(y)=y$. So $t\le n$ and $y=T_q^{n-t}\Lambda(x)$.
$\square$

**Proof of clause (f).** Let $E$ be the set of integers whose
orbit contains $y$. By Lemma 11.1,
$P^+_q(y)=\{x>0:\Lambda(x)\in E\}$. By L14710 (a) the law of the
label converges in total variation to $\varpi$, which is carried
by the heads. So $P^+_q(y)$ has the natural density
$$
 d\bigl(P^+_q(y)\bigr)=\varpi(E)
 =\sum_{\eta\ {\rm a\ head},\ \eta\in E}\varpi(\{\eta\}) .
$$
Let $z\in\mathcal W_q$, in $Z_q(\eta)$ for the head
$\eta=\Lambda(z)$. By Lemma 11.1, $z\in P^+_q(y)$ exactly when
$\eta\in E$. Summing (6.3) over the heads in $E$,
$$
 c_1\sum_{z\in\mathcal W_q\cap P^+_q(y)}\frac1z\le
 d\bigl(P^+_q(y)\bigr)\le
 C_1\sum_{z\in\mathcal W_q\cap P^+_q(y)}\frac1z .
$$
By (1.7), item 3, this applies to $y=1$ and to $y=-1$ at every
offset. It applies to the member of least absolute value of a
cycle, which is fixed by the label because no site of the cycle
is smaller. $\square$
