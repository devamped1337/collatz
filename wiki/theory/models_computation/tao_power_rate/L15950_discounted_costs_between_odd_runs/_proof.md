---
name: theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/_proof
desc: |
  Positive terms in the expanded recurrence avoid every
  zero prefix. Backward choices in a formal gap enforce
  a large ternary divisor while preserving large slope.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/_proof

***

## 1. Expand at the exits

For $y=x+1$ an odd departure of $x$ sends $y$ to
$3y/2$, an even one to $(y+1)/2$. The former applies
exactly $d_i$ times from $c_i$, giving $3^{d_i}m_i$.
The following gap starts even. Its first constant
contributes $3^{o_i}$ to $A_i$ and all later ones
contribute even nonnegative integers. Thus $A_i$ is
positive odd. Evaluating the gap at zero gives
$A_i/2^{G_i}\le(3/2)^{o_i}$ since an even step sends
a nonnegative number to at most its maximum with one.
In particular $A_i\le3^{G_i}$.

With $D_i=d_i+o_i$ the gap equation becomes
$$
 2^{K_i}m_{i+1}=3^{D_i}m_i+A_i.
$$
Set $S_i=\sum_{j<i}K_j$ and $D=\sum_{i<r}D_i$.
Iterating gives
$$
 3^D m_0+\sum_{i<r}2^{S_i}3^{\sum_{j>i}D_j}A_i
 =2^N m_r. \tag{3}
$$
Here $D\le d_0+N\le2N$.

## 2. Apply the fixed-base count

Divide all terms on the left of (3) by $g$. This odd
divisor leaves the sum divisible by $2^N$. Use these
positive terms, in order, as the coordinates of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(b)]]
with $B=2$, $h=N$, dimension $r+1$ and
$R=\max(16,k+1)$. The binary exponents are
$0,S_0,\ldots,S_{r-1}$, followed by endpoint $N$.
The first two coincide, as allowed in that theorem.
There is no zero prefix.

For each coordinate choose its full $P$ part as the
odd factor of the modulus. This is at most
$3^{2N}\max(2^N,3^N)\le2^{5N}$ by the initial size
bound and the gap estimate. After removing the modulus
the remaining positive integers are precisely
$u(m_0)/g$ and $u(A_i)/g$. Their binary logarithms
supply the nonnegative allowances. If (1) fails, the
total allowance is at most $(1-\eta)N$. The cited
result puts all such lengths together on
$O_{P,\eta}(R^7\ln(2R))$ scales, as asserted.

## 3. Make a gap with a large discount

Let $q$ denote the next designated depth.
Write $1$ for an odd departure
and $0$ for an even one. Use the gap
$$
 0\,(1^9 0)^a\,W,\qquad
 W=(1 0^{l_1})\cdots(1 0^{l_q}),\quad 1\le l_j\le4 .
$$
Choose $W$ backwards from output $u=0$ in the $y$
coordinate. At an integer $u\not\equiv1\bmod3$, undo
$l$ even steps, obtaining $v=1+2^l(u-1)$. Exactly
one parity of $l$ gives $3\mid v$. The two candidates
of that parity give $v$ and $4v-3$. After division by
three they differ by $-1$ modulo three. Hence at least
one allows $2v/3\not\equiv1\bmod3$. Use $2v/3$ as the
next integer in reverse order.

The forward affine map of $W$ takes an integer to zero
and has numerator $3^q y+A_W$. Thus $3^q\mid A_W$.
Composition on the input side preserves this divisibility
for the full gap numerator $A$. Only formal affine maps
are used here.

Let $\alpha=\lg 3$. Call $\alpha$ times the odd count
minus length the gain of a word. Each tail block has
negative gain exceeding $-7/2$. Add the fewest prefix
blocks $1^9 0$ making the gain $V$ after the initial
zero at least $5q/4$. Each adds $9\alpha-10>7/2$,
so $V=5q/4+O(1)$ and $a\le2q$ for large $q$.
The gap length $G$ is then at most $1+25q$.

Each suffix of $W$ has nonpositive gain. Each prefix
of the prefix blocks has nonnegative gain. Therefore
no suffix after an even departure has gain above $V$.
Every even departure contributes half the slope of
the following suffix to $A/2^G$, and the first one
attains the maximum. It follows that
$$
 G+V-1\le\lg A\le G+V-1+\lg G .
$$
For large $q$, $\lg A\ge G+q$ while
$\lg u(A)\le G+5q/4-\alpha q+O(\lg q)\le G$.
This proves (2), for example with $c=1/30$, by placing
such gaps between the specified runs. Both ends of
each gap are even, so the runs are maximal.

## 4. Exclude a positive realization

Suppose a positive orbit realizes (2). Fix a sufficiently
late designated run indexed by $i_0$. Write $N_i$ for
the elapsed time from its exit through exit $i$ and
$p_i=\lceil i^{11/100}\rceil$. Since
$d_{j+1}\le K_j\le30d_{j+1}$, we have
$$
 \ln N_i=i^{9/10}+O(\ln i),\qquad
 N_{i-p_i}/N_i=O(i\exp(-0.9 i^{1/100}))=o(1).
$$
The second estimate uses the derivative of $t^{9/10}$
at $i$, a lower bound throughout $[i-p_i,i]$.
Also $N_{i+1}/N_i\to1$. Indeed the last
$\lfloor i^{1/10}\rfloor$ depths are each comparable
to $d_{i+1}$ by the same derivative estimate with
upper bound at $i-\lfloor i^{1/10}\rfloor$.

Retain the start at $i_0$, then the starts from $i-p_i$
through $i$. The first merged hop costs at most
$\alpha N_{i-p_i}$ by Section 1. The initial bank costs
a constant. The remaining $p_i$ hops satisfy (2).
Thus for large $i$ the left side of (1) is at most
$(1-c/2)N_i$, and the size condition holds.

Every sufficiently late dyadic scale contains some
$N_i$ by the successive ratio limit. On scales of
index $J$ through $2J$ we have $i=O(J^{10/9})$, so
one $k=O(J^{11/90})$ suffices for all retained lists.
With $\eta=\min(c/2,1/2)$ the exception count in (a)
is $O(J^{77/90}\ln J)=o(J)$, a contradiction.
