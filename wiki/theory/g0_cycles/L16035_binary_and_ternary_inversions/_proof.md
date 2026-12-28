---
name: theory/g0_cycles/L16035_binary_and_ternary_inversions/_proof
desc: |
  Two crossings in short blocks must align by odd count.
  The lifted difference then has the wrong sign. Integer
  translation through k steps identifies the ternary crossing.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16035_binary_and_ternary_inversions/_proof

***

For [[theory/g0_cycles/L16035_binary_and_ternary_inversions/_index|L16035]]
we use natural logs and the two branches of $T$. The binary
inequalities imply $2^k>1$ and are equivalent to
$$
 y=2^k x+t,\qquad k\ge1,\quad t>0,\quad 3t+1<2^k.         \tag{1}
$$
In particular $t$ is odd and $k\ge3$.

## 1. Two short intervals

Suppose two inversions satisfy the size and shift restrictions
of (a) in the prescribed intervals. Write their sites as
$(x,y)$ and $(x',y')$ with $x'$ no earlier than $x$.
Let $d,f$ be the signed durations from $x$ to $x'$ and from
$y$ to $y'$ respectively. Count odd departures on each
half-open time interval, with a minus sign when traversed
backwards, obtaining $p,q$ respectively.

Each duration has absolute value at most $L-1$. Each step
multiplies size by a factor between $1/2$ and $2$. Thus all
intermediate sites are at least $2^{5L}$. Summing the log
corrections $\ln(1+1/(3z))$ at odd departures gives
$$
 \begin{aligned}
 \ln(x'/x)&=p\ln3-d\ln2+u,\\
 \ln(y'/y)&=q\ln3-f\ln2+v,\qquad
 |u|,|v|\le (L-1)2^{-5L}/3 .
 \end{aligned}
$$
By (1) both $\ln(y/x)-k\ln2$ and its primed counterpart are
between zero and $2^{-6L}/3$. Subtracting gives
$$
 |(q-p)\ln3-(f-d+k'-k)\ln2|<L2^{-5L}.
$$
For $0<|b|\le2L-2$ the distance of $b\ln3$ from any integral
multiple of $\ln2$ is at least $\ln(1+3^{-|b|})$. Indeed,
after reversing both signs if necessary, compare the integer
$3^{|b|}$ with a different integral power of two, treating
negative exponents separately by the larger gap to one.
This lower bound is at least $1/(2\cdot3^{2L-2})>L2^{-5L}$
(the ratio grows with $L$). Hence $p=q$ and $k'=k+d-f$.
A nonzero duration between odd sites has an odd count of
the same strict sign. So $d=f=0$ gives the same triple and
any distinct triples have $d,f,p,q>0$.

In the latter case follow the two intervals by odd sites
$x_j,y_j$ for $0\le j\le p$, including the two endpoints.
Let $d_j,f_j$ be their elapsed times. Put
$$
 k_j=k+d_j-f_j>0,\qquad B_j=y_j-2^{k_j}x_j.
$$
Positivity follows from $k\ge2L$ and $0\le d_j,f_j<L$.
The odd step followed by the intervening halvings gives
$$
 2^{f_{j+1}-f_j}B_{j+1}=3B_j+1-2^{k_j}.
$$
By (1), $B_1<0$, and all further differences stay negative.
But $k_p=k'$ and $B_p>0$ by the other inversion. This proves
the local bound, even for blocks drawn from separate paths.
If $x$ is fixed, the calculation through $p=q$ needs only
$x\ge2^{6L}$, since $y,y'>x$. Then $d=0$ forces $f=0$.
This proves the local bound for fixed $x$ with no shift cutoff.

## 2. Summing the bounds

Partition the $n$ dates into $\lceil n/L\rceil$ successive
blocks. The local bounds give the square of this number in
the restricted count and the number itself for a fixed site.
For each fixed $y$ and $k$, (1) determines
$x=\lfloor y/2^k\rfloor$. If $y$ has bit length $b$ this
$x$ has bit length $b-k$. At most $6L$ shifts give
$x<2^{6L}$ and fewer than $2L$ positive shifts have $k<2L$.
Distinctness of odd sites now gives (a). Use
$L=\lceil n^{1/3}\rceil$ for the total and
$L=\lceil\sqrt n\rceil$ at fixed $y$. On a least lap the
sites are distinct and $1\le2^K2^{-(n-K)}$ by multiplication
of step ratios, giving $n\le2K$.

## 3. Changing base

A cycle has an odd step. Its output is prime to three, and
halvings preserve that property. Thus no two distinct sites
are powers of three times each other. In the ternary test
$r\le0$ is impossible since after clearing the denominator
the initial integer gap is at least one while the left
correction is at most $1/3$. For $r>0$ the left site must
be odd. The right correction is at most $1/3$, so the test
is equivalent to
$$
 x\text{ odd},\quad w=3^r x+c,\quad 0<c<3^{r-1},\quad r\ge2 . \tag{2}
$$

Extend $T$ to all integers by the same formulas. It preserves
strict positivity, strict negativity, and zero. If two inputs
differ by $2^s a$, they have identical parities for $s$
steps and their outputs then differ by $3^{J_s}a$. Indeed
each step halves the difference and multiplies by three on
an odd departure, retaining even difference until the last
step.

For any odd $y$, $k\ge1$, and integer $x$, set
$t=y-2^k x$, $r=J_k(y)$, $w=T^k y$, and $c=w-3^r x$.
Apply the translation rule first at $y$ and then at $Tt$.
Since the first departure was odd,
$$
 c=T^k t,\qquad
 c-3^{r-1}=T^{k-1}(Tt-2^{k-1}).
$$
The sign rule makes $0<c<3^{r-1}$ equivalent to $t>0$ and
$3t+1<2^k$. This proves the forward implication.

Given (2), go backwards on the cycle from $w$ to the $r$th
preceding odd departure, counting strictly earlier dates and
allowing repeated laps. Its site $y$ and distance $k$ satisfy
$w=T^k y$ and $r=J_k(y)$. The same two identities give (1).
Conversely any preimage starts with an odd departure, so it
is exactly this $r$th one. This proves the bijection.
