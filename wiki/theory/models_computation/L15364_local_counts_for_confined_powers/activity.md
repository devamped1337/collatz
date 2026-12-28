---
name: theory/models_computation/L15364_local_counts_for_confined_powers/activity
desc: |
  Adapt the active interval lemma to ratio two thirds.
  A relation of degree at most two at the real place leads
  to a lower degree relation by divisibility at two.
created: 2026-12-26T09:44:08Z
updated: 2026-12-26T09:44:08Z
---

# theory/models_computation/L15364_local_counts_for_confined_powers/activity

***

The [[theory/models_computation/L15364_local_counts_for_confined_powers/_proof|frequency argument]]
uses the weighted sums of
[[theory/g2_divergence/L14334_binary_followers_on_shorter_intervals/_proof|L14334, Sections 1 to 3]].
Here is the change of base needed for the strict language.
It allows smaller degrees and a larger guaranteed number of
nonzero sums.

**Lemma.** Take integers $m,L\ge1$. For $m\le i\le501m$
let $y_i$ be rational with $|y_i|\le1$. Suppose $y_m$ has
reduced denominator $2^v$ with $m/2\le v\le m$, and
$f_i=3y_i-2y_{i+1}$ is integral for $m\le i<501m$.
Partition $[m,501m)$ into consecutive intervals of integer
indices of lengths at most $L$. Put $r=2/3$. Call $[a,b)$
active if
$$
 \sum_{i=a}^{b-1} f_i r^{i-a}\ne0.
$$
For $R=m/L$ sufficiently large at least $(\ln R)/500$
intervals are active. The threshold is absolute.

## 1. Aligning the nonzero sums

Suppose there are $h<(\ln R)/500$ active intervals. For their
left endpoints $a$ take the vector with coordinates $(a-m)/m$.
Two of its multiples from zero through $10^{40h}$ have
fractional parts in the same box of side $10^{-40}$. Taking
the difference gives integers $u,j_a$ with
$$
 \begin{gathered}
 1\le u\le10^{40h}\le R^{1/5},\qquad 0\le j_a\le500u,\\
 |u(a-m)/m-j_a|\le10^{-40}.
 \end{gathered}
$$
Here $40\ln(10)/500<1/5$. Use $u=1$ if $h=0$.
Put $D=\lfloor m/u\rfloor$, $M=500u$, and $z=r^D$.
Uniformly, $Du/m\to1$ and $u+L+\ln m=o(D)$, since
$u^2/m\le m^{-3/5}$ and $Lu/m\le R^{-4/5}$.
Thus for every index $i$ in an active interval $[a,b)$,
$$
 |i-m-Dj_a|\le10^{-40}(D+1)+500u+L\le2\cdot10^{-40}D
$$
eventually. Define
$$
 F(Z)=\frac13\sum_{[a,b)\text{ active}} Z^{j_a}
                   \sum_{i=a}^{b-1}f_i r^{i-m-Dj_a}.
$$
Telescoping $y_i=f_i/3+r y_{i+1}$ gives
$|y_m-F(z)|\le r^{500m}\le z^M$. The integer
$B=3\cdot6^{\lceil2\cdot10^{-40}D\rceil}$ clears both
positive and negative powers of $r$ in the coefficients.
Since $|f_i|\le5$, their absolute sum after clearing satisfies
$$
 \max(B,\|BF\|_1)
 \le B(1+2500m(3/2)^{\lceil2\cdot10^{-40}D\rceil})
 \le\exp(10^{-35}D)
$$
for all sufficiently large $R$.

## 2. A quadratic relation

Use the following box count. For $b$ homogeneous integer
equations in $b+c$ unknowns with absolute row sums at most
$H\ge1$, there is a nonzero integer solution bounded in
absolute value by the positive integer $A$ if $A^c>(3H)^b$.
Indeed there are $(A+1)^{b+c}$ input vectors in $[0,A]$
and at most $(3AH)^b$ outputs. Subtract two with equal image.

Seek a nonzero integral $P(Z,T)$ of degrees at most $175u,2$
with the first $M$ coefficients of $B^2P(Z,F(Z))$ zero.
The surplus of unknowns is $25u+3$. At each $T$ degree $j$,
one row uses distinct coefficients of $B^{2-j}(BF)^j$.
Thus $H=3\exp(2\cdot10^{-35}D)$ suffices, and the box count
gives coefficients bounded by $\exp(10^{-29}D)$, taking
the floor as $A$. The ratio of equations to surplus is below 20.

At $z$ the surviving powers contribute a factor at most $z^M$.
The sum of absolute coefficients before evaluation is at most
$3(175u+1)\exp(10^{-29}D)\max(1,\|F\|_1)^2$.
Since $|F(z)|\le2$, replacing $F(z)$ by $y_m$ in a power of
degree at most two costs at most $4z^M$ per monomial before
its coefficient. Hence
$$
 |P(z,y_m)|\le \exp(10^{-28}D)z^M.
$$
Its denominator divides $3^{175Du}2^{2m}$. The inequalities
$$
 \begin{aligned}
 500\ln(3/2)-175\ln3-2\ln2&>9,\\
 800\ln2-500\ln3-2\ln2&>3
 \end{aligned}
 \tag{1}
$$
follow by $0.69314718<\ln2<0.69314719$ and
$1.09861228<\ln3<1.09861230$ as in L14334, Section 2.
By the first inequality and $Du/m\to1$, the bound times
the denominator tends to zero, so $P(z,y_m)=0$.
Divide out the largest common power of $Z$ in $P$.

## 3. Reducing the degree at two

Now $P(0,T)\ne0$, $\deg_Z P\le K=500u$, and $d=\deg_T P\le2$.
Let the coefficient bound be $\exp(\epsilon D)$, initially
$\epsilon=10^{-29}$. Each descent multiplies $\epsilon$ by
$10^5$, so even after two descents it is at most $10^{-19}$.
The polynomial $P(0,T)$ cannot be constant. The terms of
positive $Z$ degree at $(z,y_m)$ sum in absolute value to
at most $3\exp(\epsilon D)z/(1-z)<1$ eventually. Thus $d\ge1$.

Write $P^*(Z,T)=T^d P(Z,1/T)$, and let $b$ be the lowest
degree of $P^*(0,T)$. Then $0\le b\le d-1$. Put $H=800u$
and $J=1600$. Choose integral $Q,V$ satisfying
$$
 \begin{gathered}
 Q\equiv V P^*\pmod{(Z^H,T^J)},\\
 \deg_Z Q\le K,\quad \deg_T Q<d,\\
 \deg_Z V<H,\quad \deg_T V<J-b.
 \end{gathered}
$$
There are $HJ$ equations with surplus $d(K+1)-bH\ge200u$.
Each absolute row sum is at most
$1+3(K+1)\exp(\epsilon D)\le\exp(2\epsilon D)$ eventually.
The ratio of equations to surplus is at most 6400, so the box
count gives a nonzero pair with coefficients bounded by
$\exp(10^5\epsilon D)$. It has $Q\ne0$. Otherwise the first
nonzero coefficient of $V$ in powers of $Z$ would multiply
$P^*(0,T)$ to a polynomial with lowest degree below $J$,
surviving both truncations.

At $(z,1/y_m)$ the product vanishes. The two arguments have
valuations $D$ and $v$ at two, so $Q$ there has valuation
at least $\min(DH,vJ)=DH$ by $Du\le m$. Put
$Q_1(Z,T)=T^{d-1}Q(Z,1/T)$. The rational number
$3^{DK}Q_1(z,y_m)$ has denominator a power of two and valuation
at least $DH-(d-1)m>0$ eventually. Thus it is an integer
divisible by $2^{DH-(d-1)m}$. Its modulus is at most
$$
 3^{DK} d(K+1)\exp(10^5\epsilon D).
$$
By the second inequality of (1) this is smaller than the divisor
for large $R$. Consequently $Q_1(z,y_m)=0$. Removing common
powers of $Z$ again gives a nonzero relation with $T$ degree
at most $d-1$. After at most two descents the constant term
obstruction applies, a contradiction. This proves the lemma.
