---
name: theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/_proof
desc: |
  Prescribe the last word and solve for the earlier rises
  by one ternary congruence. Three inverse trees exclude
  all contacts that would come too soon.
tags: []
sources: []
created: 2026-12-28T02:49:54Z
updated: 2026-12-28T02:49:54Z
---

# theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/_proof

[[theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/_index|..]]

***

For [[theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/_index|L16214]]
use the following table. The digits in $e$ are the inverse
exponents read from $q$. The final three columns bound the
exceptional fractions for the targets indicated, in millionths.

| $k$ | $e$ | $f$ | $C$ | $L$ | $g_0$ | $p$ | $t$ | $h$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|7421|9|459|16|9|421699|153108|4038|
|2|52222|7|129|12|8|212680|96730|2495|
|3|542214|11|2277|19|9|66065|281923|11412|
|4|7331223|13|9645|23|10|49251|162973|6952|
|4|5425114|14|19237|24|10|91123|392154|14831|
|5|54231121|10|1243|18|10|521581|42487|1107|
|6|733114112|13|10185|23|10|58069|164854|4667|
|7|5423323112|15|41289|26|11|103474|297814|7029|
|8|54212413312|16|83353|28|12|85205|228966|5512|
|9|542122211214|14|20965|24|10|382247|390123|11720|
|10|5421222132321|16|84235|28|12|111069|228677|6126|

## A smaller visitor

Take $D=L+1$ and choose $a$ in the progression
$$
 a\equiv2469735\pmod{2^{22}},\qquad
                  2^f a+C+1\equiv0\pmod{3^D}.
$$
The binary condition gives the displayed fourteen exponents
by direct substitution. In fact $u=(27a+19)/16$, $\nu_2(u+1)=11$,
$Sc=(3u-1)/4$, and $y+1=(3/2)^{10}(u+1)$.
Since $32c=27a+3$, we have $3\mid c$. The four size inequalities
follow since each affine slope exceeds one with positive constant term.
Each $C+1$ is prime to three, so $a$ is a unit.

From $q$ replace $v$ by $(2^g v-1)/3$ for each digit $g$ in
the indicated order. Direct substitution gives $Z=2^f a+C$.
Indeed the word has length $k+3$, so the powers of three cancel.
The exponent sum less $k+4$ gives $f$ and evaluation at
$2469735$ gives $C$. Each intermediate step is integral on
the binary class by the same affine formula, or by working
back from integrality of $Z$ since two is prime to three.
The first digit at rise four distinguishes the two parents.
Finally
$$
                       x=2^L(Z+1)/3^L-1
$$
is an odd unit reaching $Z$ by $L$ rises. Since $2^{L+f}<3^L$,
we have $0<x<a$ for large $a$. This supplies the visitor at $q$.

## Three exclusions

Each target $Y$ has the form $(3^i a+b_0)/2^b$, with
$(i,b,b_0)$ respectively
$$
 \begin{aligned}
 p&:\ (k+2,k+3,35\cdot3^{k-1}-2^{k+3}),\\
 t&:\ (13,20,1706267),\qquad h:\ (3,3,11).
 \end{aligned}
$$
In particular $b_0>0$. Use the least positive representative
$a_0$ and write $a=a_0+2^{22}3^D m$. Then $Y=Y_0+2^{22-b}3^n m$
with $n=D+i$. Every smaller odd visitor to $Y$ is below
$2^bY/3^i$. The long-arrival argument in
[[theory/g2_divergence/L16210_small_ancestors_under_ternary_lifts/_proof|L16210]]
bounds the upper density in $m$ of any visitor below that
cutoff with at least $n$ odd steps by
$$
     (2^b/3^i)^2 W_n(Y_0)=
                   9^D4^b\sum_{S^n v=Y_0}4^{-E(v)}.
$$
Here $E$ sums the gaps. This part of the proof of L16210
holds for every $n$, without the finite-list hypothesis.

For $j<n$ undo $j$ edges at $Y_0$, reaching $v$ with
exponent sum $E$. The copied start has slope
$3^i2^E/(2^b3^j)$ in $a$. The enumeration checks
$$
           3^i2^E\ge 2^b3^j,\qquad v\ge a_0
                          \ \text{in case of equality}.
$$
Thus no such path can start below $a$ for large $m$. Indeed
the proof of L16210 bounds the inverse slopes of all
qualifying short paths by a fixed constant, so only finitely
many words have to be considered. Stripping initial twos
covers even competitors as well.

## Integer bounds for the trees

Set $U=b+\lfloor\log_2(3^D)\rfloor+g_0$. At an internal node
check the two comparisons before testing for divisibility by
three. If $3\mid v$ there are no children. Otherwise take
successive positive $g$ of the parity giving $2^g v\equiv1$
modulo three. For $r=n-j-1$ recurse while $E+g+r\le U$.
At a leaf of depth $n$ charge $4^{-E}$. At the first omitted
$g$ charge the entire omitted part at most
$$
                  4^{-E-g}(16/15)(4/15)^r .
$$
Indeed the next gaps differ by two, and the worst sum for each
remaining edge is $\sum_{g\ {\rm odd}}4^{-g}=4/15$.
At any subsequent depth $l\le n$ in an omitted branch,
$E_l>U-(n-l)\ge b+(l-i)\log_2 3$, so the short comparison
holds strictly. This proves the three bounds in the table
after multiplication by $9^D4^b$ and rounding up.

Each row sum is below $800000$. The exclusions have a joint
natural density by the finite-depth approximation in L16210,
which permits affine comparisons. Any earlier meeting would
continue to $p$, and $Tp=q$. Thus in the remaining fraction
the shortcut and odd dates are exactly $k+4$ and $k+3$.
