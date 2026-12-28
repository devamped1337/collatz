---
name: theory/spine_potential/L14646_half_floor_count_by_high_residues/_proof
desc: |
  Bound the integers up to 2^m with many odd letters by the mass
  of one cell of high bits. Test each new minimum of an orbit at
  a horizon and a threshold that depend on its height, find a
  first failure within 28 tests, and count the starts behind it.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
created: 2026-12-24T09:52:30Z
updated: 2026-12-24T09:52:30Z
---

# theory/spine_potential/L14646_half_floor_count_by_high_residues/_proof

***

This page proves
[[theory/spine_potential/L14646_half_floor_count_by_high_residues/_index|L14646]].
It uses clause (2) of
[[theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index|L14538]],
which assumes the finite-place rational Subspace Theorem, and clause
(a) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]].
The scheme of sections 2 and 3 is that of
[[theory/spine_potential/L13537_guarded_count_horizon_171/_proof|the proof page of L13537]],
with a horizon for each cell. No step is taken from that page.

## Setting

$T$ is the shortcut map. For a positive integer $x$ let $a_q(x)$ be
the number of odd terms among $x,T(x),\ldots,T^{q-1}(x)$. All
logarithms are binary. Put
$$
 \lambda=\frac1{\log3},\quad d=\frac{47}{142},\quad
 t=\frac{\lambda(1-\lambda)}{\lambda^2+(1-\lambda)^2},\quad
 \Phi(b)=\frac{(\sqrt{t-d}-\sqrt{t-b})^2}{d}
 \quad(d\le b\le\tfrac25).
$$
Since $0.4358<t$, the square roots are real. $H_2$ is the binary
entropy, $\eta=1-H_2(\lambda)$, and
$\bar\alpha=1.584962500722>\log3$. Put $\sigma=\tfrac{93}{2500}$, so
$1-\sigma=\tfrac{2407}{2500}$.

## 1. Integers with many odd letters

**Lemma 1.1.** Let $\tfrac12\le p<\lambda$ and $d\le b\le\tfrac25$ be
fixed. For integers $m\to\infty$ and $q=\lfloor m/(1-b)\rfloor$,
$$
 \#\{1\le x\le2^m:\ a_q(x)\ge pq\}
   \le2^{\,m-(1-H_2(p)-\Phi(b))\,q+o(m)} .
$$

*Proof.* Put $\ell=q-m$. For large $m$, $\ell\ge1$, because
$b>0$. Also $q(1-b)\le m$, so $\ell\le bq$. Apply L14538 (2) with
$x_0=1$, $K=0$, word length $n=m+\ell=q$, and all $M=q$ positions
free. They form one interval. The bias is $p$. The clause takes the
unique $0\le v<2^q$ for which the parity word of $1+v$ starts with
the random word $w$, and it gives
$$
 \Pr(\lfloor v/2^m\rfloor=0)\le2^{-\ell+q\Phi(b)+o(m)} .        \tag{1.1}
$$

The event in (1.1) is $1\le1+v\le2^m$. The first $q$ parities
determine an integer modulo $2^q$, so distinct integers
$1\le x\le2^m\le2^q$ have distinct words of $q$ letters. A word with
$a$ ones has probability $p^a(1-p)^{q-a}$. This does not decrease in
$a$, because $p\ge\tfrac12$. So a word with $a\ge pq$ ones has
probability at least
$$
 p^{pq}(1-p)^{(1-p)q}=2^{-qH_2(p)} .
$$
The number of $x$ in the lemma times this bound is at most the left
side of (1.1). Since $-\ell=m-q$, the lemma follows. $\blacksquare$

## 2. The clock

A *head* is an odd integer $x$ of $h$ bits with $H/2<h\le H$. Its
*cell* is the integer $0\le c<10000$ with
$$
 v_c<\frac hH\le v_c+\frac1{20000},\qquad
 v_c=\frac12+\frac c{20000}.
$$

**The table.** The
[[theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/_index|evidence]]
holds two rationals $p_c$ and $b_c$ for each cell, with
$\tfrac12\le p_c<\lambda$ and $d\le b_c\le\tfrac25$. The densities
$p_c$ lie between $0.59258$ and $0.63058$, and the ratios $b_c$ are
among $0.331,0.332,\ldots,0.336$. Put $L_c=1/(1-b_c)$. The program
checks in every cell
$$
 v_c\,L_c\bigl(1-H_2(p_c)-\Phi(b_c)\bigr)>\sigma+10^{-7},       \tag{2.1}
$$
$$
 0<f_c<1,\qquad f_c=1-L_c(1-\bar\alpha\,p_c).                   \tag{2.2}
$$

Put $v_c'=(v_c+\tfrac1{20000})f_c+10^{-8}$ and
$\tau_c^\circ=L_c\,p_c\,(v_c+\tfrac1{20000})$. A cell is *last* when
$v_c'\le\tfrac12$. For every other cell let $c'$ be the cell with
$v_{c'}<v_c'\le v_{c'}+\tfrac1{20000}$. The program checks $c'<c$.
Define $n_c=1$ and $\tau_c=\tau_c^\circ$ for a last cell, and
otherwise
$$
 n_c=1+\max_{e\le c'}n_e,\qquad
 \tau_c=\tau_c^\circ+\max_{e\le c'}\tau_e .
$$
In exact rationals
$$
 \max_cn_c=28,\qquad \max_c\tau_c<15.6101<16 .                  \tag{2.3}
$$
A list of cells $c_1,\ldots,c_k$ is a *descent* when no $c_j$ with
$j<k$ is last and $c_{j+1}\le c_j'$ for $j<k$. By induction from the
end of the list, a descent has $k\le28$ and
$\sum_{j\le k}\tau_{c_j}^\circ<15.6101$.

**The test.** A head $x$ of $h$ bits in the cell $c$ has the horizon
$q=\lfloor L_ch\rfloor$. It *fails* when $a_q(x)\ge p_cq$.

**The heads of a start.** Let $x$ be counted by $N(H)$, with odd
terms $y_0,y_1,\ldots$. Put $x_1=x=y_0$. If the head $x_k=y_p$ does
not fail, let $y_r$ be the first odd term at or after the time $q$
of $x_k$. It is $r=p+a_q(x_k)$. Let $x_{k+1}$ be the least of
$y_0,\ldots,y_r$, taken at its first occurrence.
So each head is an odd term $y_p$ of $x$ with $y_i\ge y_p$ for
$i<p$.

**Lemma 2.1.** Let $H\ge3\cdot10^8$. The heads $x_1,\ldots,x_k$ that
are reached have more than $H/2$ bits, and their cells form a
descent. If $x_k=y_p$ then $p\le\sum_{j<k}\tau_{c_j}^\circ H$. A head
in a last cell fails.

*Proof.* By induction on $k$. The head $x_1$ has $H$ bits and $p=0$.
Let $x_k=y_p$ be reached, with $h$ bits in the cell $c=c_k$, and
suppose that it does not fail. Then
$$
 a_q(x_k)<p_cq\le p_cL_ch\le\tau_c^\circ H .
$$
So $r=p+a_q(x_k)<\sum_{j\le k}\tau_{c_j}^\circ H<16H$ by the
induction hypothesis and (2.3). Hence $y_0,\ldots,y_r$ are all at
least $2^{\lfloor H/2\rfloor}$, by the definition of $N(H)$. An odd
integer $u$ has $T(u)=\tfrac32u(1+\tfrac1{3u})$. Multiply over the
first $q$ steps from $x_k$:
$$
 T^q(x_k)=x_k\,\frac{3^{a_q(x_k)}}{2^q}
   \prod\Bigl(1+\frac1{3u}\Bigr),                               \tag{2.4}
$$
where $u$ runs over the odd terms before the time $q$. There are at
most $q\le2H$ of them, each at least $2^{\lfloor H/2\rfloor}$, so the
product is below $2$. The term $y_r$ is at most $T^q(x_k)$, because
only halvings lie between them. So $x_{k+1}\le T^q(x_k)$, and the
number $h'$ of bits of $x_{k+1}$ satisfies
$$
 h'<h+(\bar\alpha p_c-1)q+2\le h\,f_c+3\le v_c'H .
$$
The second inequality uses $q>L_ch-1$ and $0<1-\bar\alpha p_c<1$.
The third uses $h\le(v_c+\tfrac1{20000})H$ and $3\le10^{-8}H$. Since
$x_{k+1}\ge2^{\lfloor H/2\rfloor}$, it has $h'>H/2$ bits. So
$v_c'>\tfrac12$ and the cell $c$ is not last. The cell of $x_{k+1}$
is at most $c'$, so the list is still a descent. The index of
$x_{k+1}$ is at most $r$. $\blacksquare$

**Lemma 2.2.** For $H\ge3\cdot10^8$, some head $x_k$ with $k\le28$
fails. It has more than $H/2$ bits, and it is the odd term $y_p$ of
$x$ with $p<16H$ and $y_i\ge y_p$ for $i<p$.

*Proof.* If $x_1,\ldots,x_{28}$ were reached and none failed, then
$x_{29}$ would be reached. By Lemma 2.1 the cells of the 29 heads
would form a descent, against (2.3). The other properties are in
Lemma 2.1. $\blacksquare$

## 3. The count

Let $H$ be large and let $x$ be counted by $N(H)$. Take its first
failing head $w=y_p$ from Lemma 2.2, with $h>H/2$ bits in the cell
$c$.

**The values of $w$.** They satisfy $1\le w\le2^h$ and
$a_q(w)\ge p_cq$ with $q=\lfloor h/(1-b_c)\rfloor$. Only finitely
many pairs $(p_c,b_c)$ occur, and $h>H/2$. So Lemma 1.1 with $m=h$
applies uniformly, and for each $h$ the number of values is at most
$$
 2^{\,h-(1-H_2(p_c)-\Phi(b_c))\,q+o(H)}
   \le2^{\,h-(\sigma+10^{-7})H+o(H)}\le2^{\,h-\sigma H}
$$
for large $H$. The first inequality uses $q>L_ch-1$, $h>v_cH$ and
(2.1).

**The starts behind $w$.** Put $M=2^{h-1}$. Then $y_i\ge w\ge M$ for
$i<p$, and $p<16H\le M$ for large $H$. By clause (a) of L13528, at
most $2+2^{H-1}p/M=2+2^{H-h}p$ odd starts of $H$ bits have $y_p=w$
and $y_i\ge M$ for all $i<p$.

**The sum.** Add over $H/2<h\le H$ and $0\le p<16H$:
$$
 N(H)\le\sum_h\sum_p2^{h-\sigma H}\bigl(2+2^{H-h}p\bigr)
 \le64H\,2^{(1-\sigma)H}+128H^3\,2^{(1-\sigma)H} .
$$
The first part uses $\sum_{h\le H}2^h<2^{H+1}$, and the second
$\sum_{p<16H}p\le128H^2$ and at most $H$ values of $h$. This is the
claim for large $H$. The finitely many smaller $H$ are covered by
enlarging $C$. The threshold comes from L14538 (2) and is not
effective. $\blacksquare$

## 4. The limit of this join

Let $\nu$ be the positive root of
$$
 d(1-t)\nu^2+\bigl(1-d(1+\eta)\bigr)\nu-\eta=0 ,                \tag{4.1}
$$
as in L14538 (3). No table, with any number of cells,
gives $\sigma\ge\nu/2$ in the argument above. The proof follows.

**The saving per bit.** For $\tfrac12\le p<\lambda$ and
$d\le b\le\tfrac25$ put $g(p,b)=(1-H_2(p)-\Phi(b))/(1-b)$. Since
$H_2$ decreases on $[\tfrac12,1]$, it follows that
$g(p,b)<(\eta-\Phi(b))/(1-b)$. The right side is at most $\nu$. To
see this put $U=t-d$ and $w=\sqrt U-\sqrt{t-b}$. Then
$\Phi(b)=w^2/d$ and $1-b=1-t+(\sqrt U-w)^2=1-d-2\sqrt U\,w+w^2$, so
$$
 \nu(1-b)+\Phi(b)-\eta
 =\Bigl(\nu+\frac1d\Bigr)w^2-2\nu\sqrt U\,w+\nu(1-d)-\eta .
$$
The minimum of this quadratic in $w$ is
$$
 \nu(1-d)-\eta-\frac{d\nu^2U}{1+d\nu} .
$$
Multiply by $1+d\nu$ and put $U=t-d$. The result is the left side of
(4.1), so the minimum is zero. Hence $g(p,b)<\nu$.

**The first cell.** The condition (2.2) forces $\bar\alpha p_c<1$, so
$p_c<\lambda$: without it the height bound of Lemma 2.1 gives no
smaller head. The cell with $v_c=\tfrac12$ satisfies (2.1) only if
$\tfrac12g(p_c,b_c)>\sigma$, so $\sigma<\nu/2$. This does not depend
on the width of the cells.

The program encloses $\nu$ between $0.07508868$ and $0.07508869$. So
every exponent $1-\sigma$ that the argument gives exceeds
$1-\nu/2>0.962455655$. The table here gives $0.9628$. This limits
the argument. It is no lower bound for $N(H)$.
