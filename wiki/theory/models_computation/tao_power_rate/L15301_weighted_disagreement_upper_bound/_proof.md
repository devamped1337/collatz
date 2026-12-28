---
name: theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/_proof
desc: |
  Each first merger of a pair at equal counts removes a
  disjoint set of starts from consideration. A nonnegative
  potential on thirteen ternary digits bounds the weight
  of the remaining starts.
tags: []
sources: []
created: 2026-12-25T05:54:34Z
updated: 2026-12-25T05:54:34Z
---

# theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/_proof

***

For [[theory/models_computation/tao_power_rate/L15301_weighted_disagreement_upper_bound/_index|L15301]]
use the notation of the statement and $s=8/7$. By the
finite descent check of
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_index|L15300]],
every odd integer through $10^6$ reaches one. Thus
$\min F>10^6$.

## 1. Averaging over parents

Write $\langle f\rangle_n=\sum_{y\in F}w_n(y)f(y)$ and put
$$
 (Kf)(y)=\sum_{\substack{g\ge1\\2^gy\equiv1\pmod3}}
       (3/2^g)^s f((2^gy-1)/3).
$$
The arguments are precisely the odd parents of $y$ under $S$,
each with its actual halving count. For $Sx=y$,
$$
 w_{n+1}(x)=(3/2^{g(x)})^s w_n(y),\qquad
 C_{n+1}(x)=C_n(x)\left(1+\frac{1}{3S^nx}\right).
$$
Thus $w_n(x)$ decreases from $x^{-s}$. For bounded $f\ge0$
both sums below are finite, by summability and the geometric
bound on the coefficients of $K$. Invariance in both
directions gives
$$
       \langle Kf\rangle_n=\langle f\rangle_{n+1}
          \le\langle f\rangle_n.                                      \tag{1}
$$

## 2. Removing starts that meet their left neighbor

Put $T(2u)=u$ and $T(2u+1)=3u+2$. For odd $x\ge3$ follow
$x$ and $x-2$ until the first simultaneous equality of
the two outputs and of the two odd departure counts. Use
only such ties by date $26$ with common count $i\le13$.

At date $t$ split the starts by residue modulo $2^t$.
On one class the outputs are
$$
       \frac{3^ix+C}{2^t},\qquad
       \frac{3^j(x-2)+C'}{2^t}.
$$
Indeed each lift by $2^t$ adds $3^i,3^j$ to the outputs.
These odd increments let either output parity select one
of the two child classes. The formulas hold by induction
from $t=1$, where $i=j=1$ and $C=C'=1$. A tie with $i=j$
therefore holds throughout its class. Stop the class at
the first such tie. This makes the retained classes disjoint.

For every retained class and every $t\le g<t+22$, add
$(3^i/2^g)^s$ to $P(y)$ on the residue
$$
                  2^g y\equiv C+2\cdot3^i\pmod{3^{i+1}}.              \tag{2}
$$
Start $P$ at zero. Given odd $y\in F$ in this residue,
$x=(2^gy-C)/3^i$ is an integer congruent to two modulo
three. Reduction modulo $2^t$ puts $x$ in the specified
binary class, since $3^i$ is invertible there.
The additive contribution satisfies
$0\le C/2^t\le(3/2)^i-1$. Each even step halves it and
each odd step sends it to three halves of itself plus a half.
Consequently $x\le2$ would give
$2^{g-t}y\le3(3/2)^{13}-1<10^6$, impossible.

Both positive odd starts reach $2^{g-t}y$ at $t$ and then
$y$ at $g$ by halving. Hence $S^i x=S^i(x-2)=y$ and
$H_i(x)=g$. Both starts belong to $F$. The first lies
in residue five modulo six and outside $D_F$. It cannot
be counted twice. It determines its first tie class and
date, then the valuation of the common output determines
$g-t$ and its odd part determines $y$. Its charge is
$$
             (3^i/2^g)^s w_n(y)=w_{n+i}(x)\le w_n(x).
$$
For $c(y)=P(y)-\mathbf{1}_{y\equiv2\pmod3}$ this proves
$$
                \langle c\rangle_n\le-\sum_{x\in D_F}w_n(x).          \tag{3}
$$

## 3. A finite inequality

Put $N=10^7$ and $A=4083000$. For each $y$ form $b(y)$
by replacing each summand of $P(y)$ by its floor after
multiplication by $10^8$, adding, dividing by ten, and
taking the floor. Subtract $N\mathbf{1}_{y\equiv2\pmod3}$.
Then $b\le Nc$, and (2) fixes $b$ on fourteen ternary digits.

The [integer calculation](evidence/_index.md) gives a
nonnegative integer vector $V$ modulo $3^{13}$. Write
$K_*V$ for the sum defining $KV$ with $1\le g\le48$ and
coefficients rounded down to multiples of $10^{-12}$,
taking the floor of the resulting sum. Then $K_*V\le KV$.
Each parent modulo $3^{13}$ is fixed by $y$ modulo $3^{14}$.
The direct check over all $3^{14}$ residues gives
$$
             \min_y\big(2(A+b(y))+K_*V(y)-V(y)\big)\ge16.               \tag{4}
$$

Sum (4) with weights $w_n(y)$ over $F$. By (1) the weighted
sum of $K_*V-V$ is nonpositive. Now (3) gives
$$
 16Z_n(F)\le 2A Z_n(F)+2N\langle c\rangle_n
        \le 2A Z_n(F)-2N\sum_{x\in D_F}w_n(x).
$$
The coefficient $(2A-16)/(2N)$ is $0.4082992$. Summable
domination by $x^{-s}$ passes the inequality to the limiting
weights even when their total is zero.
