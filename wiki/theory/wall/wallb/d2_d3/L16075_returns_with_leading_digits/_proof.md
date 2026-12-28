---
name: theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/_proof
desc: |
  Reserve short pieces to return modulo a fixed integer.
  Choose the number of odd steps to preserve the leading
  pattern. On a contracting chain, fix the hop lengths
  while the final return piece is still unspecified.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/_proof

***

We prove [L16075](_index.md) using the two branches,
elementary congruences, and a finite approximation on the
circle. Write $A_0(y)=y/2$, $A_1(y)=(3y+1)/2$, and $A_w$
for composition in the order of the bits of $w$.

## 1. Return words with a prescribed middle

For a word of length $k$ with $o$ ones,
$$
 2^k A_w(x)=3^o x+C_w,\qquad
 C_w=\sum_{i:\,w_i=1}2^i3^{\#\{j>i:w_j=1\}},
                                                               \tag{1}
$$
where positions start at zero. This follows by appending
one bit. When $o>0$, $0\le C_w<3^{o-1}2^k$. Two integers
have the same first $k$ departure bits exactly when they
agree modulo $2^k$. After one common parity the difference
is multiplied by an odd number and divided by two, so
this follows by induction. Counting shows that every word
has one such starting class.

Factor $N=2^s3^t M$ with $M$ prime to six. We will use
$$
 w=P\,1^a\,0^l\,W\,S,\qquad a,l\ge1,                           \tag{2}
$$
where $P,S$ are fixed, and $W$ has fixed length and weight
but may depend on $a,l$. We obtain a class modulo $2^kN$
in which every positive integer realizes $w$ and
$x\equiv T^k x\equiv\rho\bmod N$.

Take $P$ to be the first $s$ parities of a positive
representative of $\rho$. If $t=0$, take $S$ empty.
Otherwise choose a unit lift of $\rho\bmod3^t$. Starting
from this lift, at each of $t$ steps replace the current
unit $v$ by $(2^g v-1)/3$, choosing $2\le g\le5$ to
keep this a unit. Two choices of the correct parity give
one modulo three before subtraction. They differ by a
factor of four, so at most one gives one modulo nine.
Reading the resulting blocks $10^{g-1}$ in reverse block
order gives $S$. A forward block maps $y$ to
$(3y+1)/2^g$, gaining one power of three in precision.
Thus $S$ sends any integer input to $\rho\bmod3^t$
whenever the indicated steps occur.

Modulo $M$, $W$ consists of $M-1$ pairs, each $10$ or
$01$. These act by $(3y+1)/4$ and $(3y+2)/4$. From a
nonempty set of possible inputs the first map gives a set
of the same size, and the second gives its translate by
$1/4$. Their union has strictly larger size unless the set
was full, since $1/4$ generates the additive group. Hence
from the value at the end of $P1^a0^l$ starting at $\rho$
we can reach $A_S^{-1}(\rho)$, as both branches are
invertible modulo $M$. For $M=1$ use no pairs.

Finally let $x_0$ realize $w$. For $x=x_0+2^k j$ the
endpoint changes by $3^o j$. Thus one choice of $j\bmod 2^s$
gives the required endpoint modulo $2^s$. The prefix $P$
already fixes the input there. This specifies $x\bmod 2^{k+s}$.
Impose $x\equiv\rho\bmod 3^t M$ by the Chinese remainder
theorem. The chosen suffix and pairs now ensure the other
endpoint congruences, proving the assertion.

## 2. Leading digits at every large length

Write $k=k_0+a+l$ and $o=o_0+a$, where the contributions
$k_0,o_0$ of $P,W,S$ are fixed. There is an integer $B$
depending only on $p$ such that every block of $B$
consecutive positive integers $o$ contains one with
$$
 \left|3^o/2^E-1\right|\le \frac1{8(p+1)}                         \tag{3}
$$
for an integer $E$. Indeed $\theta=\log 3$ is irrational
by unique factorization. Choose $\delta>0$ so that
$|z|<\delta$ implies $|2^z-1|<1/(8(p+1))$.
By pigeonholing fractional parts of multiples of $\theta$,
some $q\ge1$ has $q\theta$ at distance
$0<\sigma<\delta$ from an integer. From any starting
index, advancing in steps of $q$ up to
$\lfloor1/\sigma\rfloor$ times gives points with all
circular gaps at most $\sigma$. Hence one comes within
$\delta$ of zero modulo one. Take
$B=1+q\lfloor1/\sigma\rfloor$.

For the negative shift choose a fixed $a$ between one
and $B$ meeting (3) and fill the remaining length with
zeros. For the positive shift choose $a$ among the last
$B$ admissible values, ending at $k-k_0-1$. Thus $o$ is
bounded in the first case and $k-o$ bounded in the second.
With $e=E-k$, these give the claimed shifts.

Indeed for $x\in I_A$ in the class of Section 1,
$$
 2^{-A-e}T^k x
 =\frac{x}{2^A}\frac{3^o}{2^E}+\frac{C_w}{2^{A+E}} .
$$
The first term differs from $x/2^A$ by less than $1/8$.
For $A\ge k+2$, (1) and (3) give
$$
 0\le\frac{C_w}{2^{A+E}}<
 \frac{1+1/(8(p+1))}{12}<\frac18 .
$$
Thus $2^{-A-e}T^k x$ lies between $p$ and $p+1$.
Also $A+e\ge0$ since (3) has $E\ge0$. Both endpoints have
the required prefix and their bit lengths differ by $e$.
The choices $a,l\ge1$ give both parities. This proves (a).

## 3. One expanding hop

On $I_A$, $\lfloor c\log x\rfloor=cA+O(1)$ and this
integer takes at most two values since the ratio of
extreme inputs is less than two. It is constant on
a half-open subinterval of length at least $2^{A-2}$.
For that value $k$ and all large $A$, $A\ge k+2$ and
$2^k N\le2^{A-2}$. Choose a representative of the positive
class in (a) there. Its shift tends to infinity and
$T^i x\ge x/2^k$ for $0\le i\le k$. This gives both
the size ratio and the minimum in the expanding case.

## 4. Several contracting hops

Fix $r\ge1$. Use the fixed $a$ of the negative case.
Write $V=P1^a$, and $Y(x)=3^{o(V)}x+C_V$ with $o(V)$
the number of ones in $V$. Over $V$ followed by zeros,
the value after $j\ge |V|$ steps is $Y(x)/2^j$ as long
as the zeros last. Neither $W$ nor the length of the
even run enters this expression.

For real $x\in I_A$ define proposed boundaries
$$
 j_1=\lfloor c\log x\rfloor,\qquad
 j_{i+1}=j_i+\lfloor c(\log Y(x)-j_i)\rfloor
 \quad(1\le i<r).
$$
Since $\log Y(x)=A+O(1)$, induction gives
$j_i=(1-(1-c)^i)A+O(1)$ uniformly on the interval for each
fixed $i\le r$. With $j_0=0$, all gaps $j_i-j_{i-1}$
and $A-j_r$ tend to infinity. Each boundary splits any
interval where the preceding ones are fixed into at most
two half-open intervals of constancy, since the ratios
of extreme $x$ and of extreme $Y(x)$ are less than two.
There is therefore a half-open subinterval of length at
least $2^{A-1-r}$ with all the boundaries fixed.

Use $k=j_r$ there, so $2^kN\le2^{A-1-r}$ and $A\ge k+2$
for large $A$. Choose the negative class of Section 2 and
a representative in the subinterval. The word has the form
(2) with exactly the fixed prefix $V$. Every $j_i$ for
$1\le i<r$ lies past $V$ and before $W$ for all large $A$,
since $|W|+|S|$ is fixed. Thus the proposed values at
those boundaries are the actual values. Induction gives
$H^i(x)=T^{j_i}x$ through $i=r$. The last shift tends to
minus infinity and the minimum is at least $x/2^k$, which
tends to infinity. This proves (b).

## 5. Scores

Choose an integer $\rho$ prime to three outside all the
finite root sets. Take $N$ divisible by $q$ and by every
$\ell^{1+v_\ell(F(\rho))}$. Congruence to $\rho\bmod N$
then fixes all the specified valuations and residues.
With any fixed $b$-bit prefix the entire cell has the
same label. All sufficiently large positive integers
are in the domain of $R$.

For $H$, if $\alpha>0$ use the expanding return of (b).
The increment of $R$ tends to infinity, already excluding
any fixed bound $C-\delta$ for one hop. For $\alpha\le0$
use a contracting return. Its increment is nonnegative
for large $A$. Take $r=1$ to contradict strict decrease
and $r>C/\delta$ to contradict the uniform chain bound.
All intermediate sites exceed any fixed threshold once
$A$ is large.

For $T^d$ choose a sufficiently large multiple $k$ of $d$
and the sign giving a nonnegative increment between the
two endpoints in (a). At fixed $k$, increasing $A$ makes
the entire segment arbitrarily high. Strict decrease at
each of the $k/d$ consecutive windows would give a strictly
negative increment, a contradiction.

## 6. Weak descent

Suppose first that $V$ decreases strictly on one parity.
For a sufficiently large fixed $k$, (a) gives both an
increasing and a decreasing change in bit length. Taking
$A$ large keeps all sites above the threshold, and each
word uses both parities. Thus $V$ decreases strictly
between the endpoints in both directions of size.

If $V(x)\to\infty$, eventual nonincrease on the unbounded
cell is impossible. Suppose instead that $V$ is eventually
nondecreasing there. Fix $k$ with $e_+\ge2$. For each
sufficiently large $A$ pick an expanding return $x_A\in I_A$
and put $y_A=T^k x_A$. All intervening sites are high.
By bit length, $x_A<x_{A+1}<y_A$. Eventual monotonicity
in the cell and weak descent along the orbit give
$$
 V(x_A)\le V(x_{A+1})\le V(y_A)\le V(x_A).
$$
This makes $V(x_A)$ eventually constant, a contradiction.
