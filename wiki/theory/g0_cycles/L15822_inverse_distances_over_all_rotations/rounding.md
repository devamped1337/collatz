---
name: theory/g0_cycles/L15822_inverse_distances_over_all_rotations/rounding
desc: |
  Count opposite pairs in a sum of two shifts. Round
  a local average to a word invariant under every
  chosen shift and bound the number of changes.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15822_inverse_distances_over_all_rotations/rounding

***

Here is the combinatorial step for the [shift count](_index.md).
It applies to any cyclic binary word $b$ of length $A$, and
in fact to any nonempty set $\Lambda$ of $N$ shifts with
$D(s)\le D$ for every $s\in\Lambda$. Set
$$
             f(t)=N^{-1}\sum_{s\in\Lambda} b_{t+s}.
$$
Each shift has equally many changes in the two directions,
at most $D/2$ each. Consequently
$$
          |f(t+s)-f(t)|\le D/(2N) \quad(s\in\Lambda).           \tag{R1}
$$

## Counting opposite letters

Fix $t$ and form the array $b_{t+u+v}$ for $u,v\in\Lambda$.
If $b_{t+u}=0$ and $b_{t+v}=1$, the entry is either
one (a change from zero under shift $v$) or zero
(a change from one under shift $u$). For fixed $v$ there
are at most $D/2$ changes of the first kind. For fixed $u$
there are at most $D/2$ of the second. There are
$N f(t)$ possible $v$ and $N(1-f(t))$ possible $u$.
Thus
$$
                    N^2 f(t)(1-f(t))\le ND/2.                   \tag{R2}
$$
The two directional bounds use disjoint cases of the
same array entry.

Suppose $N>\beta D$ where $\beta=1+\sqrt5/2$. With
$\rho=D/N$, inequality (R2) gives
$$
            f(t)\le a\quad\text{or}\quad f(t)\ge1-a,\qquad
            a=(1-\sqrt{1-2\rho})/2.
$$
The gap $\sqrt{1-2\rho}$ exceeds $\rho/2$ precisely
for $0\le\rho<1/\beta$. Thus the rounded word
$c_t=[f(t)>1/2]$ is invariant under each $s\in\Lambda$
by (R1). In particular $p=\gcd(A,\Lambda)$ is a period
and $p\le A/N$.

## Size of the change

Let $S$ be the set of errors, where $b$ differs from $c$,
and $E=|S|$. For every $t$ the fraction of $t+\Lambda$
in $S$ is at most $a$, by invariance of $c$ and the two
ranges for $f(t)$. Since
$$
 D(s)=2E-2|S\cap(S-s)| \quad(s\in\Lambda),
$$
averaging gives
$$
           2(1-a)E\le D,\qquad
           E\le\frac D{1+\sqrt{1-2D/N}}=aN.                    \tag{R3}
$$
In particular $E<D$ for positive $D$ in this range.
This argument works without any condition on the
number of ones or on the least period of $b$.

If $p=1$ and the minority proportion of the original
word is $u\in(0,1/2]$, then $uA\le E\le aN\le aA$.
It follows that $\rho=2a(1-a)\ge2u(1-u)$. Including the
case $N\le\beta D$ this gives
$$
          N\le\max\!\left(\beta,\frac1{2u(1-u)}\right)D .
$$
