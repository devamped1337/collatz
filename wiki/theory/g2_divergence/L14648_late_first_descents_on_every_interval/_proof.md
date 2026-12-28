---
name: theory/g2_divergence/L14648_late_first_descents_on_every_interval/_proof
desc: |
  A start that does not fall below itself in q steps gains at
  least its start in size, so it has many odd terms. L13533 (c)
  with L13609 (e) and the certificate of L13632 counts those starts
  on every interval of 2^h integers.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
created: 2026-12-24T09:58:48Z
updated: 2026-12-26T02:22:02Z
---

# theory/g2_divergence/L14648_late_first_descents_on_every_interval/_proof

***

This page proves
[[theory/g2_divergence/L14648_late_first_descents_on_every_interval/_index|L14648]].
Put $\lambda=\log_32$ and
$$
 L=\frac{44}{25},\qquad p_0=\frac{15773}{25000},\qquad
 \overline R=\frac{523769205109}{10^{12}},\qquad e=10^{-6},
$$
$$
 \nu=L(\overline R+e)=\frac{5761472256199}{6250000000000}
     =0.92183556099184 .
$$
For a positive integer $x$ let $a_q(x)$ be the number of odd terms
among $x,Tx,\dots,T^{q-1}x$.

## 1. A late descent has many odd terms

**Lemma 1.** Let $q\ge39566$ and $x\ge q$ be integers with $D(x)>q$.
Then $a_q(x)\ge p_0q$.

*Proof.* Write $x_j=T^jx$. Since $D(x)>q$, every $x_j$ with
$0\le j\le q$ is at least $x$. For odd $u$,
$T(u)=\tfrac32u\,(1+\tfrac1{3u})$. So with $a=a_q(x)$,
$$
 x\le x_q=x\,\frac{3^a}{2^q}\prod_{u}\Bigl(1+\frac1{3u}\Bigr),
$$
where $u$ runs over the $a$ odd terms among $x_0,\dots,x_{q-1}$. Each
such $u$ is at least $x\ge q$ and $a\le q$, so the product is at most
$(1+\tfrac1{3q})^q<\exp(1/3)$. Since $\exp(1)<2.744=(7/5)^3$,
it follows that $\exp(1/3)<\tfrac75$ and
$$
 7\cdot3^a>5\cdot2^q .
$$
Raise this to the power $100$ and use $(7/5)^{100}<3^{31}$:
$3^{100a+31}>2^{100q}$, so $a>\lambda q-\tfrac{31}{100}$. From
$2^{485}>3^{306}$ it follows that $\lambda>\tfrac{306}{485}$, and
$$
 \frac{306}{485}-p_0=\frac{95}{12125000} .
$$
At $q\ge39566$ this gives $q(\tfrac{306}{485}-p_0)\ge\tfrac{31}{100}$,
so $a>\tfrac{306}{485}q-\tfrac{31}{100}\ge p_0q$. $\square$

## 2. The count of starts with many odd terms

**Lemma 2.** There is $h_1$, not effective, such that for every
$h\ge h_1$, with $q=\lfloor Lh\rfloor$, every set $I$ of $2^h$
consecutive integers has at most $2^{\nu h}$ members $n$ with
$a_q(n)\ge p_0q$.

*Proof.* Lemmas 1.1 and 1.2 of the proof of
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
give finite block lengths $b_2$ and $b_3$ for its menus
$\mathcal Z_2$, $\mathcal Y_3$ and $\mathcal K$, at which every moment
rate of the menus is below its certified bound. Apply clause (c) of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
with these block lengths and menus, the horizon $L$ and the slack $e$,
with the base-3 branches added by clause (e) of
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]].
For every large $h$ and every set $I$ of $2^h$ consecutive integers,
at most $2^{q(R_L^{\mathrm{dual}}(p_0)+e)}$ members $n$ of $I$ have
$a_q(n)\ge p_0q$.

Each moment rate enters $R_L^{\mathrm{dual}}$ through a minimum, and
the rate does not decrease when a branch of the minimum grows. So
$R_L^{\mathrm{dual}}(p_0)$ is at most the value computed with the
certified bounds in place of the moment rates. The certificate of
Proposition 2.1 of L13632 bounds that value by $\overline R$. Since
$q\le Lh$ and $\overline R+e>0$, the count is at most
$2^{Lh(\overline R+e)}=2^{\nu h}$. $\square$

The proof of L13632 uses this count on $[0,2^h)$ only. Clause (c) of
L13533 holds on every set of $2^h$ consecutive integers, and so does
Lemma 2.

## 3. Proof of the claim

Let $I$ be a set of $2^h$ consecutive positive integers, with
$q=\lfloor Lh\rfloor$, $h\ge h_1$ and $q\ge39566$. Since $D(x)$ is an
integer or infinite, $D(x)>Lh$ gives $D(x)>q$.

* At most $q$ members of $I$ are below $q$.
* A member $x\ge q$ with $D(x)>q$ has $a_q(x)\ge p_0q$ by Lemma 1. By
  Lemma 2 there are at most $2^{\nu h}$ of them.

So the count is at most $q+2^{\nu h}\le\tfrac{44}{25}h+2^{\nu h}$. Since
$\nu<0.92183557$, there is $h_2$ such that this is at most
$2^{0.92183557\,h}$ for every $h\ge h_2$. Take $h_0\ge\max(h_1,h_2)$
with $\lfloor Lh_0\rfloor\ge39566$. $\blacksquare$
