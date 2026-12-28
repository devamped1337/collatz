---
name: theory/g2_divergence/L15316_sharp_octal_descent_scores/_proof
desc: |
  A quadratic potential pays the score. Its coefficient
  depends on the remaining count of departures at six modulo
  eight. Repeated parity words with slopes tending to one
  give the three suprema.
tags: []
sources: []
created: 2026-12-25T22:02:50Z
updated: 2026-12-25T22:02:50Z
---

# theory/g2_divergence/L15316_sharp_octal_descent_scores/_proof

***

Use the notation of
[[theory/g2_divergence/L15316_sharp_octal_descent_scores/_index|the statement]].
The upper bounds use only the shortcut and integer arithmetic.
The sharpness argument uses finite parity lifting.

## The five small cases

Let $t$ be the first positive date with $x_t<x$. Direct
iteration gives the following values.

| $x$ | $x_1,\ldots,x_t$ | $S_t$ |
| --- | --- | --- |
| $3$ | $5,8,4,2$ | $197/81$ |
| $7$ | $11,17,26,13,20,10,5$ | $18773/6561$ |
| $11$ | $17,26,13,20,10$ | $2029/729$ |
| $19$ | $29,44,22,11$ | $197/81$ |
| $55$ | $83,125,188,94,47$ | $1517/729$ |

Under the hypothesis of (1), $n\le t$. Hence $35S_n<105$,
whereas the right side of (1) is at least $128$.

## A potential with a varying coefficient

Take the remaining starts, so $x\ge15$ and $x\ne19,55$.
Put $a=x+1$ and $\tau(u)=(9/16)^{v_3(u)}$ for positive $u$.
We will use
$$
                    x\tau(x-1)>129/10.                         \tag{2}
$$
For $v=v_3(x-1)=0,1,2,3$ the lower bounds $15,31,55,109$
on $x$ suffice. They follow by the exclusions and
$x-1\equiv2\bmod4$. For $v\ge4$ use
$x\tau(x-1)>2(27/16)^v$.

The weight ratio $q(z)=w_{j+1}/w_j$ at $z=x_j$ is $4/9$
on odds, $4/3$ at six modulo eight, and $4$ otherwise.
Call a departure at six modulo eight a charge. For $z\ge x$
use the following table.

| Class | $V(z)$ | $D(z)$ | $C(z)$ |
| --- | --- | --- | --- |
| $A$, three modulo four | $z+1$ | $63$ | $0$ |
| $B$, one modulo four | $z-1$ | $-65$ | $40$ |
| $E$, even | $z-2$ | $-225$ | $160$ |

Set
$$
 \begin{aligned}
 P(z,c)&=cV(z)^2/a^2+D(z)+C(z)\tau(V(z)),\\
 \delta_j&=c_d3^{b_j-k},\qquad
 P_j=P(x_j,129-\delta_j)\quad(0\le j\le n-1).
 \end{aligned}
$$
The coefficient lies in $[129-c_d,129]$ and
$P_0=192-c_d3^{-k}$. For $0\le j<n-1$ we claim
$$
                  P_j\ge35+q(x_j)P_{j+1}.                     \tag{3}
$$

Write $V=V(x_j)$, $V'=V(x_{j+1})$. On uncharged steps the
coefficient is unchanged.

* On $A\to A$ and $B\to E$ one has $V'=3V/2$. In the second
  case $\tau(V')=(9/16)\tau(V)$. On $E\to B$ one has $V'=V/2$
  and $\tau(V')=\tau(V)$. All three give equality in (3).
* On $A\to B$ one has $V'=3V/2-2$. The left side minus the
  right side of (3) is at least $63-35+(4/9)(65-40)=352/9$.
* On $E\to E$ one has $V'=V/2-1$. The quadratic terms give
  nonnegative slack, and $-225-35+4(225-160)=0$ suffices
  for the others.

A charge is exactly $E\to A$. Write $x_j=2y$, so $y=x_{j+1}$
and $\delta_{j+1}=3\delta_j$. The left side minus the right
side of (3) is
$$
 344\left(\frac{(y-2)^2-3}{a^2}-1\right)
 +160\tau(y-1)+\frac{16\delta_j y}{a^2}.                         \tag{4}
$$
Indeed the change from using coefficient $129$ on both sides
contributes $4\delta_j((y+1)^2-(y-1)^2)/a^2$. At $y=x$ the
first term is $-2064x/a^2$, covered strictly by (2). Otherwise
$y\ge x+4$, so even the first term is positive.

## The final terms

For $0\le h\le n-1$, multiplying (3) by $w_j$ and adding
over $j<h$ gives
$$
                     P_0\ge35S_h+w_hP_h.                       \tag{5}
$$
Take $S_0=0$. The case $n=1$ is immediate.

For $d=0$ use $h=n-2$, $z=x_h$. We need
$P_h>35(1+q(z))$. The coefficient is at least
$129-121/9=1040/9$. On odds $V\ge a$ and
$1040/9-65=455/9=35(1+4/9)$. The correction on $B$ is
strictly positive and $A$ has the larger constant.
On $E\to A$ use $V\ge2(x-1)$, giving
$$
 P_h\ge4(1040/9)(14/16)^2-225=1160/9>35(1+4/3).
$$
On other even departures the successor is at least $x+1$.
Thus $V\ge2x$ and
$P_h\ge4(1040/9)(15/16)^2-225=725/4>175$.
This proves the strict inequality even with just the last
scored site known to be at least $x$.

For $d\ge1$ use $h=n-1$, $z=x_h$. Now we need $P_h>35$.
For $d=1$ the coefficient is $100$. On odds use $V\ge a$,
with positive correction on $B$. On evens $V\ge2(x-1)$
gives $P_h\ge400(14/16)^2-225>35$.

For $d\ge2$ the coefficient is $65$. Class $A$ is immediate.
For $z=2y$ we have $y\ge x$ and $Ty\ge x$.
At $y=x$ the excess over $35$ equals
$160\tau(x-1)-1040x/a^2>0$ by (2). The case $y=x+1$
would give $Ty=(x+1)/2<x$. For $y\ge x+2$ use
$V\ge2a$ and the positive correction.
Finally, on $B$ write $Tz=2y$. The equality on $B\to E$
gives $P_h=35+(4/9)P(2y,65)$. Here $y\ge x$. The preceding
estimates cover $y=x$ and $y\ge x+2$. Even at $y=x+1$
we have $P(2y,65)\ge260(15/16)^2-225>0$.
This proves (1) in all cases.

## A fixed initial run

Write $r=v_2(x+1)\ge2$. The first $r$ departures are odd
and the next is even, since $Tz+1=3(z+1)/2$ on odd inputs.
If $n\le r$, then $35S_n<35(9/5)=63$. Otherwise, apart
from the five small cases, the
transition $A\to B$ at $r-2$ occurs before the cut $h$ in
(5). It saves at least $(352/9)(4/9)^{r-2}$ there. Together
with the five small cases this gives a uniform strict gap
for fixed $r$. In a progression $x\equiv a_0\bmod m$ with
$2^{v_2(m)}\nmid a_0+1$, the value $r=v_2(a_0+1)$ is fixed.

## Sharpness at each count

Choose positive integers $u,l$ tending to infinity with
$M=(3/2)^u(3/4)^l$ tending to one from above. Indeed
$\alpha=\log(3/2)/\log(4/3)$ is irrational by prime
factorization. By density of irrational rotations choose
$u$ with $\{u\alpha\}$ tending to zero from above and take
$l=\lfloor u\alpha\rfloor$.

Use the block of departure parities $1^u(10)^l$. Every prefix
slope $3^{J_j}/2^j$ from the start of the block is at least
one. It increases at first, then falls at the ends of successive
pairs to $M>1$. The additive terms in the shortcut are
nonnegative. The parity pattern $011$ marks exactly a charge
at its initial zero. Thus when a block is followed by another
one, only its last zero is charged.

With incoming weight one, write $U=(4/9)^u$. The block sum
and the next incoming weight for consecutive blocks are
$$
 B=\frac95(1-U)+\frac{13}7(M^{-2}-U),\qquad R=M^{-2}/3 .
$$
The initial ones give a geometric sum. Each pair contributes
$13/9$ times its initial weight and the pair weights grow by
$16/9$ until the charge. The last zero's own weight is
unaffected by that charge.

Take $k+1$ blocks and put $H=(k+1)(u+2l)$. Then
$$
 35S_H=35B\sum_{i=0}^k R^i
 \longrightarrow 128\sum_{i=0}^k3^{-i}=192-64\cdot3^{-k}.
$$
For $d\ge2$ take $n=H$. Continue with repeated blocks
through the required deadline and at least two extra parity
bits. The last zero of the last scored block does not enter
$b_{n-1}$, so that count is exactly $k$.

For $d=1$ or $0$ append $100$ instead. Now the last zero of
the $k+1$ blocks is uncharged. Hence $w_H=M^{-2(k+1)}3^{-k}$
and $w_{H+1}=(4/9)w_H$. Take $n=H+1$ for $d=1$ and
$n=H+2$ for $d=0$. Both require survival only through $H+1$,
where the additional odd step has increased the slope.
Both have $b_{n-1}=k$. The limits for $35S_n$ add respectively
$35\cdot3^{-k}$ and $(455/9)3^{-k}$ to the displayed limit.
These give $c_1=29$ and $c_0=121/9$.

By [[theory/g0_cycles/L118_joint_local_blindness/_index|L118(A)]]
each prescribed finite parity word of length $N$ gives one
congruence class modulo $2^N$. It contains arbitrarily
large positive integers. For $2^{v_2(m)}\mid a_0+1$ it also
meets $x\equiv a_0\bmod m$ in arbitrarily large integers once
$u\ge v_2(m)$, since the initial ones force the required low
bits. This proves the progression assertion by the Chinese
remainder theorem.

## The uniform threshold

Letting $k$ grow in the construction for $d\ge2$ defeats
every smaller uniform threshold, even with a prescribed
finite deadline depending on $n$. The start can change with
the deadline. At $x=3$ the first drop is at four and
$S_5=151/27>192/35$, proving sharpness of the deadline.

If all positive starts reach one, the alternating tail at
one multiplies $w_j$ by $16/9$ every two steps, forcing a
crossing. Conversely each crossing gives descent by (1).
Even starts and starts congruent to one modulo four above
one descend within two steps. Strong induction proves the
claimed equivalence.
