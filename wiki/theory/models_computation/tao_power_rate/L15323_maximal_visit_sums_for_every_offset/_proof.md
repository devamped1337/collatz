---
name: theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof
desc: |
  Follow the proof of L15073 step by step for T_q. The image
  count and the residue sum come from L15322; the other steps
  change only by factors |q|, the predecessor class 2q mod 3
  and the signs of orbits.
tags: []
sources: []
created: 2026-12-25T23:18:13Z
updated: 2026-12-25T23:43:44Z
---

# theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_proof

***

For [[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]].
The argument is that of
[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_proof|the proof of L15073]],
written out for $T_q$. It uses clauses (b) and (c) of
[[theory/g2_divergence/L15322_translated_images_for_every_offset/_index|L15322]],
hence the statement of L15072 and the residue estimate T1, and
the walk estimate `walk_averaging` (a) in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`.

**What changes for $T_q$.** Two steps of the proof of L15073 use
more than the growth of orbits: the image count of L15072 and
the residue estimate T1. Both are stated for $T$, and L15322
carries both to $T_q$ by the class translation, with a factor
$|q|$. Every other step uses only the affine identity and the
product formula of an orbit. These hold for $T_q$ with the
correction $q/3$ in place of $1/3$. Three further changes occur:
the odd predecessor of $y$ exists on the class $2q$ modulo $3$
rather than $2$; positive orbits can turn negative when $q<0$
(Section 1); and the lower bound for $x/(Rz)$ in Section 5 is
trivial when $q<0$. No step of the proof of L15073 uses anything
else special to $q=1$.

Throughout, the constants implied by $\ll$ and $O(\cdot)$ may
depend on $q$, and they are ineffective through L15072. Put
$\theta=\log_23$ and $g=0.093689=1-0.906311$. For a start $x$
write $x_i=T_q^ix$, $J_i=J_i(x)$ and $R_i=2^i3^{-J_i}$.

## 1. Signs and identities

**(1.1) Reflection.** $T_q(-x)=-T_{-q}(x)$: for even $x$ both
sides are $-x/2$, and for odd $x$ both are $-(3x-q)/2$. Hence
$T_q^i(-x)=-T_{-q}^ix$ for all $i$.

**(1.2) Signs of orbits.** Since $3\nmid q$, $3x+q\ne0$, so
$T_q$ sends no nonzero integer to $0$. For $q>0$ it maps positive
integers to positive integers. For $q<0$ it maps negative
integers to negative integers, by (1.1), and a positive $x$ to a
nonpositive integer only when $x$ is odd and $3x<|q|$; the image
is then in $(q/2,0)$. So for $q<0$ a positive orbit either stays
positive or, at its first negative site, takes a value of
absolute value below $|q|/2$ and stays negative from then on.

**(1.3) Reduction of (a).** Write
$N_q(X,m)=\#\{1\le x\le X:x_i\ge m\text{ for all }i\ge0\}$. Let
$m>|q|/2$. A positive start whose orbit keeps $|x_i|\ge m$ stays
positive by (1.2), so it is counted by $N_q(X,m)$. For a negative
start $-x$, (1.1) gives $|T_q^i(-x)|=|T_{-q}^ix|$, so the same
remark for $-q$ counts it in $N_{-q}(X,m)$. For $m\le|q|/2$ the
count in (a) is at most $2X\le2(|q|/2)^gXm^{-g}$. So (a) follows
from $N_q(X,m)\ll Xm^{-g}$ for every $q$, which Section 4 proves.

**(1.4) Affine identity.** For every start,
$$
 R_ix_i=x+\frac q3\sum_{j<i,\ x_j\ {\rm odd}}R_j .
$$
An even step doubles $R$ and halves the site. An odd step
multiplies $R$ by $2/3$ and sends $x_j$ to $(3x_j+q)/2$, which
adds $qR_j/3$ to the product.

**(1.5) Product formula.** If $x_0,\dots,x_i$ are positive then
$$
 R_ix_i=x\prod_{j<i,\ x_j\ {\rm odd}}\Bigl(1+\frac q{3x_j}\Bigr),
$$
and each factor equals $2x_{j+1}/(3x_j)>0$.

**(1.6) Parity words.** For $n\ge0$ the parities of
$x_0,\dots,x_{n-1}$ depend only on $x$ modulo $2^n$, and each word
of length $n$ belongs to exactly one class modulo $2^n$. Indeed
if $x\equiv x'\pmod{2^n}$ with $n\ge1$, the parities agree and
$T_qx-T_qx'$ is $(x-x')/2$ or $3(x-x')/2$, hence divisible by
$2^{n-1}$. Conversely if the words agree, then by induction
$T_qx\equiv T_qx'\pmod{2^{n-1}}$, and $x-x'$ is $2(T_qx-T_qx')$
or $2(T_qx-T_qx')/3$, hence divisible by $2^n$. So the map from
classes to words is one-to-one between two sets of $2^n$
elements.

**(1.7) Inputs.** By L15322 (b) there are $k$, $s<1-g$ and
$L_0$ such that for $L\ge L_0$ every interval of $2^L$
consecutive integers carries at most $|q|2^{sL}$ distinct pairs
$(x_{kL},J_{kL})$. By L15322 (c) the residue sum on intervals
holds for $T_q$ with error $\ll_BDt^{-B}+|q|2^t$.

## 2. A finite test on every interval

Fix $e$ with $0<e<\min(1/4,1-g-s)$.

**Lemma 2.1.** In every interval of $2^L$ consecutive integers,
$O(2^{(1-g)L})$ starts satisfy $R_i\le2^{eL}$ for all $i\le kL$.

*Proof.* Let $L\ge L_0$ and group these starts by the pair
$(x_{kL},J_{kL})=(y,j)$. By (1.4),
$x=Ry-(q/3)\sum_{i<kL,\ x_i\ {\rm odd}}R_i$ with $R=2^{kL}3^{-j}$
fixed by the group, and the sum lies in $[0,kL2^{eL}]$. So the
starts of one group lie in an interval of length
$|q|kL2^{eL}/3$, and there are at most $1+|q|kL2^{eL}/3$ of
them. There are at most $|q|2^{sL}$ groups, so the total is
$O(L2^{(s+e)L})=O(2^{(1-g)L})$, since $s+e<1-g$. For $L<L_0$ the
count is at most $2^{L_0}$. $\square$

**Lemma 2.2.** Let $w_0,\dots,w_N$ be consecutive sites of one
orbit, pairwise distinct. Every interval of $Y\ge1$ consecutive
integers contains $O(Y^{1-g})$ of them, uniformly in $N$. Hence
$\sum1/|w_j|$ over the nonzero $w_j$ is $O(1)$, uniformly.

*Proof.* For $Y\ge2$ put $L=\lceil\log_2Y\rceil$; the interval
lies in an interval of $2^L$ consecutive integers. The sites
$w_j$ with $j\le N-kL$ have pairwise distinct images $w_{j+kL}$,
hence pairwise distinct pairs at date $kL$. For $L\ge L_0$ at most
$|q|2^{sL}\ll Y^s$ of them lie in the interval. The remaining
sites number at most $kL\ll1+\log Y$. Since $s<1-g$ the total is
$O(Y^{1-g})$. The intervals $[2^l,2^{l+1})$ and
$(-2^{l+1},-2^l]$ thus contain $O(2^{(1-g)l})$ sites, which
contribute $O(2^{-gl})$ to the reciprocal sum. $\square$

## 3. Record cells

Fix $a$ with $0<a<\min(e/k,1/16)$ and put $D_i=\log_2R_i-ai$
and $C_a=1/(3(2^a-1))$. For an integer $z\ge1$ and integers
$t,j\ge0$ let $A_z(t,j)$ be the set of starts $x\ge1$ with
$x_t=z$, $J_t=j$ and $D_t>D_i$ for $0\le i<t$; thus
$A_z(0,0)=\{z\}$. Put $R=R(t,j)=2^t3^{-j}$ and
$\mathcal L_z(t,j)=\#A_z(t,j)/R$. Every member of $A_z(t,j)$ has
a positive orbit through date $t$, by (1.2) when $q>0$, and for
$q<0$ because $x_t=z>0$.

**Lemma 3.1.** If $A_z(t,j)$ is nonempty then $R\ge2^{at}$, and
every member satisfies $|x-Rz|\le|q|C_aR$. If moreover
$z\ge2|q|C_a$, then $x\ge Rz/2$.

*Proof.* $D_t\ge D_0=0$ gives $R\ge2^{at}$, and $D_t>D_i$ for
$i<t$ gives
$R_i<R\,2^{-a(t-i)}$. By (1.4),
$|x-Rz|=(|q|/3)\sum_{i<t,\ x_i\ {\rm odd}}R_i
\le(|q|/3)R\sum_{n\ge1}2^{-an}=|q|C_aR$. $\square$

**Lemma 3.2.** For each class $b$ modulo $3$,
$$
 \sum_{x\in A_z(t,j)}(3\mathbf 1_{\{x\equiv b\bmod3\}}-1)
 =O\bigl(R(1+t)^{-4}\bigr),
$$
uniformly in $z$ and $j$.

*Proof.* The sum is zero when $A_z(t,j)$ is empty, so let the
cell be nonempty; then $R\ge2^{at}\ge1$ by Lemma 3.1. Let
$\mathcal I$ be the set of integers $x\ge1$ with
$|x-Rz|\le|q|C_aR$, an interval of $D\le(2|q|C_a+1)R$ positive
integers, using $R\ge1$. Fix $t_0\ge8/a$. For $t<t_0$ the sum is
at most $2\#A_z(t,j)\le2D\ll R(1+t)^{-4}$ in absolute value. Let
$t\ge t_0$ and
$r=\lfloor at/4\rfloor$, so $r\ge1$ and $2r<t$. Let $A'$ be the
set of $x\in\mathcal I$ with $x_t=z$, $J_t=j$ and $D_t>D_i$ for
$r\le i<t$. By Lemma 3.1, $A_z(t,j)\subseteq A'$.

For $x\in\mathcal I$ membership in $A'$ depends only on
$(x_r,J_r)$: $x_t=T_q^{t-r}x_r$, $J_t=J_r+J_{t-r}(x_r)$, and for
$i\ge r$, $D_t-D_i=D_{t-r}(x_r)-D_{i-r}(x_r)$. By L15322 (c) with
date $r$ and $B=4$,
$$
 \Bigl|\sum_{x\in A'}(3\mathbf 1_{\{x\equiv b\bmod3\}}-1)\Bigr|
 \ll Dr^{-4}+|q|2^r\ll Rt^{-4}+2^{at/4}.
$$
A member of $A'\setminus A_z(t,j)$ has $D_i\ge D_t$ for some
$i<r$, and $D_t>D_{2r}$ since $r\le2r<t$. So $D_i>D_{2r}$, that
is, $(2r-i)-\theta(J_{2r}-J_i)<a(2r-i)$. More than the fraction
$(1-a)/\theta>15/(16\theta)>0.59$ of the steps
$i,\dots,2r-1$ are then odd. By (1.6) the parities of
$x_0,\dots,x_{2r-1}$ run once through all words of length $2r$ on
each complete block of $2^{2r}$ consecutive integers. For fixed
$i<r$, Hoeffding's inequality bounds the proportion of words with
this property by $\exp(-2(0.09)^2(2r-i))\le e^{-cr}$ with
$c=0.0162$, and there are $r$ values of $i$. Hence
$$
 \#(A'\setminus A_z(t,j))\le Dre^{-cr}+2^{2r},
$$
counting the complete blocks of $\mathcal I$ and one incomplete
block. Each such member changes the sum by at most $2$. Finally
$R\ge2^{at}$ and $r\ge at/4-1$ give $Dre^{-cr}\ll Rt^{-4}$,
$2^{2r}\le2^{at/2}\le R2^{-at/2}$ and
$2^{at/4}\le R2^{-3at/4}$, all $O(R(1+t)^{-4})$. $\square$

**Lemma 3.3.** With $\mathcal L_z(t,-1)=0$,
$$
 \mathcal L_z(t+1,j)\le\tfrac12\mathcal L_z(t,j)
 +\tfrac12\mathcal L_z(t,j-1)+E_z(t+1,j),
$$
where $0\le E_z(t+1,j)\le C(1+t)^{-4}$, and $E_z(t+1,j)=0$ when
$A_z(t+1,j)$ is empty.

*Proof.* Let $x\in A_z(t+1,j)$ and $x'=T_qx$. The orbit is
positive through date $t+1$, so $x'\ge1$. Also $x'_t=z$,
$J_t(x')=j-[x\text{ odd}]$, and
$D_i(x')=D_{i+1}(x)-D_1(x)$, so $D_t(x')>D_i(x')$ for $i<t$.
Thus $x'\in A_z(t,j-[x\text{ odd}])$. If $x$ is even then
$x=2x'$. If $x$ is odd then $x=(2x'-q)/3$, which requires
$2x'\equiv q$, that is, $x'\equiv2q\pmod3$. Each $x'$ has at most
one predecessor of each parity, so
$$
 \#A_z(t+1,j)\le\#A_z(t,j)
 +\#\{x'\in A_z(t,j-1):x'\equiv2q\bmod3\}.
$$
Divide by $R(t+1,j)=2R(t,j)=\tfrac23R(t,j-1)$. The second term
becomes $\tfrac12\mathcal L_z(t,j-1)$ plus
$\tfrac12R(t,j-1)^{-1}\sum_{x'\in A_z(t,j-1)}(3\mathbf
1_{\{x'\equiv2q\bmod3\}}-1)$, which is $O((1+t)^{-4})$ by Lemma
3.2. Let $E_z(t+1,j)$ be its positive part, replaced by $0$ when
$A_z(t+1,j)$ is empty; the inequality then holds trivially.
$\square$

**Lemma 3.4.** Uniformly in $z$, $\sum_j\mathcal L_z(t,j)\ll1$
for every $t$, and for every real $u$
$$
 \sum_{u\le t-\theta j<u+1}\mathcal L_z(t,j)\ll1 .
$$

*Proof.* Put $E_z(0,0)=1$, $E_z(0,j)=0$ for $j\ne0$, and
$p(n,l)=2^{-n}\binom nl$. Since $p(n+1,l)=(p(n,l)+p(n,l-1))/2$,
induction on $t$ with Lemma 3.3 gives
$$
 \mathcal L_z(t,j)\le\sum_{t'\le t}\sum_{j'}E_z(t',j')\,p(t-t',j-j') .
$$
A nonempty cell at date $t'$ has $j'\le t'$, so row $t'\ge1$ of
$E_z$ has at most $t'+1$ nonzero entries, each at most
$Ct'^{-4}$. The total mass $M=\sum E_z$ is therefore at most
$1+C\sum_{t'\ge1}(t'+1)t'^{-4}$, independent of $z$. Each row of
$p$ has mass one, which gives the first bound. By
`walk_averaging` (a), applied to the walk $-n+\theta l_n$ with
increments $-1$ and $\theta-1$, the mass of $p$ in each strip
$v\le n-\theta l<v+1$ is bounded uniformly in $v$. A shift by
$(t',j')$ moves a unit strip to a unit strip, so the convolution
has strip mass $O(M)$. $\square$

**Lemma 3.5.** Uniformly in $z\ge1$ and $X\ge1$,
$$
 \#\Bigl([1,X]\cap\bigcup_{t,j}A_z(t,j)\Bigr)\ll X/z .
$$

*Proof.* If $z<2|q|C_a$ the count is at most
$X\le2|q|C_aX/z$. Let $z\ge2|q|C_a$. By Lemma 3.1 a member
$x\le X$ of a nonempty cell has $1\le R\le2x/z\le2X/z$. Group the
cells by $v=\lfloor t-\theta j\rfloor=\lfloor\log_2R\rfloor$, an
integer in $[0,\log_2(2X/z)]$. The cells with a given $v$ have
$R<2^{v+1}$ and total $\mathcal L$-mass $O(1)$ by Lemma 3.4, so
they hold $O(2^v)$ starts. Summing over $v$ gives $O(X/z)$.
$\square$

## 4. The density bound

By (1.3) it suffices to bound $N_q(X,m)$. Put
$m_1=\max(2|q|C_a,\,2|q|/(3a\ln2))$. For $m<m_1$,
$N_q(X,m)\le X\le m_1^gXm^{-g}$. Let $m\ge m_1$ and let
$1\le x\le X$ have $x_i\ge m$ for all $i$. By (1.5),
$$
 R_i=\frac x{x_i}\prod_{j<i,\ x_j\ {\rm odd}}\Bigl(1+\frac q{3x_j}\Bigr)
 \le\frac xm\Bigl(1+\frac{|q|}{3m}\Bigr)^i ,
$$
so $D_i\le\log_2(x/m)+i(|q|/(3m\ln2)-a)\le\log_2(x/m)-ai/2$.
Thus $D_i\to-\infty$ and $D$ attains its maximum. Let $\tau$ be
the first index where it does and $z=x_\tau$. Then $z\ge m$,
$x\in A_z(\tau,J_\tau)$, and $D_i(z)=D_{\tau+i}(x)-D_\tau(x)\le0$
for all $i\ge0$.

Let $\mathcal Z$ be the set of $z\ge m$ with $D_i(z)\le0$ for all
$i$. A member of $\mathcal Z\cap[2^L,2^{L+1})$ has
$R_i(z)\le2^{ai}\le2^{akL}\le2^{eL}$ for $i\le kL$, since
$ak<e$. By Lemma 2.1 there are $O(2^{(1-g)L})$ of them, and by
Lemma 3.5 each accounts for $O(X2^{-L})$ starts $x\le X$, as
$z\ge m\ge2|q|C_a$. Summing over $L\ge\lfloor\log_2m\rfloor$,
$$
 N_q(X,m)\ll X\sum_{L\ge\log_2m-1}2^{-gL}\ll Xm^{-g}. \qquad\square
$$

## 5. Visits

Let $y\ge1$, $x\in P(y)$ and $n=t_y(x)$. The sites
$x_0,\dots,x_n$ are positive, by (1.2) when $q<0$, since
$x_n=y>0$. They are pairwise distinct: if $x_i=x_l$ with
$i<l\le n$, the orbit is periodic from date $i$, and
$y=x_{n-(l-i)}$ with $i\le n-(l-i)<n$ is an earlier visit. Let
$\tau$ be the first index in $[0,n]$ where
$\max_{0\le i\le n}D_i$ is attained, $z=x_\tau$ and $r=n-\tau$.
Then $x\in A_z(\tau,J_\tau)$, $t_y(z)=r$ and $D_i(z)\le0$ for
$0\le i\le r$. Write $z\leadsto y$ when $z\ge1$, $r=t_y(z)$ is
finite and $D_i(z)\le0$ for $0\le i\le r$. Each such $z$ lies in
$P(y)$, so $z\ge m_y$.

**Lemma 5.1.** $W(y)\ll\sum_{z\leadsto y}1/z$.

*Proof.* Every $x\in P(y)$ lies in a record cell of some
$z\leadsto y$, so Lemma 3.5 bounds the first term of $W(y)$. For
the second fix $n$. A start $x$ with $t_y(x)=n$ lies in
$A_z(t,j)$ for some $z\leadsto y$, $t=n-t_y(z)$ and some $j$. Let
$F$ be the subset of that cell assigned to this cut with first visit
to $y$ at $n$. Put $R=R(t,j)$. By (1.5), for $x\in F$ we have
$$
 \frac x{Rz}=\prod_{i<t,\ x_i\ {\rm odd}}\Bigl(1+\frac q{3x_i}\Bigr)^{-1}.
$$
For $q<0$ every factor is at least $1$. For $q>0$ the product is
at least $\exp(-(q/3)\sum_{i<t}1/x_i)$, and the sites
$x_0,\dots,x_t$ are distinct, so Lemma 2.2 bounds it below by a
positive constant. Hence
$$
 \sum_{x\in F}\frac1x\ll\frac{\#F}{Rz}
   \le\frac{\#A_z(t,j)}{Rz}=\frac{\mathcal L_z(t,j)}z .
$$
Only the cardinality may be enlarged to the whole record cell here.
For each $z\leadsto y$ only the row $t=n-t_y(z)$ enters. Summing
over $j$ by Lemma 3.4 and then over $z$ proves the claim. $\square$

**Lemma 5.2.** $\sum_{z\leadsto y}1/z\ll m_y^{-g}$.

*Proof.* Take $z\leadsto y$ in $[Z,2Z)$, $Z=2^L$, $2Z>m_y$. If
$r=t_y(z)\ge kL$ then $R_i(z)\le2^{ai}\le2^{eL}$ for $i\le kL$, and
Lemma 2.1 leaves $O(Z^{1-g})$ such $z$, which contribute
$O(Z^{-g})$. If $r<kL$, fix $r$ and $j=J_r(z)$. By (1.4) at $z$,
$R_ry=z+(q/3)\sum_{i<r,\ z_i\ {\rm odd}}R_i(z)$ with
$R_i(z)\le2^{ai}$, so $|R_ry-z|\le|q|C_a2^{ar}$, and
$ar<akL<eL\le L/4$. Given $(r,j)$, $z$ thus lies in an interval of
length $2|q|C_aZ^{1/4}$, and at most $(1+kL)^2$ pairs $(r,j)$
occur. These $z$ number $O((1+L)^2Z^{1/4})$ and contribute
$O((1+L)^2Z^{-3/4})$. Summing over $L\ge\lfloor\log_2m_y\rfloor$
gives $O(m_y^{-g})$. $\square$

**Lemma 5.3.** For an interval $I$ of $Y$ consecutive positive
integers, $\sum_{y\in I}\sum_{z\leadsto y}1/z\ll Y^{1-g}$.

*Proof.* Exchange the sums and take $z\in[Z,2Z)$, $Z=2^L$. If
$z\leadsto y$ with $t_y(z)\ge kL$, then $z$ is one of the
$O(Z^{1-g})$ starts of Lemma 2.1, which depend on $z$ alone, and
$y$ is a site of the orbit of $z$. The distinct sites of an orbit
are the sites of its longest initial segment without repetition,
so Lemma 2.2, applied to every finite initial segment, leaves
$O(Y^{1-g})$ of them in $I$. These pairs contribute
$O(Z^{1-g}Y^{1-g}/Z)=O(Z^{-g}Y^{1-g})$. If $t_y(z)=r<kL$, fix $r$
and $j$. As in Lemma 5.2, $|R_ry-z|\le|q|C_aZ^{1/4}$ with
$R_r=2^r3^{-j}\le2^{ar}\le Z^{1/4}$. As $y$ runs over $I$, $z$
lies in an interval of length $R_rY+2|q|C_aZ^{1/4}\ll YZ^{1/4}$
and in $[Z,2Z)$, and each $z$ gives the single target $y=z_r$.
So these pairs number $O(\min(Z,YZ^{1/4}))$ and contribute
$O(\min(1,YZ^{-3/4}))$, or $O((1+L)^2\min(1,YZ^{-3/4}))$ over all
pairs $(r,j)$. Summing over $L\ge0$, the first part is
$O(Y^{1-g})$; the second is $O((1+\log Y)^3)$ for
$L\le\tfrac43\log_2Y$ and $O((1+\log Y)^2)$ beyond. $\square$

**Conclusion.** Lemmas 5.1 and 5.2 give $W(y)\ll m_y^{-g}$, and
Lemmas 5.1 and 5.3 give $\sum_{y\in I}W(y)\ll Y^{1-g}$. Applying
the latter to $[\max(Y,2^l),2^{l+1})$ for
$l\ge\lfloor\log_2Y\rfloor$ and dividing by $y\ge2^l$ gives
$\sum_{y\ge Y}W(y)/y\ll\sum_l2^{-gl}\ll Y^{-g}$. $\square$

## 6. Starts that never fall below themselves

Let $y\ge1$ with $y_i=T_q^iy\ge y$ for all $i\ge0$. The orbit is
positive, and by (1.5)
$$
 R_i(y)=\frac y{y_i}\prod_{j<i,\ y_j\ {\rm odd}}\Bigl(1+\frac q{3y_j}\Bigr)
 \le\Bigl(1+\frac{|q|}{3y}\Bigr)^i ,
$$
since $y\le y_i$ and each factor is positive and at most
$1+|q|/(3y)$. Let $y\in[2^L,2^{L+1})$. For $i\le kL$ this gives
$\log_2R_i(y)\le kL|q|/(3\cdot2^L\ln2)$, which is at most $eL$
once $2^L\ge k|q|/(3e\ln2)$. For such $L$, Lemma 2.1 leaves
$O(2^{(1-g)L})$ such $y$ in $[2^L,2^{L+1})$. The finitely many
smaller $L$ contribute $O(1)$. Summing over
$L\le\log_2M$ gives the bound $O(M^{1-g})$ of (c).

**Cycles.** By (1.2) and (1.1) an orbit changes sign at most
once and never reaches $0$ from a nonzero start, so every cycle
other than $\{0\}$ consists of integers of one sign. The least
member of a cycle of positive integers never falls below itself,
and distinct cycles have distinct least members. So $T_q$ has
$O(M^{1-g})$ cycles with a member in $[1,M]$. By (1.1) the
cycles of negative integers of $T_q$ are the reflections of the
positive cycles of $T_{-q}$, and the same bound for $-q$ counts
those with a member in $[-M,-1]$. $\square$
